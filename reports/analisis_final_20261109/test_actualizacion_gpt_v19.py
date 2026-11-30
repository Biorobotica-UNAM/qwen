"""Integridad de la sustitución de cohorte y transferencia conservadora."""
import unittest,json,re,csv,hashlib
from pathlib import Path
from collections import Counter
from actualizacion_gpt_v19 import signature,read,classify_v19
R=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent
class UpdateV19Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.raw=read(R/'reports/promt 1.9/resultados.jsonl')
  cls.html=(A/'Resultados_experimento_final.html').read_text()
  cls.data=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',cls.html,re.S)[1])
  cls.metric=json.loads((A/'metricas.json').read_text())
 def test_only_new_original_gpt_is_displayed(self):
  got=[r for r in self.data['rows']if r['model']=='gpt_direct'];raw={r['run_id']:r for r in self.raw}
  self.assertEqual(len(got),1500);self.assertEqual({r['run_id']for r in got},set(raw))
  self.assertEqual(Counter(r['kind']for r in got),dict(plan=1207,clarification=155,rejected=138))
  for r in got:
   original=raw[r['run_id']];provider=json.loads(original['raw_output']);self.assertEqual((original['goals_pred'],original['plan'],original['message']),(provider['goals'],provider['plan'],provider['message']));self.assertEqual((r['goals'],r['plan'],r['message']),(original['goals_pred'],original['plan'],original['message']))
   self.assertFalse(r['manual_goal_correction'])
 def test_transfer_is_exact_and_new_variants_stay_pending(self):
  audit=json.loads((R/'reports/revision_semantica_gpt_v19_20261126/auditoria_transferencia.json').read_text())
  old={r['run_id']:r for r in read(R/'reports/experimento_complementario_gpt_20261110/campana/resultados.jsonl')};new={r['run_id']:r for r in self.raw}
  for g in audit['groups_audit']:
   if g['method']=='exact_output':
    for run in g['new_run_ids']:
     for before in g['source_run_ids']:self.assertEqual(signature(new[run]),signature(old[before]))
  sem=json.loads((A/'analisis_semantico_consolidado.json').read_text())
  pending=[r for r in sem['records']if r['semantic_outcome']=='pendiente']
  self.assertEqual(pending,[])
  closure=json.loads((R/'reports/revision_semantica_gpt_v19_20261126/cierre_semantico_20261126.json').read_text())
  self.assertEqual(closure['records'],285)
  self.assertTrue(all(g['values']['evidence'] for g in closure['changes']))
  self.assertFalse(any(r['human_review_registered']for r in sem['records']))
  self.assertEqual(len(sem['paired_intervals']),27)
 def test_fingerprints_and_qwen_are_preserved(self):
  m=json.loads((A/'manifest_analisis.json').read_text())
  for name,h in m['source_hashes'].items():self.assertEqual(hashlib.sha256((R/name).read_bytes()).hexdigest(),h,name)
  self.assertEqual(hashlib.sha256((R/'reports/revision_semantica_20261111/dictamenes_sergio.csv').read_bytes()).hexdigest(),'bfd21e7f96c6096ee88bd833484b4aacec6530891c972bdd2176f189c78e2649')
  self.assertEqual(Counter(r['model']for r in self.data['rows']),dict(qwen3b_clips=1500,qwen7b_clips=1500,gpt_direct=1500))
 def test_new_message_rules_are_diagnostic_only(self):
  cases={r['id']:r for r in read(R/'data/final_v1_20261108/indice_casos.jsonl')}
  for r in self.raw:
   if r['response_kind']in ['rejected','clarification']:
    d=classify_v19(r,cases[r['case_id']]);self.assertFalse(d.get('is_human_verdict',False))
if __name__=='__main__':unittest.main()
