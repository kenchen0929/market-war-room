"""Offline distribution invariants; no accounts, installs, publication or model calls."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('distribution',ROOT/'scripts/build_distribution.py')
builder=importlib.util.module_from_spec(spec);spec.loader.exec_module(builder)


class Distribution(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='mwr distribution ');self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'source'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('.git','.local','dist','__pycache__','.DS_Store'))
        self.provenance=patch.object(builder,'source_info',return_value={'version':builder.VERSION,'commit':'a'*40,'working_tree_modified':False})
        self.provenance.start();self.addCleanup(self.provenance.stop)

    def test_bundle_resolves_internal_links_and_unique_anchors(self):
        files=builder.reading_files(self.root);full=files['llms-full.txt'].decode()
        ids=re.findall(r'<a id="([^"]+)"',full)
        self.assertEqual(len(ids),len(set(ids)))
        refs=re.findall(r'\]\(#([^\s)]+)\)',full)
        self.assertTrue(refs);self.assertTrue(set(refs)<=set(ids),set(refs)-set(ids))
        self.assertNotIn('Source: agents/openai.yaml',full)
        self.assertIn((self.root/'LICENSE').read_text().strip(),full)
        self.assertIn((self.root/'runtime/AGENT_REACH_LICENSE.txt').read_text().strip(),full)
        for source in (self.root/'references').glob('*.md'):
            self.assertIn('Source: '+source.relative_to(self.root).as_posix(),full)

    def test_check_detects_stale_source_without_writing(self):
        builder.build(self.root)
        before=(self.root/'llms-full.txt').read_bytes()
        with (self.root/'references/scope.md').open('a') as file:file.write('\nChanged source.\n')
        with self.assertRaisesRegex(ValueError,'stale'):builder.build(self.root,check=True)
        self.assertEqual((self.root/'llms-full.txt').read_bytes(),before)

    def test_archives_checksums_and_site_are_reproducible(self):
        for directory in ('first','second'):builder.build(self.root,self.root/directory)
        for name in ('market-war-room-skill.zip','llms-full.txt','SHA256SUMS','build-info.json'):
            self.assertEqual((self.root/'first'/name).read_bytes(),(self.root/'second'/name).read_bytes())
        for row in (self.root/'first/SHA256SUMS').read_text().splitlines():
            digest,name=row.split('  ')
            self.assertEqual(digest,hashlib.sha256((self.root/'first'/name).read_bytes()).hexdigest())

    def test_install_zip_includes_runtime_and_excludes_private_or_contributor_files(self):
        (self.root/'.market').mkdir();(self.root/'.market/private.md').write_text('PRIVATE_SENTINEL')
        builder.build(self.root)
        with zipfile.ZipFile(self.root/'dist/market-war-room-skill.zip') as archive:
            names=archive.namelist()
            for name in ('scripts/mwr.py','scripts/reach_worker.py','runtime/upstream.json','runtime/dependencies.lock.txt','THIRD_PARTY_NOTICES.md'):
                self.assertIn('market-war-room/'+name,names)
            self.assertFalse(any('/.market/' in name or '/docs/' in name or '/tests/' in name or 'check_report_browser' in name for name in names))
            self.assertFalse(any('PRIVATE_SENTINEL' in archive.read(name).decode() for name in names))
            destination=self.root/'isolated install';archive.extractall(destination)
        result=subprocess.run([sys.executable,'-B',str(ROOT/'scripts/validate.py'),str(destination/'market-war-room')],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        env=dict(os.environ,MWR_RUNTIME_HOME=str(self.root/'never installed'))
        run=subprocess.run([sys.executable,'-B',str(destination/'market-war-room/scripts/mwr.py'),'setup'],env=env,capture_output=True,text=True)
        self.assertEqual(run.returncode,0,run.stderr);self.assertTrue(json.loads(run.stdout)['plan_only'])
        self.assertFalse((self.root/'never installed').exists())

    def test_site_is_rebuilt_from_allowlist_not_previous_output(self):
        builder.build(self.root)
        leak=self.root/'dist/site/private.txt';leak.write_text('PRIVATE_SENTINEL')
        builder.build(self.root)
        self.assertFalse(leak.exists())
        names={p.relative_to(self.root/'dist/site').as_posix() for p in (self.root/'dist/site').rglob('*') if p.is_file()}
        self.assertEqual(names,{'index.html','.nojekyll','llms.txt','llms-full.txt','LICENSE','THIRD_PARTY_NOTICES.md','runtime/AGENT_REACH_LICENSE.txt','examples/offline-service-comparison/report.html'})
        self.assertEqual((self.root/'dist/site/examples/offline-service-comparison/report.html').read_bytes(),(self.root/'examples/offline-service-comparison/report.html').read_bytes())

    def test_symlink_input_is_not_bundled(self):
        outside=Path(self.temp.name)/'private.md';outside.write_text('private')
        try:(self.root/'references/linked.md').symlink_to(outside)
        except OSError:self.skipTest('Symlinks unavailable')
        with self.assertRaisesRegex(ValueError,'Unsafe'):builder.build(self.root)

    def test_unowned_or_symlink_output_is_not_overwritten(self):
        output=self.root/'existing';output.mkdir();(output/'keep').write_text('keep')
        with self.assertRaisesRegex(ValueError,'owned'):builder.build(self.root,output)
        self.assertEqual((output/'keep').read_text(),'keep')
        builder.build(self.root)
        artifact=self.root/'dist/market-war-room-skill.zip';artifact.unlink()
        try:artifact.symlink_to(output/'keep')
        except OSError:self.skipTest('Symlinks unavailable')
        with self.assertRaisesRegex(ValueError,'Unsafe'):builder.build(self.root)
        self.assertEqual((output/'keep').read_text(),'keep')

    def test_release_refuses_dirty_or_stale_sources(self):
        builder.build(self.root)
        with patch.object(builder,'source_info',return_value={'working_tree_modified':True}):
            with self.assertRaisesRegex(ValueError,'clean committed'):builder.build(self.root,release=True)
        with (self.root/'SKILL.md').open('a') as file:file.write('\nchanged\n')
        with self.assertRaisesRegex(ValueError,'Regenerate'):builder.build(self.root,release=True)


if __name__=='__main__':unittest.main()
