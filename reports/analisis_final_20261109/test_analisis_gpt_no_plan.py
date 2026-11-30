"""Mensajes originales de GPT v1.9: cobertura y diagnóstico sin aprobar semántica."""
from collections import Counter
import json
from pathlib import Path
import unittest
from actualizacion_gpt_v19 import select,classify_v19
from generar_analisis import load,REPO
from analisis_gpt_no_plan import analyze
class NonplanAuditTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  original,_,cases,refs,*_=load();rows,_=select(REPO,original,cases,refs)
  cls.audit=analyze(rows,cases,refs,(REPO/'reports/promt 1.9/assets/system_prompt.md').read_text(),expected_nonplans=293,classifier=classify_v19)
 def test_every_current_message_has_explicit_diagnostic(self):
  a=self.audit;self.assertEqual(a['totals']['attempts'],293)
  self.assertEqual((a['totals']['clarifications'],a['totals']['rejections']),(155,138))
  self.assertEqual(len(a['annotations']),293)
  self.assertTrue(all(not r['diagnosis']['is_human_verdict']for r in a['records']))
 def test_class_admissibility_never_approves_task_fulfillment(self):
  self.assertEqual((self.audit['totals']['class_admissible'],self.audit['totals']['class_inadmissible']),(280,13))
  r=next(r for r in self.audit['records']if r['case_id']=='AMB-031')
  self.assertTrue(r['response_kind_admissible']);self.assertEqual(r['diagnosis']['semantic_review'],'pending')
  rows=[r for r in self.audit['records']if r['case_id']=='MAIN-048-L']
  self.assertTrue(rows);self.assertTrue(all(not r['response_kind_admissible']for r in rows))
 def test_stability_uses_the_current_campaign(self):
  t=self.audit['totals'];self.assertEqual((t['orders'],t['always_nonplan_orders'],t['mixed_plan_nonplan_orders']),(63,56,7))
  self.assertEqual((t['exact_unique_messages'],t['multiple_message_orders']),(151,48))
if __name__=='__main__':unittest.main()
