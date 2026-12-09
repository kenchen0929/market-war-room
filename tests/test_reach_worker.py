"""Exercise provider routing without upstream imports or network access."""

import importlib.util
import io
import json
import os
from pathlib import Path
import socket
import ssl
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import urllib.error

spec = importlib.util.spec_from_file_location('reach_worker', Path(__file__).resolve().parents[1]/'scripts/reach_worker.py')
worker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(worker)


class PublicWorker(unittest.TestCase):
    def test_protocol_accepts_maximum_unicode_query(self):
        for value in ('研究' * 1000, '\U0001f680' * 2000):
            request={'action':'search','channel':'web','value':value,'limit':1,'timeout':20}
            self.assertEqual(worker.read_request(io.StringIO(json.dumps(request))),request)

    def test_protocol_rejects_oversized_or_nonobject_input(self):
        for payload in (' '*32769, '[]'):
            with self.assertRaises(ValueError):worker.read_request(io.StringIO(payload))

    def setUp(self):
        class ReachError(Exception):
            def __init__(self, code, message):
                super().__init__(message)
                self.code=code
        self.web=Mock();self.github=Mock();self.http=Mock(return_value=b'{}')
        modules={}
        def module(name,**values):
            item=ModuleType(name);item.__dict__.update(values);modules[name]=item
        module('certifi',where=lambda:'/test-ca.pem')
        module('agent_reach',__version__='test')
        module('agent_reach.channels.web',WebChannel=Mock(return_value=self.web))
        module('agent_reach.channels.github',GitHubChannel=self.github)
        module('agent_reach.runtime.result',ReachError=ReachError,
               classify=lambda error:SimpleNamespace(code=getattr(error,'code','UPSTREAM_BROKEN')))
        module('agent_reach.runtime.run',http_request=self.http)
        self.patch=patch.dict(sys.modules,modules);self.patch.start();self.addCleanup(self.patch.stop)
        self.environment=patch.dict(os.environ,{});self.environment.start();self.addCleanup(self.environment.stop)
        self.request={'action':'search','channel':'web','value':'public topic','limit':1,'timeout':5}

    def test_search_uses_exa_and_discards_raw_provider_fields(self):
        self.web._exa_search.return_value=[{'title':'Public','text':'x'*60000,'raw':{'secret':'discard'}}]*2
        result=worker.execute(self.request)
        self.assertTrue(result['ok']);self.assertEqual(result['backend'],'exa')
        self.assertEqual(len(result['items']),1);self.assertEqual(len(result['items'][0]['text']),50000)
        self.assertNotIn('raw',result['items'][0]);self.assertFalse(result['completeness_verified'])
        self.assertEqual(os.environ['SSL_CERT_FILE'],'/test-ca.pem')
        self.web._jina_read.assert_not_called()

    def test_reader_does_not_fall_back_or_repeat_private_exception(self):
        self.web._jina_read.side_effect=ValueError('confidential message')
        result=worker.execute(dict(self.request,action='read'))
        self.assertFalse(result['ok']);self.assertNotIn('confidential',str(result))
        self.web._exa_search.assert_not_called();self.web._exa_read.assert_not_called()

    def test_github_supplies_fixed_anonymous_client(self):
        def read(get,value,timeout):
            get('/repos/public/repository',timeout)
            return [{'url':'https://github.com/public/repository'}]
        self.github._read.side_effect=read
        result=worker.execute(dict(self.request,action='read',channel='github'))
        self.assertTrue(result['ok']);self.assertEqual(result['backend'],'github-api-anonymous')
        args,kwargs=self.http.call_args
        self.assertEqual(args[0],'https://api.github.com/repos/public/repository')
        self.assertNotIn('Authorization',kwargs['headers'])
        self.github._api_get.assert_not_called()

    def test_github_client_refuses_other_api_paths(self):
        self.github._read.side_effect=lambda get,value,timeout:get('/user',timeout)
        result=worker.execute(dict(self.request,action='read',channel='github'))
        self.assertEqual(result['error']['code'],'BAD_INPUT');self.http.assert_not_called()

    def test_tls_and_dns_failures_have_safe_specific_codes(self):
        for reason,code in [(ssl.SSLCertVerificationError('certificate'),'TLS_VERIFICATION_FAILED'),
                            (socket.gaierror('private host detail'),'NETWORK_UNAVAILABLE')]:
            self.web._exa_search.side_effect=urllib.error.URLError(reason)
            result=worker.execute(self.request)
            self.assertEqual(result['error']['code'],code)
            self.assertNotIn('private host detail',str(result))

    def test_other_channels_never_execute(self):
        self.assertFalse(worker.execute(dict(self.request,channel='youtube'))['ok'])
        self.http.assert_not_called();self.web._exa_search.assert_not_called()


if __name__=='__main__':unittest.main()
