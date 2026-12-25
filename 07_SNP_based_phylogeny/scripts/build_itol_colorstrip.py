#!/usr/bin/env python3
"""Create an iTOL DATASET_COLORSTRIP annotation from an isolate metadata TSV."""
import argparse, csv
from pathlib import Path

PALETTE = ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE",
           "#AA3377", "#BBBBBB", "#000000", "#44AA99", "#999933"]

p = argparse.ArgumentParser()
p.add_argument("metadata_tsv")
p.add_argument("--field", required=True, help="Metadata column, e.g. ST, CC, spa_type, mastitis_status, state")
p.add_argument("--output", required=True)
p.add_argument("--label-column", default="leaf_label")
args = p.parse_args()

with open(args.metadata_tsv, newline="") as fh:
    rows = list(csv.DictReader(fh, delimiter="\t"))
if not rows:
    raise SystemExit("Metadata file is empty.")
if args.field not in rows[0] or args.label_column not in rows[0]:
    raise SystemExit(f"Required columns: {args.label_column!r} and {args.field!r}")

values = sorted({r[args.field].strip() for r in rows if r.get(args.field, "").strip()})
colors = {v: PALETTE[i % len(PALETTE)] for i, v in enumerate(values)}
out = [
    "DATASET_COLORSTRIP",
    "SEPARATOR TAB",
    f"DATASET_LABEL\t{args.field}",
    "COLOR\t#333333",
    "STRIP_WIDTH\t25",
    "MARGIN\t5",
    "SHOW_INTERNAL\t0",
    "DATA",
]
for row in rows:
    label, value = row[args.label_column].strip(), row[args.field].strip()
    if label and value:
        out.append(f"{label}\t{colors[value]}\t{value}")
Path(args.output).write_text("\n".join(out) + "\n")
print(f"Wrote {args.output}; categories: {len(values)}")
