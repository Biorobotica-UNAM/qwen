"""Contrasta la auditoría de evidencia guardada con el extractor del runtime."""
import ast
import json
from pathlib import Path
import sys
import unittest
from collections import Counter

REPO=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(REPO))
from diagnostico_fallos import audit_main_3b, audit_composition_3b, extract_like_runtime
from diagnostico_fallos import audit_qwen_failure, classify_issues
from qwen_gpsr.domain.goal_schema import validate_goals


class SavedEvidenceTests(unittest.TestCase):
    def test_general_categories_preserve_overlapping_defects(self):
        primary, categories=classify_issues(validate_goals(['take(apple)','place(apple, into=trash bin)']))
        self.assertEqual(primary,'unsupported_argument')
        self.assertEqual(set(categories),{'unsupported_argument','missing_required_attribute'})
        primary, categories=classify_issues(validate_goals(['place(bowl, on=desk)','never(place(bowl, on=desk)']))
        self.assertEqual(primary,'unsupported_goal')
        self.assertIn('sequence_incoherence',categories)

    def test_all_qwen_failures_are_covered_without_model_calls(self):
        expected={
            'qwen3b_clips':{'unsupported_goal':90,'unsupported_argument':40,'missing_required_attribute':40,'invalid_goal_syntax':10,'sequence_incoherence':25},
            'qwen7b_clips':{'unsupported_goal':60,'unsupported_argument':40,'missing_required_attribute':25,'sequence_incoherence':5},
        }
        for model,filename,total,orders in [
            ('qwen3b_clips','final_tesis_v1_20261108',205,41),
            ('qwen7b_clips','final_tesis_v2_20261108',130,26),
        ]:
            observed=[]
            for line in (REPO/'reports/experiments'/filename/'resultados.jsonl').read_text().splitlines():
                row=json.loads(line)
                if row['condition_label']!=model:continue
                diagnostic=audit_qwen_failure(row)
                if diagnostic:
                    self.assertTrue(diagnostic['json_object_extractable'])
                    self.assertFalse(diagnostic['clips_reached'])
                    self.assertFalse(diagnostic['generation']['token_limit_reached'])
                    observed.append((row,diagnostic))
            self.assertEqual(len(observed),total)
            self.assertEqual(len({r['case_id'] for r,d in observed}),orders)
            self.assertEqual(Counter(d['reason'] for r,d in observed),expected[model])

    def test_runtime_extraction_parity_and_failure_causes(self):
        tree=ast.parse((REPO/'qwen_gpsr/runtime/inference.py').read_text())
        func=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='extract_json')
        ns={'json':json}
        exec(compile(ast.Module(body=[func],type_ignores=[]),'<runtime extractor>','exec'),ns)
        observed=[]
        for line in (REPO/'reports/experiments/final_tesis_v1_20261108/resultados.jsonl').read_text().splitlines():
            row=json.loads(line)
            diagnostic=audit_main_3b(row)
            if diagnostic:
                raw=json.loads(row['raw_output'])['raw']
                self.assertEqual(extract_like_runtime(raw),ns['extract_json'](raw))
                self.assertIsNone(row['qwen_clips']['clips_plan_raw'])
                self.assertFalse(diagnostic['generation']['token_limit_reached'])
                observed.append((row,diagnostic))
        self.assertEqual(len(observed),55)
        self.assertEqual(len({r['case_id'] for r,d in observed}),11)
        self.assertEqual(Counter(d['reason'] for r,d in observed),
                         {'unsupported_goal':25,'unsupported_slots':15,'missing_kind':15})
        self.assertTrue(all(d['http_status']==422 for r,d in observed))

    def test_composition_rejections_are_contract_failures(self):
        observed=[]
        for line in (REPO/'reports/experiments/final_tesis_v1_20261108/resultados.jsonl').read_text().splitlines():
            row=json.loads(line)
            diagnostic=audit_composition_3b(row)
            if diagnostic:
                self.assertIsNone(row['qwen_clips']['clips_plan_raw'])
                self.assertTrue(diagnostic['json_object_extractable'])
                self.assertEqual(diagnostic['http_status'],422)
                self.assertFalse(diagnostic['generation']['token_limit_reached'])
                self.assertEqual(extract_like_runtime(json.loads(row['raw_output'])['raw'])['goals'], diagnostic['extracted_goals'])
                observed.append((row,diagnostic))
        self.assertEqual(len(observed),30)
        self.assertEqual({r['case_id'] for r,d in observed},
                         {'COMP-007-C','COMP-010-C','COMP-014-C','COMP-016-C','COMP-018-C','COMP-025-C'})
        self.assertEqual(Counter(d['reason'] for r,d in observed),{'unsupported_slots':15,'missing_kind':15})
        self.assertEqual(Counter(r['case_id'] for r,d in observed),
                         dict.fromkeys(['COMP-007-C','COMP-010-C','COMP-014-C','COMP-016-C','COMP-018-C','COMP-025-C'],5))


if __name__=='__main__':
    unittest.main()
