"""Selección de base desde el adaptador, sin cargar pesos."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
from qwen_gpsr.runtime import inference


class ModelVariantTests(unittest.TestCase):
    def test_output_limit_diagnostics_distinguish_eos_from_exhaustion(self):
        for suffix,decoded,limit,reached,eos in [
            ([4,9],'{"goals":["go(kitchen)"]}',8,False,True),
            ([4,4],'{"goals":[',2,True,False),
        ]:
            with self.subTest(suffix=suffix):
                tokens=inference.torch.tensor([[1,2]])
                class Inputs(dict):
                    def to(self,device):return self
                tokenizer=Mock(eos_token_id=9,eos_token='<eos>',pad_token_id=9)
                tokenizer.return_value=Inputs(input_ids=tokens)
                tokenizer.convert_tokens_to_ids.return_value=9
                tokenizer.decode.return_value=decoded
                model=Mock()
                model.generate.return_value=inference.torch.tensor([[1,2]+suffix])
                with patch.object(inference,'model_input_device',return_value='cpu'):
                    result=inference.translate('go kitchen',model,tokenizer,
                                               return_normalized=True,max_new_tokens=limit)
                self.assertEqual(model.generate.call_args.kwargs['max_new_tokens'],limit)
                self.assertEqual(result['generation']['generated_tokens'],2)
                self.assertEqual(result['generation']['token_limit_reached'],reached)
                self.assertEqual(result['generation']['eos_emitted'],eos)
                self.assertEqual('error' in result,not eos)

    def test_adapter_selects_its_base_model(self):
        for size in ('3B','7B'):
            with self.subTest(size=size), tempfile.TemporaryDirectory() as directory:
                expected='Qwen/Qwen2.5-'+size
                (Path(directory)/'adapter_config.json').write_text(json.dumps({'base_model_name_or_path':expected}))
                with patch.object(inference,'BitsAndBytesConfig'), \
                     patch.object(inference,'load_model_config') as config, \
                     patch.object(inference.AutoModelForCausalLM,'from_pretrained') as base, \
                     patch.object(inference.PeftModel,'from_pretrained') as adapter:
                    inference.load_model('fixture-dtype',adapter_path=directory)
                    config.assert_called_once_with(expected)
                    self.assertEqual(base.call_args.args[0],expected)
                    adapter.assert_called_once_with(base.return_value,directory)
