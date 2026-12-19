"""Verify the structural metadata grammar and privacy rules with synthetic inputs."""
import sys
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from fixtures import malformed_skills, valid_utf8_skill

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.validate import parse_skill, private_path, private_text, repository_files


class Validation(unittest.TestCase):
    def test_metadata(self):
        for label, raw in malformed_skills().items():
            with self.subTest(label=label), self.assertRaises(ValueError):
                parse_skill(raw, 'ansible')
        for newline in (b'\n', b'\r\n'):
            description, body = parse_skill(valid_utf8_skill(newline=newline), 'ansible')
            self.assertIn('café', description)
            self.assertIn('Instructions', body)
            self.assertTrue(body.endswith('\U00010000\U0010ffff'))

    def test_sensitive_text(self):
        examples = (
            '10' + '.1.2.3', '172' + '.16.0.1', '172' + '.31.255.255', '192' + '.168.0.1',
            'fc' + '00::1', 'FD' + 'ab:1234::2', 'Address: 10' + '.1.2.3.', 'Address: [fd' + '00::1].',
            '-----BEGIN ' + 'OPENSSH PRIVATE KEY-----',
            '-----BEGIN ' + 'RSA PRIVATE KEY-----',
            'ghp_' + 'a' * 36, 'github_pat_' + 'b' * 60, 'sk-' + 'c' * 40,
            'AKIA' + 'D' * 16, 'xoxb-' + 'e' * 25, 'AIza' + 'F' * 35, 'glpat-' + 'g' * 20,
            'C:' + r'\Users\fixture\file', '/home' + '/fixture/file', '/Users' + '/fixture/file',
        )
        for index, value in enumerate(examples):
            with self.subTest(index=index):
                self.assertTrue(private_text(value))
        for value in ('192.0.2.1', '198.51.100.1', '203.0.113.1', '2001:db8::1',
                      '172.15.0.1', '172.32.0.1', '10.999.0.1', 'version 1.2.3',
                      '~/file', 'https://example.org/home', 'sk-short'):
            with self.subTest(value=value):
                self.assertFalse(private_text(value))

    def test_sensitive_paths(self):
        for value in ('.env', 'nested/.env.dev', 'example.pcapng', 'private.key', 'private.pfx',
                      'local/ansible.md', '.aet/current/ansible.md', '.codex/config.toml',
                      'backups/data', 'secrets.yaml', 'test.log', 'data.backup'):
            with self.subTest(value=value):
                self.assertTrue(private_path(Path(value)))
        for value in ('templates/ansible.md', 'skills/ansible/SKILL.md', 'profiles/infrastructure.config.toml'):
            self.assertFalse(private_path(Path(value)))

    @unittest.skipUnless(shutil.which('git'), 'Git not available')
    def test_tracked_ignored_file_is_scanned(self):
        with tempfile.TemporaryDirectory(prefix='aet privacy ') as folder:
            root = Path(folder)
            (root / '.gitignore').write_text('.env\n*.log\n', encoding='utf-8')
            (root / '.env').write_text('Synthetic placeholder\n', encoding='utf-8')
            (root / 'ignored.log').write_text('Synthetic log\n', encoding='utf-8')
            (root / 'new.md').write_text('Synthetic document\n', encoding='utf-8')
            subprocess.run(['git', 'init', '-q'], cwd=root, check=True, capture_output=True)
            subprocess.run(['git', 'add', '-f', '.env'], cwd=root, check=True, capture_output=True)
            candidates = {p.name for p in repository_files(root)}
            self.assertIn('.env', candidates)
            self.assertTrue(private_path(Path('.env')))
            self.assertIn('new.md', candidates)
            self.assertNotIn('ignored.log', candidates)


if __name__ == '__main__':
    unittest.main(verbosity=2)
