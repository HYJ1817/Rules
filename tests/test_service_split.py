"""Offline split/compatibility contract, including generator failure paths."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
LEGACY_SHA256 = '997b46807819c68dc06e24b6162b2d59b9b36b8705f595b4b941756f8b5785a3'


def active_text(path):
    return '\n'.join(line.strip() for line in path.read_text().splitlines()
                     if line.strip() and not line.lstrip().startswith(('#', ';', '//'))) + '\n'


class ServiceSplitChecks(unittest.TestCase):
    def setUp(self):
        self.meta = json.loads((ROOT / 'metadata/service-snapshots.json').read_text())

    def test_split_and_compatibility_preserve_legacy_ordered_rules(self):
        self.assertEqual(len(self.meta['compatibility_groups']), 1)
        compat = self.meta['compatibility_groups'][0]
        self.assertEqual(compat['path'], 'rules/services-apps.list')
        self.assertNotIn(compat['path'], [g['path'] for g in self.meta['groups']])
        self.assertEqual(compat['includes'], ['rules/services-tiktok.list', 'rules/services-github.list'])
        self.assertNotIn('sources', compat)  # No second maintained mapping.
        combined = ''.join(active_text(ROOT / path) for path in compat['includes'])
        self.assertEqual(combined, active_text(ROOT / compat['path']))
        self.assertEqual(len(combined.splitlines()), 66)
        self.assertEqual(compat['rule_count'], 66)
        self.assertEqual(hashlib.sha256(combined.encode()).hexdigest(), LEGACY_SHA256)
        self.assertEqual(compat['legacy_active_rules_sha256'], LEGACY_SHA256)
        for path, count, policy in zip(compat['includes'], (35, 31), ('TikTok', 'GitHub')):
            rows = active_text(ROOT / path).splitlines()
            self.assertEqual(len(rows), count)
            self.assertEqual({row.split(',')[-1].strip() for row in rows}, {policy})

    def test_every_service_file_has_one_generated_owner(self):
        paths = [g['path'] for g in self.meta['groups'] + self.meta['compatibility_groups']]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertEqual(set(paths), {'rules/' + p.name for p in (ROOT / 'rules').glob('services-*.list')})
        for path in paths:
            self.assertIn('自动生成', (ROOT / path).read_text())

    def copy_build_inputs(self, root):
        paths = ['tools/build_services.py', 'metadata/service-snapshots.json']
        paths += [s['snapshot_path'] for s in self.meta['sources']]
        for relative in paths:
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, target)

    def build(self, root, *args):
        return subprocess.run([sys.executable, str(root / 'tools/build_services.py'), *args],
                              cwd=root, capture_output=True, text=True, timeout=20)

    def test_write_is_deterministic_and_compatibility_drift_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.copy_build_inputs(root)
            run = self.build(root, '--write')
            self.assertEqual(run.returncode, 0, run.stderr)
            paths = [g['path'] for g in self.meta['groups'] + self.meta['compatibility_groups']]
            first = {path: (root / path).read_bytes() for path in paths}
            self.assertEqual(first, {path: (ROOT / path).read_bytes() for path in paths})
            self.assertEqual(self.build(root, '--write').returncode, 0)
            self.assertEqual(first, {path: (root / path).read_bytes() for path in paths})
            legacy = root / 'rules/services-apps.list'
            legacy.write_text(legacy.read_text() + 'host, drift.example, direct\n')
            run = self.build(root)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn('Out of date: rules/services-apps.list', run.stderr)
            self.assertEqual(self.build(root, '--write').returncode, 0)
            self.assertEqual(first['rules/services-apps.list'], legacy.read_bytes())
            self.assertEqual(self.build(root).returncode, 0)

    def test_altered_upstream_bytes_are_rejected_offline(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.copy_build_inputs(root)
            source = root / 'sources/blackmatrix7/TikTok.list'
            source.write_bytes(source.read_bytes() + b'\n')
            run = self.build(root, '--write')
            self.assertNotEqual(run.returncode, 0)
            self.assertIn('Source hash differs: TikTok', run.stderr)
            self.assertFalse((root / 'rules/services-tiktok.list').exists())


if __name__ == '__main__':
    unittest.main()
