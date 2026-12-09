"""Regression tests for observable package failures; no network or installation."""

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('package_validator', ROOT / 'scripts/validate.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class PackageValidation(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='mwr validation ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'market-war-room'
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns('.git', '.local', 'dist', '__pycache__', '.DS_Store'))

    def edit(self, name, old, new):
        path = self.root / name
        text = path.read_text()
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1))

    def rejected(self, expected):
        errors = validator.validate(self.root)
        self.assertTrue(any(expected in error for error in errors), errors)

    def test_current_package(self):
        self.assertEqual(validator.validate(self.root), [])

    def test_blank_metadata_reports_error_without_crashing(self):
        self.edit('SKILL.md', 'license: MIT', 'license:  ')
        self.rejected('empty scalar')

    def test_missing_metadata(self):
        self.edit('SKILL.md', 'license: MIT\n', '')
        self.rejected('license must match')

    def test_duplicate_metadata(self):
        self.edit('SKILL.md', 'license: MIT', 'license: MIT\nlicense: MIT')
        self.rejected('duplicate field')

    def test_license_mismatch(self):
        self.edit('SKILL.md', 'license: MIT', 'license: Apache-2.0')
        self.rejected('license must match')

    def test_wrong_license_file(self):
        (self.root / 'LICENSE').write_text('Apache License\n')
        self.rejected('MIT notice')

    def test_empty_license_file(self):
        (self.root / 'LICENSE').write_text('')
        self.rejected('MIT notice')

    def test_missing_required_file(self):
        (self.root / 'references/scope.md').unlink()
        self.rejected('Missing required file')

    def test_missing_managed_worker_is_rejected(self):
        (self.root / 'scripts/reach_worker.py').unlink()
        self.rejected('Missing required file: scripts/reach_worker.py')

    def test_changed_lock_is_rejected(self):
        with (self.root / 'runtime/dependencies.lock.txt').open('a') as file:
            file.write('\n# unexpected change\n')
        self.rejected('Runtime integrity mismatch')

    def test_unreviewed_upstream_is_rejected(self):
        self.edit('runtime/upstream.json', 'Panniantong/Agent-Reach', 'other/Agent-Reach')
        self.rejected('Invalid managed runtime manifest')

    def test_translated_entry_links_are_checked(self):
        with (self.root / 'SKILL.zh-TW.md').open('a') as file:
            file.write('\n[missing](absent.md)\n')
        self.rejected('Broken local link')

    def test_nested_document_links_are_checked(self):
        path = self.root / 'docs/nested/guide.md'
        path.parent.mkdir(parents=True)
        path.write_text('[missing](absent.md)\n')
        self.rejected('Broken local link')

    def test_nonexistent_anchor(self):
        with (self.root / 'README.md').open('a') as file:
            file.write('\n[missing](references/scope.md#absent-heading)\n')
        self.rejected('Missing heading anchor')

    def test_duplicate_heading_suffix(self):
        path = self.root / 'docs/anchors.md'
        path.parent.mkdir(exist_ok=True)
        path.write_text('# Same\n\n# Same\n\n[second](#same-1)\n')
        self.assertEqual(validator.validate(self.root), [])

    def test_links_in_fenced_examples_are_not_real_dependencies(self):
        with (self.root / 'README.md').open('a') as file:
            file.write('\n```md\n[example](nonexistent.md)\n```\n')
        self.assertEqual(validator.validate(self.root), [])

    def test_encoded_path_escape(self):
        with (self.root / 'README.md').open('a') as file:
            file.write('\n[escape](%2e%2e/outside.md)\n')
        self.rejected('Link escapes package')

    def test_external_file_symlink_is_not_read(self):
        path = self.root / 'docs/linked.md'
        path.parent.mkdir(exist_ok=True)
        outside = Path(self.temp.name) / 'outside.md'
        outside.write_text('Not package content')
        try:
            path.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest('File symlinks unavailable on this host')
        self.rejected('File escapes package')

    def test_personal_path(self):
        with (self.root / 'README.md').open('a') as file:
            file.write('\nLocal path: /' + 'Users/example/private/config\n')
        self.rejected('Personal absolute path')

    def test_invalid_agent_yaml(self):
        (self.root / 'agents/openai.yaml').write_text('interface: [\n')
        self.rejected('Invalid agent YAML')

    def test_missing_agent_field(self):
        text = (self.root / 'agents/openai.yaml').read_text()
        (self.root / 'agents/openai.yaml').write_text('\n'.join(line for line in text.splitlines() if 'default_prompt:' not in line)+'\n')
        self.rejected('default_prompt')

    def test_invalid_agent_quoting(self):
        self.edit('agents/openai.yaml', '"Market War Room"', '"Market War Room')
        self.rejected('Invalid agent YAML')

    def test_invalid_agent_indentation(self):
        self.edit('agents/openai.yaml', '  display_name:', '    display_name:')
        self.rejected('exactly two spaces')

    def test_duplicate_agent_field(self):
        with (self.root / 'agents/openai.yaml').open('a') as file:
            file.write('  display_name: "Duplicate"\n')
        self.rejected('duplicate field')

    def test_agent_prompt_names_skill(self):
        self.edit('agents/openai.yaml', '$market-war-room', '$other-skill')
        self.rejected('must mention')

    def test_non_string_metadata(self):
        self.edit('SKILL.md', 'license: MIT', 'license: null')
        self.rejected('expected a string')

    def test_malformed_external_url_is_reported(self):
        with (self.root / 'README.md').open('a') as file:
            file.write('\n[bad](https://[invalid)\n')
        self.rejected('Malformed link')

    def test_executable_markdown_url_rejected(self):
        with (self.root / 'README.md').open('a') as file:
            file.write('\n[bad](javascript:alert%281%29)\n')
        self.rejected('Unsafe link')

    def test_credentials_in_url_rejected(self):
        with (self.root / 'README.md').open('a') as file:
            file.write('\n[bad](https://user:password@example.invalid/)\n')
        self.rejected('Unsafe link')

    def test_undecodable_text_reported(self):
        (self.root / 'references/scope.md').write_bytes(b'\xff')
        self.rejected('Cannot read')

    def test_private_records_are_excluded(self):
        path = self.root / '.local/private.md'
        path.parent.mkdir(exist_ok=True)
        path.write_text('[private](absent.md)\n')
        self.assertEqual(validator.validate(self.root), [])

    def test_cli_returns_nonzero_and_no_traceback_for_blank_value(self):
        self.edit('SKILL.md', 'license: MIT', 'license:  ')
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'scripts/validate.py'), str(self.root)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn('empty scalar', result.stderr)
        self.assertNotIn('Traceback', result.stderr)


if __name__ == '__main__':
    unittest.main()
