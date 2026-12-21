"""Select module contracts without expanding optional dependencies."""
import argparse
import knowledge
import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1]
refs = root / "references"
with (refs / "modules.tsv").open(encoding="utf8", newline="") as source:
    rows = list(csv.DictReader(source, delimiter="\t"))
index = {r["ID"]: r for r in rows}
parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
parser.add_argument("ids", nargs="*")
args = parser.parse_args()
if args.check:
    expected = {f"{k}{i:02}" for k,n in [("U",8),("D",10),("M",10)] for i in range(1,n+1)}
    headings = (refs / "resources.md").read_text(encoding="utf8").splitlines()
    core = (root / "SKILL.md").read_text(encoding="utf8")
    if set(index) != expected or len(rows) != len(expected):
        parser.error("Missing, duplicate or unexpected module")
    for key, row in index.items():
        if len(row) != 9 or None in row or not all(row.values()) or key not in core:
            parser.error(key + " invalid contract or index")
        deps = set(row["의존 후보"].split(",")) - {"없음"}
        if deps - expected or key in deps or "## " + row["참조"] not in headings:
            parser.error(key + " invalid reference")
    knowledge.check(index)
    print("28 contracts checked")
elif not args.ids:
    parser.error("Specify module IDs or --check")
guides = knowledge.read("guidance")
sources = knowledge.read("sources")
colors = knowledge.read("palettes")
keys = dict.fromkeys(args.ids)
for key in keys:
    if key not in index and key not in colors and key not in sources:
        parser.error("Unknown ID " + key)
cited = {}
for key in keys:
    if key in sources:
        cited[key] = None
        continue
    row = colors[key] if key in colors else {**index[key], **guides[key]}
    for field, value in row.items():
        print(field, value, sep="  ")
    if key in colors:
        for pair, value in knowledge.ratios(row):
            print(pair, f"{value:.2f}:1")
    cited.update(dict.fromkeys(row["근거"].split(",")))
for key in cited:
    print(*sources[key].values())
