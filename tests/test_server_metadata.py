"""Contrato HTTP real con backend simulado, sin cargar Qwen."""
from http.server import ThreadingHTTPServer
import json
import threading
import time
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
from pathlib import Path
import tempfile
import urllib.error
import urllib.request

from qwen_gpsr.runtime.server import QwenBackend, QwenRequestHandler, QwenHTTPServer
from qwen_gpsr.runtime.reproducibility import metadata


class ServerMetadataTests(unittest.TestCase):
    def test_configured_output_limit_is_used_and_fingerprinted(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory)/'adapter_config.json').write_text('{"base_model_name_or_path":"fixture"}')
            inference=SimpleNamespace(MAX_NEW_TOKENS=128)
            model=SimpleNamespace(config=SimpleNamespace(_commit_hash='fixture'),
                                  generation_config=SimpleNamespace(to_dict=lambda:{}))
            default=metadata(directory,inference,model,{})
            configured=metadata(directory,inference,model,{},max_new_tokens=512)
            self.assertEqual(default['generation']['max_new_tokens'],128)
            self.assertEqual(configured['generation']['max_new_tokens'],512)
            self.assertNotEqual(default['effective_config_sha256'],configured['effective_config_sha256'])
        backend=object.__new__(QwenBackend)
        backend.lock=threading.Lock();backend.max_new_tokens=512
        backend.model=Mock();backend.tokenizer=Mock();backend.normalizer=Mock()
        with patch('qwen_gpsr.runtime.server.ProcessResources') as resources, \
             patch('qwen_gpsr.runtime.server.inference.translate',return_value={'prediction':{}}) as translate:
            resources.return_value.__enter__.return_value.result={'status':'fixture'}
            backend.translate('go kitchen')
            self.assertEqual(translate.call_args.kwargs['max_new_tokens'],512)

    def test_disconnect_is_logged_once_without_second_response(self):
        for failure_point in ('end_headers', 'write'):
            for error in (BrokenPipeError, ConnectionResetError):
                with self.subTest(failure_point=failure_point,error=error):
                    handler=object.__new__(QwenRequestHandler)
                    handler.send_response=Mock()
                    handler.send_header=Mock()
                    handler.end_headers=Mock()
                    handler.wfile=Mock()
                    handler.log_error=Mock()
                    target=handler.end_headers if failure_point=='end_headers' else handler.wfile.write
                    target.side_effect=error('client disconnected')
                    handler._send_json({'ok':True})
                    handler._send_error(500,'must not try another response')
                    handler.send_response.assert_called_once_with(200)
                    handler.log_error.assert_called_once()
                    self.assertTrue(handler.close_connection)

    def test_disconnected_response_releases_request_activity(self):
        handler=object.__new__(QwenRequestHandler)
        handler.path='/translate';handler.headers={'X-Experiment-Run-ID':'disconnected'}
        handler.api_key=''
        handler.server=SimpleNamespace(activity_lock=threading.Lock(),active_requests=0,finished_requests={})
        handler._read_json=Mock(return_value={'command':'go kitchen'})
        handler.backend=SimpleNamespace(translate=Mock(return_value={'prediction':{'goals':['go(kitchen)']}}),
                                       metadata={'effective_config_sha256':'fixture'})
        handler.send_response=Mock();handler.send_header=Mock();handler.end_headers=Mock()
        handler.wfile=Mock();handler.wfile.write.side_effect=BrokenPipeError()
        handler.log_error=Mock()
        handler.do_POST()
        self.assertEqual(handler.server.active_requests,0)
        self.assertTrue(handler.server.finished_requests['disconnected'])
        handler.log_error.assert_called_once()
        handler.send_response.assert_called_once_with(200)

    def test_metadata_authentication_and_response_fingerprint(self):
        class Handler(QwenRequestHandler):
            api_key='fixture-secret'
            max_body_bytes=8192
            backend=SimpleNamespace(
                metadata={'effective_config_sha256':'fixture-digest','generation':{'do_sample':False}},
                adapter_path='fixture',started_at=time.time(),
                translate=lambda command:{'normalized_input':command,'prediction':{'goals':['go(kitchen)']}})
            def log_message(self,*args):pass
        server=QwenHTTPServer(('127.0.0.1',0),Handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        url=f'http://127.0.0.1:{server.server_port}'
        try:
            with self.assertRaises(urllib.error.HTTPError) as caught:
                urllib.request.urlopen(url+'/metadata')
            self.assertEqual(caught.exception.code,401)
            request=urllib.request.Request(url+'/metadata',headers={'Authorization':'Bearer fixture-secret'})
            with urllib.request.urlopen(request) as response:
                metadata=json.load(response)
            request=urllib.request.Request(url+'/translate',data=b'{"command":"go kitchen"}',
                headers={'Authorization':'Bearer fixture-secret','Content-Type':'application/json'})
            with urllib.request.urlopen(request) as response:
                payload=json.load(response)
            self.assertEqual(metadata['effective_config_sha256'],payload['effective_config_sha256'])
            self.assertEqual(payload['result']['prediction']['goals'],['go(kitchen)'])
            self.assertNotIn('fixture-secret',json.dumps(metadata))
        finally:server.shutdown();server.server_close();thread.join()

    def test_status_tracks_active_requests_and_finished_identity(self):
        release=threading.Event()
        entered=threading.Event()
        def translate(command):
            entered.set()
            release.wait(5)
            return {'prediction':{'goals':['go(kitchen)']}}
        class Handler(QwenRequestHandler):
            api_key='fixture-secret'
            max_body_bytes=8192
            backend=SimpleNamespace(metadata={'effective_config_sha256':'fixture'},translate=translate)
            def log_message(self,*args):pass
        server=QwenHTTPServer(('127.0.0.1',0),Handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        url=f'http://127.0.0.1:{server.server_port}'
        headers={'Authorization':'Bearer fixture-secret'}
        def status(rid):
            req=urllib.request.Request(url+'/status?run_id='+rid,headers=headers)
            with urllib.request.urlopen(req) as response:return json.load(response)
        def request():
            req=urllib.request.Request(url+'/translate',data=b'{"command":"go kitchen"}',
                headers={**headers,'X-Experiment-Run-ID':'run-1'})
            with urllib.request.urlopen(req) as response:response.read()
        client=threading.Thread(target=request)
        try:
            with self.assertRaises(urllib.error.HTTPError) as caught:
                urllib.request.urlopen(url+'/status?run_id=run-1')
            self.assertEqual(caught.exception.code,401)
            self.assertFalse(status('unknown')['request_finished'])
            client.start();self.assertTrue(entered.wait(2))
            busy=status('run-1')
            self.assertFalse(busy['idle']);self.assertEqual(busy['pending_requests'],1)
            self.assertFalse(busy['request_finished'])
            release.set();client.join(3)
            # Wait for handler finally, which follows writing the response.
            for _ in range(20):
                idle=status('run-1')
                if idle['request_finished']:break
                time.sleep(.01)
            self.assertTrue(idle['idle']);self.assertTrue(idle['request_finished'])
            self.assertEqual(idle['pending_requests'],0)
        finally:
            release.set()
            if client.ident:client.join(3)
            server.shutdown();server.server_close();thread.join()
