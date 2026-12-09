"""Offline lifecycle and permission regression tests; mocks never install or query."""

import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch, Mock

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('mwr_runtime', ROOT/'scripts/mwr.py')
mwr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mwr)


class ManagedRuntime(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='mwr lifecycle ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)/'runtime'
        self.env = patch.dict(os.environ, {'MWR_RUNTIME_HOME':str(self.root)})
        self.env.start();self.addCleanup(self.env.stop)
        self.manifest = mwr.specification()

    def cli(self, *args):
        output=io.StringIO()
        with contextlib.redirect_stdout(output): code=mwr.main(list(args))
        return code,json.loads(output.getvalue())

    def fake_release(self):
        mwr.owned(self.root, create=True)
        name=mwr.fingerprint(self.manifest)+'-'+'a'*12
        release=self.root/'releases'/name
        release.mkdir(parents=True)
        (release/'reach_worker.py').write_bytes((ROOT/'scripts/reach_worker.py').read_bytes())
        mwr.write_json(release/'receipt.json',{'fingerprint':mwr.fingerprint(self.manifest),
                                             'worker_sha256':mwr.digest(release/'reach_worker.py')})
        mwr.write_json(self.root/'config.json',{'active':name,'online_enabled':True})
        return release

    def test_manifest_and_lock_are_integrity_checked(self):
        self.assertEqual(self.manifest['repository'],'Panniantong/Agent-Reach')
        with patch.object(mwr,'digest',return_value='bad'):
            with self.assertRaisesRegex(mwr.RuntimeFailure,'hash'):mwr.specification()

    def test_setup_without_yes_is_plan_only_and_creates_nothing(self):
        with patch.object(mwr.urllib.request,'urlopen') as network:
            code,out=self.cli('setup')
        self.assertEqual(code,0);self.assertTrue(out['plan_only'])
        self.assertFalse(self.root.exists());network.assert_not_called()

    def test_update_and_remove_without_yes_do_not_mutate(self):
        release=self.fake_release();before=(self.root/'config.json').read_bytes()
        for command in ('update','remove'):
            self.assertTrue(self.cli(command)[1]['plan_only'])
        self.assertEqual((self.root/'config.json').read_bytes(),before)
        self.assertTrue(release.exists())

    def test_missing_runtime_has_actionable_error(self):
        self.assertEqual(self.cli('status')[1]['error']['code'],'NEED_SETUP')

    def test_failed_first_setup_can_be_retried(self):
        mwr.owned(self.root,create=True)
        with patch.object(mwr,'install',return_value={'ok':True}) as install:
            self.assertEqual(self.cli('setup','--yes')[0],0)
        install.assert_called_once()

    def test_concurrent_lifecycle_is_refused_without_removing_lock(self):
        mwr.owned(self.root,create=True)
        (self.root/'operation.lock').mkdir()
        with patch.object(mwr,'install') as install:
            self.assertEqual(self.cli('setup','--yes')[1]['error']['code'],'RUNTIME_BUSY')
        install.assert_not_called();self.assertTrue((self.root/'operation.lock').is_dir())

    def test_unsupported_interpreter_is_not_automatically_downloaded(self):
        with patch.object(mwr.shutil,'which',return_value=None),patch.object(mwr.subprocess,'run',return_value=Mock(stdout='["cpython", [3,14], "t"]')) as run:
            with self.assertRaises(mwr.RuntimeFailure) as error:mwr.create_environment(self.root)
        self.assertEqual(error.exception.code,'PYTHON_REQUIRED');self.assertEqual(run.call_count,1)

    def test_existing_unowned_directory_is_preserved(self):
        self.root.mkdir();(self.root/'user-work.txt').write_text('keep')
        self.assertEqual(self.cli('setup','--yes')[1]['error']['code'],'UNOWNED_DIRECTORY')
        self.assertEqual((self.root/'user-work.txt').read_text(),'keep')

    def test_home_repository_and_relative_roots_are_refused(self):
        for value in (str(Path.home()),str(ROOT),'.',str(ROOT.parent)):
            with self.subTest(value=value),patch.dict(os.environ,{'MWR_RUNTIME_HOME':value}):
                with self.assertRaises(mwr.RuntimeFailure):mwr.runtime_root()

    def test_symlink_root_is_refused(self):
        outside=Path(self.temp.name)/'outside';outside.mkdir()
        try:self.root.symlink_to(outside,target_is_directory=True)
        except OSError:self.skipTest('Symlinks unavailable')
        self.assertEqual(self.cli('setup','--yes')[1]['error']['code'],'UNSAFE_PATH')

    def test_query_requires_shareable_input_confirmation(self):
        with patch.object(mwr,'call_worker') as call:
            self.assertEqual(self.cli('search','public topic')[1]['error']['code'],'PUBLIC_INPUT_REQUIRED')
        call.assert_not_called()

    def test_query_and_timeout_limits_are_validated_before_execution(self):
        for options in (['--limit','11'],['--limit','0'],['--timeout','nan'],['--timeout','61']):
            self.assertEqual(self.cli('search','public topic','--public-input',*options)[1]['error']['code'],'BAD_INPUT')

    def test_urls_refuse_credentials_private_ips_ports_and_signed_queries(self):
        for url in ('file:///etc/passwd','http://example.com','https://127.0.0.1','https://169.254.169.254',
                    'https://localhost','https://service.local','https://127.1','https://service.lan','https://u:p@example.com',
                    'https://example.com:8443','https://example.com/?token=secret','https://example.com/#private'):
            with self.subTest(url=url),self.assertRaises(mwr.RuntimeFailure):mwr.validate_input('web','read',url)

    def test_github_target_is_limited_to_repository_issue_or_pr(self):
        for target in ('Panniantong/Agent-Reach','https://github.com/Panniantong/Agent-Reach/issues/1'):
            self.assertEqual(mwr.validate_input('github','read',target),target)
        for target in ('../private','https://github.com/settings','https://evil.invalid/a/b','https://github.com/a/b/actions'):
            with self.subTest(target=target),self.assertRaises(mwr.RuntimeFailure):mwr.validate_input('github','read',target)

    def test_secrets_proxies_and_pythonpath_not_inherited(self):
        with patch.dict(os.environ,{'GH_TOKEN':'fake','GITHUB_TOKEN':'fake','HTTP_PROXY':'fake','PYTHONPATH':'fake','OPENAI_API_KEY':'fake'}):
            clean=mwr.clean_environment()
        for name in ('GH_TOKEN','GITHUB_TOKEN','HTTP_PROXY','PYTHONPATH','OPENAI_API_KEY','HOME'):
            self.assertNotIn(name,clean)

    def test_disable_prevents_query_and_keeps_runtime(self):
        release=self.fake_release()
        self.assertEqual(self.cli('disable')[0],0)
        with patch.object(mwr,'call_worker') as call:
            self.assertEqual(self.cli('search','public','--public-input')[1]['error']['code'],'ONLINE_DISABLED')
        call.assert_not_called();self.assertTrue(release.exists())

    def test_status_is_offline(self):
        self.fake_release()
        with patch.object(mwr,'call_worker') as call,patch.object(mwr.urllib.request,'urlopen') as network:
            out=self.cli('status')[1]
        self.assertEqual(out['live_access'],'not_verified');call.assert_not_called();network.assert_not_called()

    def test_tampered_worker_is_not_executed(self):
        release=self.fake_release();(release/'reach_worker.py').write_text('bad')
        with patch.object(mwr.subprocess,'run') as process:
            self.assertEqual(self.cli('doctor')[1]['error']['code'],'INTEGRITY_FAILED')
        process.assert_not_called()

    def test_worker_timeout_does_not_fallback(self):
        release=self.fake_release()
        with patch.object(mwr.subprocess,'run',side_effect=subprocess.TimeoutExpired('worker',1)):
            with self.assertRaises(mwr.RuntimeFailure) as error:mwr.call_worker(release,{'action':'probe'})
        self.assertEqual(error.exception.code,'TIMEOUT')

    def test_archive_hash_failure_cleans_candidate_not_previous_release(self):
        old=self.fake_release();before=(self.root/'config.json').read_bytes()
        response=Mock();response.__enter__=Mock(return_value=response);response.__exit__=Mock(return_value=False)
        response.read.return_value=b'bad archive'
        with patch.object(mwr.urllib.request,'urlopen',return_value=response),self.assertRaises(mwr.RuntimeFailure):
            mwr.install(self.root,self.manifest)
        self.assertTrue(old.exists());self.assertEqual((self.root/'config.json').read_bytes(),before)
        self.assertEqual(len(list((self.root/'releases').iterdir())),1)

    def test_successful_install_switches_only_after_probe(self):
        payload=b'approved archive';manifest=dict(self.manifest,sha256=hashlib.sha256(payload).hexdigest())
        response=Mock();response.__enter__=Mock(return_value=response);response.__exit__=Mock(return_value=False)
        response.read.return_value=payload
        def probe(*args,**kwargs):
            self.assertFalse((self.root/'config.json').exists())
            return {'ok':True,'version':manifest['version']}
        with patch.object(mwr.urllib.request,'urlopen',return_value=response),patch.object(mwr,'create_environment'),\
             patch.object(mwr.subprocess,'run',return_value=Mock(returncode=0)),patch.object(mwr,'call_worker',side_effect=probe):
            result=mwr.install(self.root,manifest)
        self.assertTrue(result['ok']);self.assertTrue(mwr.read_json(self.root/'config.json')['online_enabled'])

    def test_failed_candidate_probe_preserves_previous_release(self):
        old=self.fake_release();before=(self.root/'config.json').read_bytes()
        payload=b'approved archive';manifest=dict(self.manifest,sha256=hashlib.sha256(payload).hexdigest())
        response=Mock();response.__enter__=Mock(return_value=response);response.__exit__=Mock(return_value=False)
        response.read.return_value=payload
        with patch.object(mwr.urllib.request,'urlopen',return_value=response),patch.object(mwr,'create_environment'),\
             patch.object(mwr.subprocess,'run',return_value=Mock(returncode=0)),patch.object(mwr,'call_worker',return_value={'ok':False}):
            with self.assertRaises(mwr.RuntimeFailure):mwr.install(self.root,manifest)
        self.assertTrue(old.exists());self.assertEqual((self.root/'config.json').read_bytes(),before)
        self.assertEqual(len(list((self.root/'releases').iterdir())),1)

    def test_installer_diagnostic_never_overwrites_symlink_target(self):
        mwr.owned(self.root,create=True)
        outside=Path(self.temp.name)/'private-file';outside.write_text('keep')
        try:(self.root/'last-install-error.log').symlink_to(outside)
        except OSError:self.skipTest('Symlinks unavailable')
        payload=b'approved archive';manifest=dict(self.manifest,sha256=hashlib.sha256(payload).hexdigest())
        response=Mock();response.__enter__=Mock(return_value=response);response.__exit__=Mock(return_value=False)
        response.read.return_value=payload
        with patch.object(mwr.urllib.request,'urlopen',return_value=response),patch.object(mwr,'create_environment'),\
             patch.object(mwr.subprocess,'run',return_value=Mock(returncode=1,stderr='failed install')):
            with self.assertRaises(mwr.RuntimeFailure):mwr.install(self.root,manifest)
        self.assertEqual(outside.read_text(),'keep')

    def test_remove_deletes_only_owned_runtime(self):
        outside=Path(self.temp.name)/'user-work';outside.write_text('keep')
        self.fake_release();self.assertEqual(self.cli('remove','--yes')[0],0)
        self.assertFalse(self.root.exists());self.assertEqual(outside.read_text(),'keep')

    def test_failed_removal_preserves_ownership_for_retry(self):
        self.fake_release()
        with patch.object(mwr.shutil,'rmtree',side_effect=PermissionError('denied')):
            self.assertEqual(self.cli('remove','--yes')[1]['error']['code'],'REMOVE_FAILED')
        self.assertEqual(mwr.owned(self.root),self.root.resolve())
        self.assertEqual(self.cli('remove','--yes')[0],0)

    def test_directory_metadata_race_has_bounded_retry(self):
        self.fake_release();real_remove=mwr.shutil.rmtree
        calls=[]
        def remove(path):
            calls.append(path)
            if len(calls)==1:raise OSError(mwr.errno.ENOTEMPTY,'directory metadata changed')
            real_remove(path)
        with patch.object(mwr.shutil,'rmtree',side_effect=remove):
            self.assertEqual(self.cli('remove','--yes')[0],0)
        self.assertEqual(len(calls),3);self.assertFalse(self.root.exists())

    def test_current_update_reuses_pinned_runtime_without_download(self):
        self.fake_release()
        with patch.object(mwr,'call_worker',return_value={'ok':True}),patch.object(mwr.urllib.request,'urlopen') as network:
            code,out=self.cli('update','--yes')
        self.assertEqual(code,0);self.assertFalse(out['changed']);network.assert_not_called()

    def test_update_keeps_disabled_runtime_disabled(self):
        self.fake_release();self.assertEqual(self.cli('disable')[0],0)
        with patch.object(mwr,'call_worker',return_value={'ok':True}):
            self.assertEqual(self.cli('update','--yes')[1]['status'],'disabled')
        self.assertFalse(mwr.read_json(self.root/'config.json')['online_enabled'])
        with patch.object(mwr,'call_worker') as worker:
            self.assertEqual(self.cli('search','public','--public-input')[1]['error']['code'],'ONLINE_DISABLED')
        worker.assert_not_called()

    def test_rebuilt_update_keeps_disabled_state(self):
        release=self.fake_release();self.cli('disable')
        receipt=mwr.read_json(release/'receipt.json');receipt['fingerprint']='old-version'
        mwr.write_json(release/'receipt.json',receipt)
        with patch.object(mwr,'install',return_value={'ok':True}) as install:
            self.assertEqual(self.cli('update','--yes')[0],0)
        self.assertIs(install.call_args.kwargs['online_enabled'],False)


if __name__=='__main__':unittest.main()
