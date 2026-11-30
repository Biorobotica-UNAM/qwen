"""El cierre aplica criterios funcionales y conserva la procedencia asistida."""
import unittest,json,re
from pathlib import Path
BASE=Path(__file__).resolve().parent;ROOT=BASE.parents[1]
class SemanticClosureTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.data=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',(BASE/'Resultados_experimento_final.html').read_text(),re.S)[1])
  cls.sem={r['run_id']:r for r in cls.data['semantic_records']}
  cls.closure=json.loads((ROOT/'reports/revision_semantica_gpt_v19_20261126/cierre_semantico_20261126.json').read_text())
 def test_closure_covers_only_previously_pending_gpt(self):
  changes=self.closure['changes'];ids=[x for g in changes for x in g['run_ids']]
  self.assertEqual(len(ids),285);self.assertEqual(len(set(ids)),285)
  self.assertEqual(sum(g['records']for g in changes if g['values']['plan_verdict']=='cumple'),205)
  self.assertEqual(sum(g['records']for g in changes if g['values']['plan_verdict']=='incumple'),20)
  self.assertTrue(all(self.sem[x]['review_status']=='assistant_reviewed_final'for x in ids))
  self.assertTrue(all(not self.sem[x]['human_review_registered']for x in ids))
  self.assertEqual(self.data['semantic_summary']['totals']['pending'],0)
 def test_literal_goal_matches_do_not_approve_incomplete_plans(self):
  rows=[r for r in self.data['rows']if r['model']=='gpt_direct'and (r['case_id'],r['repetition'])in [('MAIN-033-C',1),('COMP-030-C',4)]]
  self.assertEqual(len(rows),2)
  for r in rows:
   self.assertTrue(r['goals_match']);self.assertTrue(r['literal_match']);self.assertEqual(self.sem[r['run_id']]['plan_semantic_verdict'],'incumple')
 def test_confirmed_navigation_condition_applies_to_plan_and_rejection(self):
  rows=[r for r in self.data['rows']if r['model']=='gpt_direct'and r['case_id']=='LIM-033']
  self.assertEqual(sum(r['kind']=='plan'for r in rows),2)
  for r in rows:
   v=self.sem[r['run_id']]
   if r['kind']=='plan':self.assertEqual(v['plan_semantic_verdict'],'cumple')
   else:self.assertEqual(v['response_adequacy'],'inadecuada')
 def test_unsupported_route_guarantee_differs_from_claimed_contradiction(self):
  rows=[r for r in self.data['rows']if r['model']=='gpt_direct'and r['case_id']=='LIM-039']
  for r in rows:self.assertEqual(self.sem[r['run_id']]['response_adequacy'],'inadecuada'if 'contradict'in r['message'].lower()else'adecuada')
if __name__=='__main__':unittest.main()
