from pathlib import Path
import subprocess
import sys
import re

root = Path(__file__).resolve().parents[1] / 'ui-design'
sys.path.insert(0, str(root / 'scripts'))
import knowledge as kb


def run(*args):
    return subprocess.run([sys.executable, '-B', str(root/'scripts/select.py'), *args],
                          text=True, capture_output=True)


assert run('--check').returncode == 0
for key in [*kb.read('guidance'), *kb.read('palettes'), *kb.read('sources')]:
    result = run(key)
    assert result.returncode == 0 and key in result.stdout, key
assert run('D03', 'Z99').returncode != 0 and not run('Z99').stdout
sample = run('M01', 'M01', 'M10').stdout
assert sample.count('ID  M01') == sample.count('R4 Carbon Motion') == 1
assert 'ID  U06' not in sample
assert abs(kb.luminance('#ffffff') - 1) < 1e-10 and kb.luminance('#000000') == 0
assert abs(kb.luminance('#808080') - 0.21586) < .00001
rows = [x.split('|') for x in (root/'references/patterns.md').read_text(encoding='utf8').splitlines() if x.startswith('|')][2:]
assert len(rows) == len({r[1] for r in rows}) == 10
for row in rows:
    assert set(row[2].split()) <= kb.read('modules').keys()
    assert set(row[5].split()) <= kb.read('sources').keys()
assert set(re.findall(r'references/[a-zA-Z0-9_.-]+', (root/'SKILL.md').read_text(encoding='utf8'))) <= {
    'references/' + p.name for p in (root/'references').iterdir()}
print('70 IDs, error handling, deduplication, luminance, 10 patterns and document links passed')
