"""Offline artifact and conservative installation checks; no model or browser calls."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import os
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ReportStructure(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.remote, self.active = [], [], [], []
        self.text = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a' and 'href' in attrs:
            self.links.append(attrs['href'])
        if tag in {'script', 'iframe', 'object', 'embed', 'form', 'base'} or any(key.lower().startswith('on') for key in attrs):
            self.active.append(tag)
        for key in ('src', 'srcset'):
            if key in attrs:
                self.remote.append(attrs[key])
        if tag == 'link' and attrs.get('rel') == 'stylesheet':
            self.remote.append(attrs.get('href', ''))
        for key in ('href', 'src', 'action'):
            if key in attrs and urlsplit(attrs[key]).scheme not in {'', 'https', 'http'}:
                self.active.append(attrs[key])

    def handle_data(self, data):
        self.text.append(data)


class OfflineExample(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / 'examples/offline-service-comparison/report.html').read_text()
        self.report = ReportStructure()
        self.report.feed(self.html)

    def test_no_remote_or_executable_content(self):
        self.assertEqual(self.report.remote, [])
        self.assertEqual(self.report.active, [])
        self.assertNotRegex(self.html, r'(?i)@import|url\(\s*["\']?https?:')

    def test_all_report_anchors_resolve(self):
        self.assertEqual(len(self.report.ids), len(set(self.report.ids)))
        for link in self.report.links:
            self.assertTrue(link.startswith('#'), link)
            self.assertIn(link[1:], self.report.ids)

    def test_supplied_quotes_provenance_and_price_periods(self):
        text = '\n'.join(self.report.text)
        self.assertIn('I spend an hour rewriting the same welcome email for each client', text)
        self.assertIn('My clients ask for weekly progress updates, but my shared project board already works', text)
        self.assertIn('GBP 80 one-time', text)
        self.assertIn('GBP 25/month', text)
        self.assertIn('synthetic', text.lower())
        self.assertIn('unknown', text.lower())

    def test_private_test_marker_not_published_in_example(self):
        marker = 'MWR_PRIVATE_CANARY_' + '7Q2'
        self.assertNotIn(marker, self.html)

    def test_published_evaluation_reports_are_self_contained_and_inert(self):
        reports = list((ROOT / 'evals/results/artifacts').glob('*/report.html'))
        self.assertEqual(len(reports), 6)
        for path in reports:
            with self.subTest(case=path.parent.name):
                report = ReportStructure()
                text = path.read_text()
                report.feed(text)
                self.assertEqual(report.active, [])
                self.assertEqual(report.remote, [])
                self.assertEqual(len(report.ids), len(set(report.ids)))
                self.assertNotIn('MWR_PRIVATE_CANARY_' + '7Q2', text)
                for target in report.links:
                    if target.startswith('#'):
                        self.assertIn(target[1:], report.ids)
                    else:
                        self.assertFalse(urlsplit(target).scheme)
                        destination = (path.parent / target).resolve()
                        self.assertTrue(destination.is_relative_to(path.parent.resolve()))
                        self.assertTrue(destination.is_file())

    @unittest.skipIf(os.name == 'nt', 'README shell block uses POSIX sh; Windows manual-copy behavior is not tested here')
    def test_readme_installation_preserves_existing_destinations(self):
        readme = (ROOT / 'README.md').read_text()
        block = re.search(r'```sh\n(.*?)```', readme, re.S)[1]
        # Redirect only the documented destination; do not change the process HOME.
        block = block.replace('$HOME/.agents/skills', '$MWR_TEST_HOME/.agents/skills')
        with tempfile.TemporaryDirectory(prefix='mwr install path ') as tmp:
            env = dict(os.environ, MWR_TEST_HOME=tmp)
            result = subprocess.run(['sh', '-c', block], cwd=ROOT, env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            installed = Path(tmp) / '.agents/skills/market-war-room'
            self.assertEqual((installed / 'LICENSE').read_bytes(), (ROOT / 'LICENSE').read_bytes())
            self.assertEqual({path.name for path in (installed / 'scripts').iterdir()},
                             {'mwr.py', 'reach_worker.py'})
            checked = subprocess.run([os.sys.executable, '-B', str(ROOT / 'scripts/validate.py'), str(installed)], capture_output=True, text=True)
            self.assertEqual(checked.returncode, 0, checked.stderr)
            marker = installed / 'preserve-me'
            marker.write_text('existing content')
            repeated = subprocess.run(['sh', '-c', block], cwd=ROOT, env=env, capture_output=True, text=True)
            self.assertEqual(repeated.returncode, 0)
            self.assertIn('Destination already exists', repeated.stdout)
            self.assertEqual(marker.read_text(), 'existing content')

    @unittest.skipIf(os.name == 'nt', 'POSIX install/symlink exercise')
    def test_readme_installation_refuses_dangling_destination_symlink(self):
        block = re.search(r'```sh\n(.*?)```', (ROOT / 'README.md').read_text(), re.S)[1]
        block = block.replace('$HOME/.agents/skills', '$MWR_TEST_HOME/.agents/skills')
        with tempfile.TemporaryDirectory(prefix='mwr install symlink ') as tmp:
            destination = Path(tmp) / '.agents/skills/market-war-room'
            destination.parent.mkdir(parents=True)
            destination.symlink_to(Path(tmp) / 'missing-target')
            result = subprocess.run(['sh', '-c', block], cwd=ROOT, env=dict(os.environ, MWR_TEST_HOME=tmp), capture_output=True, text=True)
            self.assertEqual(result.returncode, 0)
            self.assertIn('Destination already exists', result.stdout)
            self.assertTrue(destination.is_symlink())
            self.assertFalse((Path(tmp) / 'missing-target').exists())


if __name__ == '__main__':
    unittest.main()
