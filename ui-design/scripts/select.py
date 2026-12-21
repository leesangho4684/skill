"""Select module contracts without expanding optional dependencies."""
import argparse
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
    print("28 contracts checked")
elif not args.ids:
    parser.error("Specify module IDs or --check")
for key in dict.fromkeys(args.ids):
    if key not in index:
        parser.error("Unknown module " + key)
    for field, value in index[key].items():
        print(field, value, sep="  ")
