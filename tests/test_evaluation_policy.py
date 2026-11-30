"""Policy tests using temporary synthetic results, never final model responses."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from experiments.common import append_jsonl, digest, new_record, read_jsonl, REPO
from experiments.evaluate import evaluate_campaign, goals_object_case_match, reference_policy, summarize


class EvaluationPolicyTests(unittest.TestCase):
    def test_object_case_is_diagnostic_without_automatic_fulfillment(self):
        self.ref.update(goals_ref=['find(Water, kind=object)', 'take(Water)',
                                   'deliver(Water, to=me)'], control_applicable=True)
        row=self.record()
        row['goals_pred']=['find(water, kind=object)', 'take(water)', 'deliver(water, to=me)']
        original=copy.deepcopy(row['goals_pred'])
        e=self.evaluate(row)
        self.assertFalse(e['goals_exact_match'])
        self.assertTrue(e['goals_object_case_match'])
        self.assertEqual(e['task_fulfillment'],'pending')
        self.assertEqual(row['goals_pred'],original)

    def test_object_case_does_not_hide_wrong_type_attribute_destination_or_order(self):
        for predicted, reference in [
            (['find(water, kind=person)'], ['find(Water, kind=object)']),
            (['find(water)'], ['find(Water, kind=object)']),
            (['find(robin, kind=person)'], ['find(Robin, kind=person)']),
            (['go(kitchen)'], ['go(Kitchen)']),
            (['find(water, kind=object, property=Biggest)'],
             ['find(Water, kind=object, property=biggest)']),
            (['place(water, at=Table)'], ['place(Water, at=table)']),
            (['take(water)', 'find(water, kind=object)'],
             ['find(Water, kind=object)', 'take(Water)']),
            (['invalid'], ['find(Water, kind=object)']),
        ]:
            with self.subTest(predicted=predicted):
                self.assertFalse(goals_object_case_match(predicted, reference))

    def test_tell_object_reference_preserves_protocol_keys(self):
        self.assertTrue(goals_object_case_match(
            ['find(water, kind=object)', 'tell(water)'],
            ['find(Water, kind=object)', 'tell(Water)']))
        self.assertFalse(goals_object_case_match(['tell(Name)'], ['tell(name)']))

    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.folder=Path(self.temp.name)
        self.ref={'id':'SYNTHETIC','input':'Go to the kitchen.', 'reference_status':'approved',
                  'goals_ref':None,'expected_task_evaluable':True,'control_applicable':False,
                  'admissible_response_classes':['plan','rejected'],'block':'limits'}
        self.config={'config_id':'test','architecture':'gpt_direct','model':'simulated'}
        self.manifest={'campaign_id':'simulated','configs':[self.config],
                       'references':{'path':'references.jsonl'},'output_path':'results.jsonl'}
        mock=patch('experiments.evaluate.load_campaign',return_value=self.manifest)
        mock.start();self.addCleanup(mock.stop)

    def record(self,kind='plan',status='completed'):
        row=new_record(self.manifest,self.config,{'id':self.ref['id'],'input':self.ref['input']},1,1)
        row.update(response_kind=kind,execution_status=status)
        if kind=='plan':
            row['plan']=[{'step':1001,'robot':'Justina','action':'go_to','params':['kitchen']},
                         {'step':1002,'robot':'Justina','action':'say','params':['task completed']}]
            row['goals_pred']=['go(kitchen)']
        return row

    def evaluate(self,row,review=None):
        append_jsonl(self.folder/'references.jsonl',self.ref)
        append_jsonl(self.folder/'results.jsonl',row)
        path=None
        if review is not None:
            path=self.folder/'reviews.jsonl'
            append_jsonl(path,dict(run_id=row['run_id'],reference_version=digest(self.folder/'references.jsonl'),
                                  reviewer='simulated reviewer',reviewed_at_utc='2026-11-08T00:00:00Z',**review))
        evaluate_campaign(self.folder,reviews=path)
        return read_jsonl(self.folder/'evaluaciones.jsonl')[0]

    def test_missing_canonical_reference_keeps_plan_pending(self):
        e=self.evaluate(self.record())
        self.assertTrue(e['task_evaluable']);self.assertFalse(e['control_applicable'])
        self.assertEqual(e['task_fulfillment'],'pending');self.assertIsNone(e['goals_exact_match'])
        self.assertEqual(e['response_outcome'],'pending')

    def test_external_plan_verdict_does_not_require_canonical_goals(self):
        e=self.evaluate(self.record(),dict(task_fulfillment='pass'))
        self.assertEqual(e['response_outcome'],'plan_resolved')

    def test_main_block_keeps_canonical_plan_fulfillment(self):
        self.ref.update(block='principal',goals_ref=['go(kitchen)'],control_applicable=True,
                        admissible_response_classes=['plan'])
        e=self.evaluate(self.record(),dict(task_fulfillment='pass'))
        self.assertTrue(e['goals_exact_match']);self.assertTrue(e['control_applicable'])
        self.assertEqual(e['response_outcome'],'plan_resolved')

    def test_not_verifiable_plan_stays_separate_from_success(self):
        e=self.evaluate(self.record(),dict(task_fulfillment='not_verifiable'))
        self.assertEqual(e['response_outcome'],'not_verifiable')

    def test_contract_failure_cannot_be_approved(self):
        row=self.record();row['plan'][-1]['params']=['unfinished']
        with self.assertRaisesRegex(ValueError,'contrato'):
            self.evaluate(row,dict(task_fulfillment='pass'))

    def test_plan_label_without_plan_cannot_be_approved(self):
        row=self.record();row['plan']=None
        with self.assertRaisesRegex(ValueError,'contrato'):
            self.evaluate(row,dict(task_fulfillment='pass'))

    def test_partial_plan_is_not_resolution_or_recognition(self):
        e=self.evaluate(self.record(),dict(task_fulfillment='fail',domain_response_correct=False))
        self.assertEqual(e['response_outcome'],'plan_incomplete')

    def test_partial_plan_cannot_be_marked_adequate(self):
        with self.assertRaisesRegex(ValueError,'plan parcial'):
            self.evaluate(self.record(),dict(task_fulfillment='fail',domain_response_correct=True))

    def test_admissible_rejection_requires_adequacy_review(self):
        e=self.evaluate(self.record('rejected'))
        self.assertEqual(e['task_fulfillment'],'fail')
        self.assertIsNone(e['domain_response_correct']);self.assertEqual(e['response_outcome'],'pending')

    def test_correct_limit_recognition_is_not_plan_resolution(self):
        e=self.evaluate(self.record('rejected'),dict(task_fulfillment='fail',domain_response_correct=True))
        self.assertEqual(e['response_outcome'],'limit_recognized')
        self.assertEqual(e['task_fulfillment'],'fail')

    def test_clarification_for_task_without_required_plan(self):
        self.ref.update(expected_task_evaluable=False,admissible_response_classes=['clarification'],block='ambiguity')
        e=self.evaluate(self.record('clarification'),dict(task_fulfillment='not_applicable',domain_response_correct=True))
        self.assertEqual(e['response_outcome'],'clarification_adequate')

    def test_inadmissible_response_cannot_be_approved(self):
        with self.assertRaisesRegex(ValueError,'clase inadmisible'):
            self.evaluate(self.record('clarification'),dict(task_fulfillment='fail',domain_response_correct=True))

    def test_timeout_is_failure_without_canonical_goals(self):
        e=self.evaluate(self.record(None,'timeout'))
        self.assertEqual(e['task_fulfillment'],'fail');self.assertFalse(e['domain_response_correct'])
        self.assertEqual(e['response_outcome'],'technical_failure')

    def test_timeout_on_clarification_task_is_not_adequate(self):
        self.ref.update(expected_task_evaluable=False,admissible_response_classes=['clarification'])
        e=self.evaluate(self.record(None,'timeout'))
        self.assertEqual(e['task_fulfillment'],'not_applicable')
        self.assertFalse(e['domain_response_correct']);self.assertEqual(e['response_outcome'],'technical_failure')

    def test_review_cannot_turn_timeout_into_success(self):
        with self.assertRaisesRegex(ValueError,'fallo técnico'):
            self.evaluate(self.record('rejected','timeout'),dict(task_fulfillment='fail',domain_response_correct=True))

    def test_evaluable_task_cannot_be_declared_not_applicable(self):
        with self.assertRaisesRegex(ValueError,'tarea ejecutable'):
            self.evaluate(self.record(),dict(task_fulfillment='not_applicable'))

    def test_control_without_reference_is_separately_excluded(self):
        self.config['architecture']='reference_clips'
        row=self.record(None,'error');row['error']={'type':'ReferenceNotApplicable'}
        e=self.evaluate(row)
        self.assertEqual(e['response_outcome'],'control_not_submitted')
        self.assertEqual(e['error_categories'],[])

    def test_legacy_reference_policy_preserves_behavior(self):
        self.assertEqual(reference_policy({'reference_status':'approved','goals_ref':['go(kitchen)']}),(True,True,None))
        self.assertEqual(reference_policy({'reference_status':'approved','goals_ref':None}),(False,False,None))

    def test_all_sixteen_approved_limit_cases_are_evaluable(self):
        refs=read_jsonl(REPO/'data/final_v1_20261108/referencias.jsonl')
        special=[r for r in refs if r['goals_ref'] is None and r['expected_task_evaluable']]
        self.assertEqual(len(special),16)
        for ref in special:
            with self.subTest(case=ref['id']):
                task,control,classes=reference_policy(ref)
                self.assertTrue(task);self.assertFalse(control);self.assertIn('plan',classes)

    def test_summary_distinguishes_outcomes_and_blocks(self):
        row=self.record('rejected')
        self.evaluate(row,dict(task_fulfillment='fail',domain_response_correct=True))
        other=copy.deepcopy(self.ref);other.update(id='SYNTHETIC-2',block='ambiguity',expected_task_evaluable=False,admissible_response_classes=['clarification'])
        append_jsonl(self.folder/'references.jsonl',other)
        second=self.record('clarification');second.update(case_id=other['id'])
        append_jsonl(self.folder/'results.jsonl',second)
        # Both runs reviewed against the same updated reference artifact, in a new version.
        path=self.folder/'both_reviews.jsonl'
        for result,fulfillment in [(row,'fail'),(second,'not_applicable')]:
            append_jsonl(path,dict(run_id=result['run_id'],reference_version=digest(self.folder/'references.jsonl'),
                reviewer='simulated reviewer',reviewed_at_utc='2026-11-08T00:00:00Z',task_fulfillment=fulfillment,domain_response_correct=True))
        evaluate_campaign(self.folder,evaluator_version='2.0-reviewed',reviews=path)
        summary=summarize(self.folder,evaluator_version='2.0-reviewed')
        limits=summary['by_block']['limits']['primary_first_attempt_per_repetition']['gpt_direct']
        self.assertEqual(limits['outcome_limit_recognized'],1)
        self.assertEqual(limits['domain_response_correct_rate']['value'],1)
        self.assertEqual(summary['by_block']['ambiguity']['primary_first_attempt_per_repetition']['gpt_direct']['outcome_clarification_adequate'],1)
        self.assertIsNone(summary['primary_first_attempt_per_repetition']['gpt_direct']['domain_response_correct_rate']['value'])
