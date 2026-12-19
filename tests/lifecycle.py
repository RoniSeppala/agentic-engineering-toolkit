"""Run only on synthetic directories. No user installation is targeted."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

base = Path(__file__).resolve().parents[1]
engine = sys.argv[1]
assert engine in ('bash', 'pwsh')
with tempfile.TemporaryDirectory(prefix='aet test ') as folder:
    repo = Path(folder) / 'source tree'
    for name in ['scripts', 'skills']:
        shutil.copytree(base / name, repo / name)
    root = Path(folder) / 'user path' / '.agents'
    dest = root / 'skills'
    cmd = ['bash', 'scripts/manage.sh'] if engine == 'bash' else ['pwsh', '-NoProfile', '-File', 'scripts/manage.ps1']

    def run(*args, fail=False):
        result = subprocess.run(cmd + list(args), cwd=repo, env=dict(os.environ, AET_HOME=str(root)), capture_output=True, text=True, timeout=60)
        assert bool(result.returncode) == fail, (args, result.stdout, result.stderr)
        return result.stdout

    a, b = 'networking-firewalls', 'home-assistant'
    f = dest / a / 'SKILL.md'
    assert run('validate').count('valid ') == 17
    assert run('preview').count('absent ') == 17 and not root.exists()
    run('install', a)
    assert f.exists() and not (dest / b).exists()
    original = f.read_bytes()
    run('update')
    assert not (dest / b).exists()
    unmanaged = dest / 'unrelated'
    unmanaged.mkdir()
    (unmanaged / 'note').write_text('keep')
    (dest / b).mkdir()
    run('install', fail=True)
    assert not (dest / 'ansible').exists()
    (dest / b).rmdir()
    run('install')
    assert run('install').count('current ') == 17
    snapshot = re.search('Backup: ([0-9-]+)', run('backup')).group(1)
    (repo / 'local').mkdir()
    (repo / 'local' / (a + '.md')).write_text('Fixture preference\n')
    assert 'changed ' in run('preview', a)
    run('update', a)
    assert b'Fixture preference' in f.read_bytes()
    run('restore', snapshot, a)
    assert original == f.read_bytes()
    f.write_bytes(b'local edits')
    for op in ('install', 'remove', 'update'):
        run(op, fail=True)
        assert f.read_bytes() == b'local edits' and (dest / b).exists()
    f.write_bytes(original)
    (f.parent / 'extra').touch()
    run('remove', a, fail=True)
    (f.parent / 'extra').unlink()
    run('install', '../escape', fail=True)
    run('install', a, a, fail=True)
    run('restore', '000', fail=True)
    run('remove', a, b)
    assert not f.exists() and not (dest / b).exists()
    run('restore', snapshot)
    assert f.read_bytes() == original
    run('remove')
    assert list(dest.iterdir()) == [unmanaged]
    assert (unmanaged / 'note').read_text() == 'keep'
    bad = repo / 'skills' / a / 'SKILL.md'
    bad.write_text('broken')
    run('install', fail=True)
    bad.unlink()
    run('install', fail=True)
    assert not f.exists()
    print(engine, 'lifecycle PASS')
