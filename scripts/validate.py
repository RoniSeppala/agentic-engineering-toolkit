"""Structural and heuristic privacy checks for the toolkit."""
from pathlib import Path
import csv
import fnmatch
import ipaddress
import re
import subprocess
import sys
import tomllib

BASE = Path(__file__).resolve().parents[1]
WHITESPACE = ' \t\n\v\f\r\u0085\u00a0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000'
METADATA = re.compile(r'---\nname: ([a-z][a-z0-9-]*)\ndescription: "([^"\\\x00-\x1f\x7f-\x9f\u2028\u2029]+)"\n---\n([\s\S]*)')
PRIVATE_NETWORKS = tuple(ipaddress.ip_network(n) for n in ('10' + '.0.0.0/8', '172' + '.16.0.0/12', '192' + '.168.0.0/16', 'fc' + '00::/7'))
ADDRESS = re.compile(r'(?<![\w.])(?:\d{1,3}(?:\.\d{1,3}){3}|[0-9a-fA-F:]*:[0-9a-fA-F:]+)(?!\w|\.\d)')
SECRET = re.compile(
    r'-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----|'
    r'gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{40,}|'
    r'sk-[A-Za-z0-9_-]{30,}|(?:AKIA|ASIA)[A-Z0-9]{16}|'
    r'xox[baprs]-[A-Za-z0-9-]{15,}|AIza[A-Za-z0-9_-]{35}|glpat-[A-Za-z0-9_-]{20,}'
)
HOME_PATH = re.compile(r'(?i)(?:[A-Z]:[\\/]+Users[\\/]+|/(?:home|Users)/)[\w.-]+')
PRIVATE_DIRS = {'.agents', '.aet', '.codex', '.aws', '.ssh', 'local', 'dist', '.venv', 'venv',
                '__pycache__', '.captures', '.diagnostics', 'backups', '.pytest_cache', '.mypy_cache', '.ruff_cache'}
PRIVATE_FILES = ('.env', '.env.*', '*.key', '*.pem', '*.p12', '*.pfx', '*.pcap*', '*.cap', '*.har', '*.dmp',
                 '*.log', '*.bak', '*.backup', '*.pyc', 'secrets.yaml', 'secrets.yml', 'credentials.json')


def parse_skill(raw, name):
    """Parse the same restricted UTF-8 metadata subset as both installers."""
    text = raw.decode('utf-8').replace('\r\n', '\n')
    match = METADATA.fullmatch(text)
    if ('\r' in text or '\0' in text or not match or match[1] != name
            or not match[2].strip(WHITESPACE) or not match[3].strip(WHITESPACE)):
        raise ValueError('Malformed skill')
    return match[2], match[3]


def private_path(relative):
    return (any(part.lower() in PRIVATE_DIRS for part in relative.parts)
            or any(fnmatch.fnmatchcase(relative.name.lower(), pattern) for pattern in PRIVATE_FILES))


def private_text(text):
    if SECRET.search(text) or HOME_PATH.search(text):
        return True
    for candidate in ADDRESS.findall(text):
        try:
            address = ipaddress.ip_address(candidate)
        except ValueError:
            continue
        if any(address in network for network in PRIVATE_NETWORKS):
            return True
    return False


def repository_files(base):
    # Include tracked files even when ignored, plus new non-ignored files.
    # An exported source archive can still be checked without Git.
    if (base / '.git').exists():
        result = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                                cwd=base, capture_output=True, check=True)
        return [base / name for name in set(result.stdout.decode('utf-8').split('\0')) if name]
    return [p for p in base.rglob('*') if p.is_file() or p.is_symlink()]


def main():
    base = BASE
    names = (base / 'scripts/catalog.txt').read_text(encoding='utf-8').splitlines()
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    require(len(set(names)) == len(names) == 17, 'Expected 17 unique names')
    require(sorted(p.name for p in (base / 'skills').iterdir()) == names, 'Catalogue mismatch')
    count = lambda text: (len(text.encode()) + 3) // 4
    unit = 'estimated tokens (UTF-8 bytes / 4)'
    if '--tokens' in sys.argv:
        try:
            import tiktoken
        except ImportError:
            pass
        else:
            encoding = tiktoken.get_encoding('o200k_base')
            count = lambda text: len(encoding.encode(text))
            unit = 'o200k_base tokens'

    rows = list(csv.DictReader((base / 'tests/scenarios.tsv').read_text(encoding='utf-8').splitlines(), delimiter='\t'))
    require(all(r['skill'] in names and r['criterion'] and r['prompt'] for r in rows), 'Invalid scenarios')
    seen = set()
    total = 0
    for n in names:
        d = base / 'skills' / n
        require(bool(re.fullmatch('[a-z][a-z0-9-]+', n)), n)
        if not d.is_dir() or d.is_symlink() or [p.name for p in d.iterdir()] != ['SKILL.md'] or (d / 'SKILL.md').is_symlink():
            errors.append('Unsupported contents in ' + n)
            continue
        try:
            description, body = parse_skill((d / 'SKILL.md').read_bytes(), n)
        except (OSError, ValueError):
            errors.append('Frontmatter: ' + n)
            continue
        require(30 <= len(description) <= 320 and description not in seen, 'Invalid metadata: ' + n)
        seen.add(description)
        require('shell-disabled' in body and 'Never contact live infrastructure' in body, 'Missing scope: ' + n)
        require('allow_implicit_invocation: false' not in body, 'Explicit only: ' + n)
        require({'activate', 'skip', 'correctness', 'boundary'} <= {r['kind'] for r in rows if r['skill'] == n}, 'Coverage: ' + n)
        require(count(body) <= 1200, 'Body exceeds 1200: ' + n)
        total += count(n + ' ' + description)
        print(n, count(body), count(n + ' ' + description))

    for p in sorted(repository_files(base)):
        rel = p.relative_to(base)
        if p.is_symlink():
            errors.append('Unexpected link ' + str(rel))
            continue
        if not p.is_file():
            continue
        if private_path(rel):
            errors.append('Review private file: ' + str(rel))
            continue
        try:
            text = p.read_text(encoding='utf-8')
        except UnicodeError:
            errors.append('Review non-UTF-8 file: ' + str(rel))
            continue
        if p.suffix == '.toml':
            tomllib.loads(text)
        for target in re.findall(r'\[[^\]\n]+\]\(([^)\n]+)\)', text) if p.suffix == '.md' else []:
            if not target.startswith(('https://', '#')):
                require((p.parent / target.split('#')[0]).exists(), 'Missing reference ' + target)
        require(not private_text(text), 'Review private data: ' + str(rel))
    print('Body and name/description columns in', unit, '• catalogue text', total)
    print(len(rows), 'scenario definitions checked. Model responses not tested.')
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Structural validation PASS')


if __name__ == '__main__':
    main()
