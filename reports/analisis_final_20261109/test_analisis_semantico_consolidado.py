"""Denominadores, trazabilidad y límites de la consolidación semántica."""
import copy,csv,json,re,tempfile,unittest
from pathlib import Path
from analisis_semantico_consolidado import analyze,paired_resolution_intervals
BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[1]
DATA=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',(BASE/'Resultados_experimento_final.html').read_text(),re.S)[1])
SOURCE=ROOT/'reports/revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv'

class SemanticConsolidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.analysis=analyze(DATA['rows'],SOURCE)
        with SOURCE.open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f);cls.fields=reader.fieldnames;cls.groups=list(reader)
    def summary(self,model,block):
        return next(r for r in self.analysis['summary'] if r['model']==model and r['block']==block)
    def changed_csv(self,groups):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);path=Path(tmp.name)/'reviews.csv'
        with path.open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=self.fields);w.writeheader();w.writerows(groups)
        return path
    def test_every_attempt_has_one_verdict_and_technical_errors_are_not_plans(self):
        t=self.analysis['totals']
        self.assertEqual((t['selected_results'],t['groups'],t['actual_plans']),(4500,979,3872))
        self.assertEqual((t['fulfilled_plans'],t['failed_plans'],t['technical_errors']),(3133,739,335))
        self.assertEqual(t['actual_plans'],t['fulfilled_plans']+t['failed_plans']+sum(r['plans_pending_n'] for r in self.analysis['summary'] if r['block']=='all'))
    def test_task_denominator_keeps_errors_and_missing_plan_responses(self):
        r=self.summary('gpt_direct','limits')
        self.assertEqual((r['task_evaluable_n'],r['plans_on_evaluable_tasks_n'],r['task_adequate_rejection_n'],r['task_inadequate_rejection_n'],r['task_clarification_n']),(160,116,36,4,4))
        self.assertEqual(r['task_resolution_rate'],2/160)
        q=self.summary('qwen3b_clips','composition')
        self.assertEqual((q['task_resolution_n'],q['task_evaluable_n'],q['plans_completed_n']),(150,200,170))
        self.assertNotEqual(q['task_resolution_rate'],q['fulfillment_among_plans_rate'])
    def test_zero_rejections_does_not_mean_perfect_rejection_adequacy(self):
        for m in ['qwen3b_clips','qwen7b_clips']:
            self.assertEqual(self.summary(m,'all')['rejections_n'],0)
            self.assertIsNone(self.summary(m,'all')['adequate_rejection_rate'])
    def test_nonapplicable_tasks_can_still_have_invalid_observed_plans(self):
        amb=self.summary('qwen7b_clips','ambiguity')
        self.assertEqual((amb['task_evaluable_n'],amb['unadmitted_plan_n'],amb['plans_failed_n']),(0,150,150))
        self.assertIsNone(amb['task_resolution_rate'])
    def test_rejections_and_clarifications_are_not_plan_successes(self):
        t=self.analysis['totals']
        self.assertEqual((t['adequate_rejections'],t['inadequate_rejections'],t['clarifications_out_of_scope']),(125,13,155))
        self.assertEqual(t['human_review_registered'],0)
        self.assertEqual(t['unverifiable'],0)
        self.assertEqual(t['pending'],0)
    def test_duplicate_membership_fails_closed(self):
        groups=copy.deepcopy(self.groups);groups.append(copy.deepcopy(groups[0]));groups[-1]['group_id']='duplicated-membership'
        with self.assertRaises(ValueError):analyze(DATA['rows'],self.changed_csv(groups))
    def test_missing_group_is_not_silently_removed_from_denominator(self):
        with self.assertRaises(ValueError):analyze(DATA['rows'],self.changed_csv(self.groups[1:]))
    def test_altered_group_output_does_not_share_a_verdict(self):
        rows=copy.deepcopy(DATA['rows']);ids=self.groups[0]['run_ids'].split('|');self.assertGreater(len(ids),1)
        next(r for r in rows if r['run_id']==ids[0])['message']='different output'
        with self.assertRaises(ValueError):analyze(rows,SOURCE)
    def test_paired_intervals_are_reproducible_and_never_use_ambiguity_tasks(self):
        a=paired_resolution_intervals(self.analysis,DATA['rows'],replications=1000)
        b=paired_resolution_intervals(self.analysis,DATA['rows'],replications=1000)
        self.assertEqual(a,b);self.assertEqual(len(a),27)
        self.assertFalse(any(r['block']=='ambiguity' for r in a))
        comp=next(r for r in a if r['block']=='composition' and r['model_a']=='qwen3b_clips' and r['model_b']=='qwen7b_clips' and r['cluster']=='scenario_id')
        self.assertAlmostEqual(comp['difference_pp'],5)
        self.assertEqual(comp['n_per_model'],200)

if __name__=='__main__':unittest.main()
