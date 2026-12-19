"""Exercise either native installer exclusively in disposable directories."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from fixtures import malformed_skills, malformed_utf8_sequences, valid_skill, valid_utf8_skill

BASE = Path(__file__).resolve().parents[1]
ENGINE = None


class Lifecycle(unittest.TestCase):
    a, b = 'ansible', 'home-assistant'

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='aet test ')
        self.addCleanup(temporary.cleanup)
        self.repo = Path(temporary.name) / 'source tree'
        for name in ('scripts', 'skills'):
            shutil.copytree(BASE / name, self.repo / name)
        self.root = Path(temporary.name) / 'user path' / '.agents'
        self.dest = self.root / 'skills'
        self.state = self.root / '.aet'
        self.live = self.dest / self.a / 'SKILL.md'
        self.current = self.state / 'current' / (self.a + '.md')
        self.source = self.repo / 'skills' / self.a / 'SKILL.md'
        self.env = dict(os.environ, AET_HOME=str(self.root))
        if ENGINE == 'bash':
            executable = shutil.which('bash')
            self.assertIsNotNone(executable, 'Bash not found')
            if os.name == 'nt':
                self.env['AET_HOME'] = '/' + self.root.drive[0].lower() + self.root.as_posix()[2:]
            # A shell wrapper (notably WSL) may discard environment variables.
            # Refuse to invoke the installer unless the exact test root arrived.
            self.cmd = [executable, '-c', '[[ "${AET_HOME:-}" == "$1" && -n "$1" ]] || exit 99; '
                        'shift; exec bash scripts/manage.sh "$@"', '--', self.env['AET_HOME']]
        else:
            executable = shutil.which('pwsh')
            self.assertIsNotNone(executable, 'PowerShell not found')
            wrapper = self.repo / 'test-entry.ps1'
            wrapper.write_text(
                'param([string]$ExpectedRoot, [Parameter(ValueFromRemainingArguments)][string[]]$InstallerArgs)\n'
                'if (!$ExpectedRoot -or $env:AET_HOME -cne $ExpectedRoot) { exit 99 }\n'
                '$ErrorActionPreference = "Stop"\n'
                '& "$PSScriptRoot/scripts/manage.ps1" @InstallerArgs\n',
                encoding='utf-8')
            self.cmd = [executable, '-NoProfile', '-File', str(wrapper), self.env['AET_HOME']]

    def invoke(self, *args, fail=False):
        result = subprocess.run(self.cmd + list(args), cwd=self.repo, env=self.env,
                                capture_output=True, encoding='utf-8', timeout=60)
        self.assertNotEqual(result.returncode, 99, 'Disposable root was not passed to the installer')
        self.assertEqual(bool(result.returncode), fail, (args, result.stdout, result.stderr))
        return result.stdout

    def backup(self, *names):
        match = re.search(r'Backup: ([0-9-]+)', self.invoke('backup', *names))
        self.assertIsNotNone(match)
        return match.group(1)

    def test_disposable_root_guard(self):
        environment = dict(self.env)
        environment['AET_HOME'] += '-wrong'
        result = subprocess.run(self.cmd + ['preview'], cwd=self.repo, env=environment,
                                capture_output=True, timeout=60)
        self.assertEqual(result.returncode, 99)
        self.assertFalse(self.root.exists())

    def test_lifecycle_and_preferences(self):
        self.assertEqual(self.invoke('validate').count('valid '), 17)
        self.assertEqual(self.invoke('preview').count('absent '), 17)
        self.assertFalse(self.root.exists())
        self.invoke('install', self.a)
        original = self.live.read_bytes()
        self.invoke('update')
        self.assertFalse((self.dest / self.b).exists())
        unmanaged = self.dest / 'unrelated'
        unmanaged.mkdir()
        (unmanaged / 'note').write_text('keep')
        (self.dest / self.b).mkdir()
        self.invoke('install', fail=True)
        self.assertFalse((self.dest / 'proxmox').exists())
        (self.dest / self.b).rmdir()
        self.invoke('install')
        self.assertEqual(self.invoke('install').count('current '), 17)
        snapshot = self.backup()
        (self.repo / 'local').mkdir()
        extra = self.repo / 'local' / (self.a + '.md')
        extra.write_bytes('Fixture preference café\r\n'.encode())
        self.assertIn('changed ', self.invoke('preview', self.a))
        self.invoke('update', self.a)
        self.assertIn(extra.read_bytes(), self.live.read_bytes())
        personalised = self.live.read_bytes()
        personalised_backup = self.backup(self.a)
        self.current.unlink()
        self.invoke('recover', personalised_backup, self.a)
        self.assertEqual(self.current.read_bytes(), personalised)
        self.invoke('restore', snapshot, self.a)
        self.assertEqual(self.live.read_bytes(), original)
        self.live.write_bytes(b'local edits')
        for operation in ('install', 'remove', 'update'):
            with self.subTest(operation=operation):
                self.invoke(operation, fail=True)
                self.assertEqual(self.live.read_bytes(), b'local edits')
                self.assertTrue((self.dest / self.b).exists())
        self.live.write_bytes(original)
        (self.live.parent / 'extra').touch()
        self.invoke('remove', self.a, fail=True)
        (self.live.parent / 'extra').unlink()
        self.invoke('remove', self.a, self.b)
        self.assertFalse(self.live.exists())
        self.assertFalse((self.dest / self.b).exists())
        self.invoke('restore', snapshot)
        self.assertEqual(self.live.read_bytes(), original)
        self.invoke('remove')
        self.assertEqual(list(self.dest.iterdir()), [unmanaged])
        self.assertEqual((unmanaged / 'note').read_text(), 'keep')

    def test_metadata_and_failed_batch(self):
        self.invoke('install', self.a, self.b)
        installed = self.live.read_bytes()
        other = self.dest / self.b / 'SKILL.md'
        before = other.read_bytes()
        other_source = self.repo / 'skills' / self.b / 'SKILL.md'
        other_source.write_bytes(before + b'\nUpdated\n')

        def snapshot_state():
            return {p.relative_to(self.state): p.read_bytes() if p.is_file() else None
                    for p in self.state.rglob('*')}

        state_before = snapshot_state()
        for label, raw in malformed_skills().items():
            with self.subTest(label=label):
                self.source.write_bytes(raw)
                self.invoke('install', self.b, self.a, fail=True)
                self.assertEqual(self.live.read_bytes(), installed)
                self.assertEqual(self.current.read_bytes(), installed)
                self.assertEqual(other.read_bytes(), before)
                self.assertEqual(snapshot_state(), state_before)
        self.source.unlink()
        self.invoke('install', self.b, self.a, fail=True)
        self.assertEqual(other.read_bytes(), before)
        self.assertEqual(snapshot_state(), state_before)
        self.source.write_bytes(valid_skill())
        (self.repo / 'local').mkdir()
        for label, raw in malformed_utf8_sequences().items():
            with self.subTest(preference=label):
                (self.repo / 'local' / 'ansible.md').write_bytes(raw)
                self.invoke('update', self.a, fail=True)
                self.assertEqual(self.live.read_bytes(), installed)
                self.assertEqual(snapshot_state(), state_before)

    def test_encoding(self):
        for label, raw in malformed_utf8_sequences().items():
            with self.subTest(validation=label):
                self.source.write_bytes(valid_skill() + raw)
                self.invoke('validate', self.a, fail=True)
                self.assertFalse(self.root.exists())
        for newline in (b'\n', b'\r\n'):
            with self.subTest(newline=newline):
                raw = valid_utf8_skill(newline=newline)
                self.source.write_bytes(raw)
                self.invoke('validate', self.a)
                self.invoke('install', self.a)
                self.assertEqual(self.live.read_bytes(), raw)
                self.assertEqual(self.current.read_bytes(), raw)
                backup = self.backup(self.a)
                self.current.unlink()
                self.invoke('recover', backup, self.a)
                self.assertEqual(self.current.read_bytes(), raw)
                self.assertIn('current ', self.invoke('install', self.a))

    def test_recovery(self):
        self.invoke('install', self.a, self.b)
        snapshot = self.backup(self.a, self.b)
        original = self.live.read_bytes()
        other_state = self.state / 'current' / (self.b + '.md')
        self.current.unlink()
        other_state.unlink()
        for operation in ('install', 'update', 'remove', 'backup'):
            self.invoke(operation, self.a, fail=True)
        self.invoke('restore', snapshot, self.a, fail=True)
        other_live = self.dest / self.b / 'SKILL.md'
        other_original = other_live.read_bytes()
        other_live.write_bytes(other_original + b'local edit')
        self.invoke('recover', snapshot, self.a, self.b, fail=True)
        self.assertFalse(self.current.exists())
        self.assertFalse(other_state.exists())
        self.assertTrue(other_live.read_bytes().endswith(b'local edit'))
        other_live.write_bytes(other_original)
        self.invoke('recover', snapshot, self.a)
        self.assertEqual(self.current.read_bytes(), original)
        self.assertFalse(other_state.exists())
        # Simulate interruption after one state file and a stale operation lock.
        lock = self.state / 'lock'
        lock.mkdir()
        self.invoke('recover', snapshot, self.a, self.b, fail=True)
        lock.rmdir()
        self.assertIn('current ' + self.a, self.invoke('recover', snapshot, self.a, self.b))
        self.assertEqual(other_state.read_bytes(), other_original)
        self.assertEqual(self.invoke('recover', snapshot, self.a, self.b).count('current '), 2)
        self.assertEqual(self.live.read_bytes(), original)
        self.current.write_bytes(b'conflicting state')
        self.invoke('recover', snapshot, self.a, fail=True)
        self.assertEqual(self.current.read_bytes(), b'conflicting state')
        self.current.unlink()
        self.current.mkdir()
        self.invoke('recover', snapshot, self.a, fail=True)
        self.current.rmdir()
        (self.live.parent / '.extra').touch()
        self.invoke('recover', snapshot, self.a, fail=True)
        (self.live.parent / '.extra').unlink()
        self.live.unlink()
        self.invoke('recover', snapshot, self.a, fail=True)
        self.assertFalse(self.live.exists())
        self.assertFalse(self.current.exists())

    def test_bad_backups_and_selections(self):
        self.invoke('install', self.a)
        snapshot = self.backup(self.a)
        backup_dir = self.state / 'backups' / snapshot
        backup_file = backup_dir / (self.a + '.md')
        original = backup_file.read_bytes()
        self.current.unlink()
        for args in (('recover', snapshot), ('recover', snapshot, self.a, self.a),
                     ('recover', snapshot, self.b), ('recover', snapshot, '../escape'),
                     ('recover', snapshot, ''), ('restore', snapshot, ''),
                     ('install', '../escape'), ('install', self.a, self.a), ('install', ''),
                     ('install', 'Ansible'), ('recover', '1--2', self.a),
                     ('recover', '../escape', self.a), ('recover', '000-0', self.a),
                     ('restore', '000', self.a)):
            with self.subTest(args=args):
                self.invoke(*args, fail=True)
                self.assertFalse(self.current.exists())
        for modified in (b'bad', original + b'changed', original.replace(b'name: ansible', b'name: proxmox')):
            backup_file.write_bytes(modified)
            self.invoke('recover', snapshot, self.a, fail=True)
            self.assertFalse(self.current.exists())
        backup_file.unlink()
        self.invoke('recover', snapshot, self.a, fail=True)
        backup_file.write_bytes(original)
        (backup_dir / 'unexpected').mkdir()
        self.invoke('recover', snapshot, self.a, fail=True)
        (backup_dir / 'unexpected').rmdir()
        (backup_dir / (self.b + '.md')).write_bytes(b'bad')
        self.invoke('recover', snapshot, self.a, fail=True)
        self.assertFalse(self.current.exists())
        self.assertEqual(self.live.read_bytes(), original)

    def link_directory(self, link, actual):
        if os.name == 'nt' and ENGINE == 'pwsh':
            result = subprocess.run(['pwsh', '-NoProfile', '-Command',
                                     'New-Item -ItemType Junction -Path $env:AET_LINK -Target $env:AET_TARGET'],
                                    env=dict(self.env, AET_LINK=str(link), AET_TARGET=str(actual)),
                                    capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
        else:
            try:
                link.symlink_to(actual, target_is_directory=True)
            except OSError as error:
                self.skipTest(f'Symbolic links unavailable: {error}')

    def test_linked_skill_directory(self):
        self.invoke('install', self.a)
        snapshot = self.backup(self.a)
        actual = self.root / 'actual'
        self.live.parent.rename(actual)
        self.link_directory(self.live.parent, actual)
        self.current.unlink()
        self.invoke('recover', snapshot, self.a, fail=True)
        self.invoke('install', self.a, fail=True)
        self.assertFalse(self.current.exists())
        self.assertTrue((actual / 'SKILL.md').exists())

    def test_linked_backup_directory(self):
        self.invoke('install', self.a)
        snapshot = self.backup(self.a)
        backup_dir = self.state / 'backups' / snapshot
        actual = self.root / 'actual backup'
        backup_dir.rename(actual)
        self.link_directory(backup_dir, actual)
        self.current.unlink()
        self.invoke('recover', snapshot, self.a, fail=True)
        self.invoke('restore', snapshot, self.a, fail=True)
        self.assertFalse(self.current.exists())

    def test_malformed_restore_preserves_batch(self):
        self.invoke('install', self.a, self.b)
        snapshot = self.backup(self.a, self.b)
        backup_dir = self.state / 'backups' / snapshot
        self.invoke('remove', self.a, self.b)
        for label, raw in (
            ('metadata', b'broken'),
            ('UTF-8', valid_skill(self.b) + malformed_utf8_sequences()['above Unicode maximum']),
        ):
            with self.subTest(backup=label):
                (backup_dir / (self.b + '.md')).write_bytes(raw)
                self.invoke('restore', snapshot, self.a, self.b, fail=True)
                self.assertFalse(self.live.exists())
                self.assertFalse(self.current.exists())

    def test_invalid_utf8_recovery(self):
        self.invoke('install', self.a)
        snapshot = self.backup(self.a)
        backup_file = self.state / 'backups' / snapshot / (self.a + '.md')
        # Simulate the invalid content a previous Bash installer could deploy.
        raw = self.live.read_bytes() + malformed_utf8_sequences()['above Unicode maximum']
        self.live.write_bytes(raw)
        backup_file.write_bytes(raw)
        self.current.unlink()
        self.invoke('recover', snapshot, self.a, fail=True)
        self.assertFalse(self.current.exists())
        self.assertEqual(self.live.read_bytes(), raw)
        self.assertEqual(backup_file.read_bytes(), raw)


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('bash', 'pwsh'):
        raise SystemExit('Usage: python tests/lifecycle.py bash|pwsh')
    ENGINE = sys.argv.pop()
    unittest.main(verbosity=2)
