"""Read local UI guidance and check opaque sRGB color pairs."""
import csv
import re
from pathlib import Path

base = Path(__file__).resolve().parents[1] / "references"


def read(name):
    with (base / (name + ".tsv")).open(encoding="utf8", newline="") as stream:
        data = {}
        for row in csv.DictReader(stream, delimiter="\t"):
            key = row["ID"]
            if key in data or None in row or not all(row.values()):
                raise ValueError((name, key))
            data[key] = row
        return data


def luminance(color):
    if not re.fullmatch("#[0-9a-fA-F]{6}", color):
        raise ValueError(color)
    rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in rgb]
    return sum(x*y for x, y in zip(linear, (.2126, .7152, .0722)))


def ratios(row):
    for a, b in [('본문','배경'), ('본문','표면'), ('버튼글자','강조'),
                 ('강조','배경'), ('강조','표면')]:
        x, y = sorted([luminance(row[a]), luminance(row[b])])
        yield a + '/' + b, (y+.05)/(x+.05)


def check(index):
    rules, colors, sources = map(read, ['guidance','palettes','sources'])
    if rules.keys() != index.keys() or len(sources) != 12 or len(colors) != 30:
        raise ValueError('coverage')
    if len({r['URL'] for r in sources.values()}) != len(sources):
        raise ValueError('duplicate source')
    if len({tuple(r[k] for k in ('배경','표면','본문','강조','버튼글자')) for r in colors.values()}) != 30:
        raise ValueError('duplicate palette')
    names = {r['이름'] for r in colors.values()}
    if len(names) != 15 or any({r['모드'] for r in colors.values() if r['이름']==n} != {'light','dark'} for n in names):
        raise ValueError('theme pair')
    for row in [*rules.values(), *colors.values()]:
        if set(row['근거'].split(',')) - sources.keys():
            raise ValueError(row['ID'])
    values = [v for r in colors.values() for _, v in ratios(r)]
    if min(values) < 4.5:
        raise ValueError(min(values))
    print(f'28 guides, 12 sources, 30 palettes, {len(values)} pairs, minimum {min(values):.3f}:1')
