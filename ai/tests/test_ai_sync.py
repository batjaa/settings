"""Exercise sync in an isolated repository and temporary provider homes."""
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('validator', ROOT / 'ai/scripts/validate-skills.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class SyncTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'bin').mkdir()
        shutil.copy(ROOT / 'bin/ai-sync', self.root / 'bin/ai-sync')
        shutil.copytree(ROOT / 'ai/scripts', self.root / 'ai/scripts')
        shutil.copy(ROOT / 'ai/SKILL-RUNTIME.md', self.root / 'ai/SKILL-RUNTIME.md')
        self.skill = self.root / 'ai/skills/example'
        self.skill.mkdir(parents=True)
        self.entry = self.skill / 'SKILL.md'
        self.entry.write_text('---\nname: example\ndescription: Exercise sync\nallowed-tools:\n  - Read\n---\n\n'
                              '[Runtime](../../SKILL-RUNTIME.md)\nUse /example.\n[Details](details.md)\n')
        (self.skill / 'details.md').write_text('Portable supporting content.\n')
        (self.root / 'ai/AGENTS.md').write_text('Use /example.\n')
        (self.root / 'ai/rules').mkdir()
        (self.root / 'ai/rules/php.md').write_text('---\npaths: ["*.php"]\n---\nKeep controllers thin.\n')
        self.env = dict(os.environ, CLAUDE_HOME=str(self.root / 'claude'), CODEX_HOME=str(self.root / 'codex'))
        # Do not let the caller's custom target overrides escape this fixture.
        self.env = {k: v for k, v in self.env.items() if not k.startswith('AI_SYNC_')}

    def run_sync(self, *args):
        return subprocess.run(['bash', str(self.root / 'bin/ai-sync'), *args],
                              env=self.env, capture_output=True, text=True)

    def test_install_self_contained_and_idempotent(self):
        unmanaged = self.root / 'codex/skills/unmanaged/SKILL.md'
        unmanaged.parent.mkdir(parents=True)
        unmanaged.write_text('user-owned skill')
        result = self.run_sync('--all')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for provider in ['claude', 'codex', '.claude', '.codex']:
            installed = self.root / provider / 'skills/example'
            body = (installed / 'SKILL.md').read_text()
            self.assertIn('references/skill-runtime.md', body)
            self.assertEqual((installed / 'references/skill-runtime.md').read_bytes(),
                             (self.root / 'ai/SKILL-RUNTIME.md').read_bytes())
            self.assertEqual(validator.validate(installed.parent, 'example'), [])
            self.assertIn('$example' if 'codex' in provider else '/example', body)
            self.assertEqual('allowed-tools:' in body, 'claude' in provider)
        self.assertIn('Keep controllers thin.', (self.root / 'codex/AGENTS.md').read_text())
        self.assertNotIn('Keep controllers thin.', (self.root / 'claude/CLAUDE.md').read_text())
        first = (self.root / 'codex/skills/example/SKILL.md').read_bytes()
        self.assertEqual(self.run_sync('--all').returncode, 0)
        self.assertEqual((self.root / 'codex/skills/example/SKILL.md').read_bytes(), first)
        self.assertEqual(unmanaged.read_text(), 'user-owned skill')
        # The installed bundle remains usable when canonical source is gone.
        shutil.rmtree(self.root / 'ai')
        self.assertEqual(validator.validate(self.root / 'codex/skills', 'example'), [])

    def test_check_rejects_provider_dependency_before_writing(self):
        self.entry.write_text(self.entry.read_text() + 'Call AskUserQuestion per issue.\n')
        result = self.run_sync('--all')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('provider dependency', result.stderr)
        self.assertFalse((self.root / 'codex').exists())

    def test_references_are_checked(self):
        (self.skill / 'details.md').write_text('[Missing](absent.md)\nUse WebSearch.\n')
        result = self.run_sync('--check')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('broken local link', result.stderr)
        self.assertIn('provider dependency', result.stderr)

    def test_dry_run_does_not_write(self):
        self.assertEqual(self.run_sync('--all', '--dry-run').returncode, 0)
        self.assertFalse((self.root / 'codex').exists())
        self.assertFalse((self.root / '.claude').exists())

    def test_version(self):
        self.assertEqual(self.run_sync('version').stdout.strip(), 'dev')
        self.env['AI_SYNC_VERSION'] = '1.2.3'
        self.assertEqual(self.run_sync('version').stdout.strip(), '1.2.3')


if __name__ == '__main__':
    unittest.main()
