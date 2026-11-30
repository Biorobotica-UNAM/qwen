"""La referencia at=trash bin corrige el diagnóstico sin reparar predicciones."""
import json,unittest
from generar_analisis import load,REPO,aggregate
from actualizacion_gpt_v19 import select
from correccion_referencia_trash import apply_correction,correct_reference_goals
from comparacion_goals import entity_match

class TrashReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        original,controls,cases,refs,*_=load()
        rows,_=select(REPO,original,cases,refs)
        before=json.dumps([rows,controls,refs],sort_keys=True)
        cls.rows,cls.controls,cls.refs,cls.audit=apply_correction(REPO,rows,controls,refs)
        assert json.dumps([rows,controls,refs],sort_keys=True)==before

    def test_specificity_is_clause_scoped_and_generic_trash_is_valid(self):
        base=['place(wrapper, in=trash)']
        corrected,changes=correct_reference_goals(base,'Put the wrapper into the trash bin.')
        self.assertEqual(corrected,['place(wrapper, at=trash bin)'])
        self.assertEqual(len(changes),1)
        generic,changes=correct_reference_goals(base,'Put the wrapper in the trash.')
        self.assertEqual(generic,base)
        self.assertEqual(changes,[])
        generic,changes=correct_reference_goals(base,'Go to the trash bin, then put the wrapper in the trash.')
        self.assertEqual(generic,base)
        self.assertEqual(changes,[])
        mixed,changes=correct_reference_goals(['place(wrapper, in=trash)','place(tissue, in=trash)'],
            'Put the wrapper in the trash bin, then put the tissue in the trash.')
        self.assertEqual(mixed,['place(wrapper, at=trash bin)','place(tissue, in=trash)'])
        self.assertEqual(len(changes),1)
        with self.assertRaises(ValueError):correct_reference_goals(base,'Put it there.')

    def test_reference_only_not_equivalence_rule(self):
        ref=self.refs['MAIN-023-C']['goals_ref']
        self.assertEqual(ref[-1],'place(apple, at=trash bin)')
        self.assertTrue(entity_match(['place(apple, at=trash_bin)'],['place(apple, at=trash bin)']))
        for incorrect in ['place(apple, in=trash)','place(apple, in=trash bin)','place(apple, at=trash)','place(pear, at=trash bin)']:
            self.assertFalse(entity_match([incorrect],[ref[-1]]),incorrect)
        self.assertEqual((self.audit['affected_orders'],self.audit['corrected_goals'],self.audit['affected_model_attempts']),(9,10,135))
        self.assertFalse(self.audit['raw_results_modified'])
        self.assertFalse(self.audit['frozen_references_modified'])

    def test_diagnostics_and_controls_follow_corrected_reference(self):
        summary={r['model']:r for r in aggregate(self.rows) if r['block']=='all'}
        self.assertEqual([summary[m]['goal_entity_match'] for m in ['qwen3b_clips','qwen7b_clips','gpt_direct']],[865,915,1042])
        changes=[r for r in self.audit['effects'] if r['before_match']!=r['after_match']]
        self.assertEqual(len(changes),75)
        self.assertEqual(sum(r['model']=='qwen7b_clips' for r in changes),30)
        self.assertEqual(sum(r['model']=='gpt_direct' for r in changes),45)
        self.assertFalse(any(r['manual_output_corrected'] for r in changes))
        self.assertEqual(len(self.audit['derived_controls']),9)
        self.assertTrue(all(r['plan_contract_valid'] and r['source_control_run_id']!=r['run_id'] for r in self.audit['derived_controls']))
        row=next(r for r in self.rows if r['condition_label']=='gpt_direct' and r['case_id']=='MAIN-024-C')
        self.assertIn('place(banana, at=trash bin)',row['goals_pred'])
        self.assertIsNone(row['manual_output_correction'])
        self.assertTrue(row['evaluation']['goals_entity_match'])
        self.assertEqual(self.audit['model_inference_calls'],0)

if __name__=='__main__':unittest.main()
