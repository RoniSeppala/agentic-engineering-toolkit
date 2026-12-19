"""Structural checks for the toolkit's deliberately restricted YAML subset."""
from pathlib import Path
import csv
import json
import re
import sys
import tomllib

base = Path(__file__).resolve().parents[1]
names = (base / 'scripts/catalog.txt').read_text().splitlines()
errors = []

def require(condition, message):
    if not condition:
        errors.append(message)

def read(path):
    return path.read_text(encoding='utf-8')

require(len(set(names)) == len(names) == 17, 'Expected 17 unique names')
require(sorted(p.name for p in (base / 'skills').iterdir()) == names, 'Catalogue mismatch')
try:
    if '--tokens' not in sys.argv:
        raise ImportError
    import tiktoken
    count = lambda text: len(tiktoken.get_encoding('o200k_base').encode(text))
    unit = 'o200k_base tokens'
except ImportError:
    count = lambda text: (len(text.encode()) + 3) // 4
    unit = 'estimated tokens (UTF-8 bytes / 4)'

rows = list(csv.DictReader(read(base / 'tests/scenarios.tsv').splitlines(), delimiter='\t'))
require(all(r['skill'] in names and r['criterion'] and r['prompt'] for r in rows), 'Invalid scenarios')
seen = set()
total = 0
for n in names:
    d = base / 'skills' / n
    require(bool(re.fullmatch('[a-z][a-z0-9-]+', n)), n)
    require([p.name for p in d.iterdir()] == ['SKILL.md'], 'Unsupported contents in ' + n)
    raw = read(d / 'SKILL.md')
    match = re.fullmatch(r'---\nname: ([a-z0-9-]+)\ndescription: (".*")\n---\n([\s\S]+)', raw)
    if not match:
        errors.append('Frontmatter: ' + n)
        continue
    actual, desc, body = match.groups()
    description = json.loads(desc)
    require(n == actual and 30 <= len(description) <= 320 and description not in seen, 'Invalid metadata: ' + n)
    seen.add(description)
    require('shell-disabled' in body and 'Never contact live infrastructure' in body, 'Missing scope: ' + n)
    require('allow_implicit_invocation: false' not in raw, 'Explicit only: ' + n)
    require({'activate','skip','correctness','boundary'} <= {r['kind'] for r in rows if r['skill'] == n}, 'Coverage: ' + n)
    require(count(body) <= 1200, 'Body exceeds 1200: ' + n)
    total += count(n + ' ' + description)
    print(n, count(body), count(n + ' ' + description))

for p in base.rglob('*'):
    rel = p.relative_to(base)
    if rel.parts[0] in {'.git','local','dist','.venv'} or '__pycache__' in rel.parts:
        continue
    if p.is_symlink():
        errors.append('Unexpected link ' + str(rel))
        continue
    if not p.is_file():
        continue
    text = read(p)
    if p.suffix == '.toml':
        tomllib.loads(text)
    for target in re.findall(r'\[[^\]\n]+\]\(([^)\n]+)\)',text) if p.suffix == '.md' else []:
        if not target.startswith(('https://','#')):
            require((p.parent / target.split('#')[0]).exists(), 'Missing reference ' + target)
    require(not re.search(r'(?i)(?:[A-Z]:[\\/]Users[\\/]|/home/[a-z0-9_-]+/|-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{25,}|sk-[A-Za-z0-9_-]{30,}|(?:192\.168|10\.\d+)\.\d+\.\d+)',text), 'Review private data: ' + str(rel))
print('Body and name/description columns in', unit, '• catalogue text', total)
print(len(rows), 'scenario definitions checked. Model responses not tested.')
if errors:
    raise SystemExit('\n'.join(errors))
print('Structural validation PASS')
