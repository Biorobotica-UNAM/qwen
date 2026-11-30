"""Offline contract correction: preserve raw records and strict run integrity."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from experiments import campaign
from experiments.common import append_jsonl, digest, new_record, read_json, read_jsonl, REPO
from experiments.evaluate import summarize
from experiments.reevaluate import reevaluate_align, verify_reevaluation


class AlignReevaluationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name);self.folder=self.base/'historical'
        schema=read_json(REPO/'chatgpt_planner/response_schema.json')
        schema['properties']['plan']['items']['properties']['action']['enum'].remove('align')
        self.old_schema=self.base/'legacy.json';self.old_schema.write_text(json.dumps(schema))
        inputs=self.base/'inputs.jsonl';refs=self.base/'references.jsonl'
        for key in ['ALIGN','UNKNOWN','TECHNICAL']:
            append_jsonl(inputs,{'id':key,'input':'Find an apple at the table. '+key})
            append_jsonl(refs,{'id':key,'input':'Find an apple at the table. '+key,
                              'reference_status':'approved','goals_ref':['go(table)','find(apple, kind=object)'],
                              'expected_task_evaluable':True,'control_applicable':True,'block':'synthetic'})
        snapshot=campaign.snapshot
        def old_snapshot(directory,source,name):
            return snapshot(directory,self.old_schema if name=='plan_contract_schema.json' else source,name)
        with patch.object(campaign,'snapshot',side_effect=old_snapshot), \
             patch.object(campaign,'source_inventory',return_value=[]):
            self.manifest=campaign.initialize(self.folder,inputs,['reference_clips'],references=refs)
        config=self.manifest['configs'][0]
        for case in read_jsonl(inputs):
            row=new_record(self.manifest,config,case,1,1)
            row.update(execution_status='completed',response_kind='plan',plan=[
                {'step':1001,'robot':'Justina','action':'align' if case['id']=='ALIGN' else 'unknown',
                 'params':['table']},
                {'step':1002,'robot':'Justina','action':'say','params':['task completed']}])
            row['validation'].update(response_schema_valid=True,goals_schema_valid=True,plan_contract_valid=False)
            if case['id']=='TECHNICAL':
                row.update(execution_status='error',response_kind=None,plan=None,
                           error={'type':'FixtureError','stage':'planning'})
            append_jsonl(self.folder/'resultados.jsonl',row)
        (self.folder/'evaluaciones.jsonl').write_text('{"historical":"unchanged"}\n')

    def test_only_align_is_corrected_and_no_original_is_changed(self):
        before={str(p.relative_to(self.folder)):digest(p) for p in self.folder.rglob('*') if p.is_file()}
        out=self.base/'revised'
        self.assertEqual(reevaluate_align(self.folder,out),3)
        self.assertEqual(before,{str(p.relative_to(self.folder)):digest(p) for p in self.folder.rglob('*') if p.is_file()})
        rows=read_jsonl(out/'evaluaciones.jsonl')
        self.assertTrue(rows[0]['plan_contract_valid'])
        self.assertEqual(rows[0]['task_fulfillment'],'pending')
        self.assertIsNone(rows[0]['semantic_correct'])
        self.assertFalse(rows[1]['plan_contract_valid'])
        self.assertEqual(rows[1]['task_fulfillment'],'fail')
        self.assertEqual(rows[2]['response_outcome'],'technical_failure')
        with self.assertRaisesRegex(ValueError,'código o contrato cambió'):
            campaign.load_campaign(self.folder)
        summary=summarize(self.folder,evaluation_directory=out)
        self.assertTrue(summary['historical_revalidation'])
        self.assertEqual(summary['primary_first_attempt_per_repetition']['reference_clips']['plan_contract_valid_true'],1)

    def test_existing_output_and_output_inside_source_are_rejected(self):
        for out in (self.folder,self.folder/'revised',self.base):
            with self.subTest(out=out),self.assertRaises(ValueError):
                reevaluate_align(self.folder,out)

    def test_tampered_original_artifact_is_rejected(self):
        schema=self.folder/self.manifest['plan_contract_schema']['path']
        schema.write_text('{}')
        with self.assertRaisesRegex(ValueError,'Artefacto modificado'):
            reevaluate_align(self.folder,self.base/'revised')

    def test_additional_schema_changes_are_rejected(self):
        original_read=read_json
        def changed_schema(path):
            value=original_read(path)
            if Path(path)==REPO/'chatgpt_planner/response_schema.json':
                value=copy.deepcopy(value);value['properties']['message']['description']='unrelated change'
            return value
        with patch('experiments.reevaluate.read_json',side_effect=changed_schema), \
             self.assertRaisesRegex(ValueError,'únicamente agregar align'):
            reevaluate_align(self.folder,self.base/'revised')

    def test_external_evaluation_and_source_tampering_are_detected(self):
        out=self.base/'revised';reevaluate_align(self.folder,out)
        original=(out/'evaluaciones.jsonl').read_text()
        (out/'evaluaciones.jsonl').write_text('')
        with self.assertRaisesRegex(ValueError,'artefactos de reevaluación cambiaron'):
            verify_reevaluation(self.folder,out)
        (out/'evaluaciones.jsonl').write_text(original)
        source=self.folder/'resultados.jsonl'
        source.write_text(source.read_text()+'\n')
        with self.assertRaisesRegex(ValueError,'evidencia original actual'):
            verify_reevaluation(self.folder,out)

