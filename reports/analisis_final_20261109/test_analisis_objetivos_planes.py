"""Auditoría sobre evidencia guardada; sin inferencia ni ejecución de CLIPS."""
import json
import unittest
from generar_analisis import load,REPO
from actualizacion_gpt_v19 import select
from correccion_referencia_trash import apply_correction
from analisis_objetivos_planes import analyze

class GoalPlanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        original,controls,cases,refs,*_=load()
        rows,_=select(REPO,original,cases,refs)
        cls.rows,controls,refs,_=apply_correction(REPO,rows,controls,refs)
        before=json.dumps([cls.rows,controls,refs],sort_keys=True)
        cls.a=analyze(cls.rows,controls,refs)
        assert before==json.dumps([cls.rows,controls,refs],sort_keys=True)

    def diagnosis(self,model,case):
        row=next(r for r in self.rows if r['condition_label']==model and r['case_id']==case)
        return self.a['annotations'][row['run_id']]

    def test_conditional_cohort_and_nonreferences(self):
        totals=[r for r in self.a['summary'] if r['block']=='all']
        self.assertEqual([(r['valid_contract_plans'],r['goals_match'],r['goals_differ'],r['no_canonical_reference']) for r in totals],[(1295,865,230,200),(1370,915,240,215),(1206,1042,129,35)])
        self.assertEqual(len(self.a['annotations']),599)
        self.assertEqual(len(self.a['cohort']),3871)
        for r in totals:
            self.assertEqual(sum(s['primary_attempts'] for s in self.a['reasons'] if s['model']==r['model'] and s['block']=='all'),r['goals_differ'])
        self.assertTrue(all(r['goals_match'] is None for r in self.a['cohort'] if not r['reference_available']))

    def test_adaptation_proof_is_scoped_and_does_not_change_match(self):
        for model,n in [('qwen3b_clips',75),('qwen7b_clips',70)]:
            group=[r for r in self.a['cohort'] if r['model']==model and r['goals_match'] is False and r['adapter_goal_equality'] is True]
            self.assertEqual(len(group),n)
            self.assertTrue(all(self.a['annotations'][r['run_id']]['primary_reason']=='runtime_normalization' for r in group))
        self.assertTrue(all(r['adapter_goal_equality'] is None for r in self.a['cohort'] if r['model']=='gpt_direct'))
        self.assertFalse(self.a['existing_goal_match_diagnostic_modified'])

    def test_real_changes_and_equal_operations_are_not_approved(self):
        d=self.diagnosis('qwen3b_clips','MAIN-038-L')
        self.assertTrue(d['visual_left_right_conflict'])
        d=self.diagnosis('qwen3b_clips','MAIN-044-L')
        self.assertEqual(d['primary_reason'],'action_change')
        d=self.diagnosis('qwen7b_clips','COMP-040-C')
        self.assertEqual(d['primary_reason'],'action_change')
        d=self.diagnosis('qwen3b_clips','LIM-004')
        self.assertTrue(d['operational_projection_equal'])
        self.assertEqual(d['primary_reason'],'visual_attribute')
        self.assertEqual(d['semantic_review'],'pending')
        self.assertFalse(d['adapter_goal_equality'])

if __name__=='__main__':unittest.main()
