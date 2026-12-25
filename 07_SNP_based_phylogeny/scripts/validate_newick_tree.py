#!/usr/bin/env python3
"""Validate a Newick tree's terminal labels and report duplicate/missing metadata labels."""
import argparse
import re
import csv
from pathlib import Path

def labels_from_newick(text):
    # Leaf labels are tokens following '(' or ',' and ending before ':' or ',' or ')'.
    return re.findall(r'(?<=[(,])\s*([^():,;\[\]]+?)\s*(?=[:),;])', text)

p = argparse.ArgumentParser()
p.add_argument("tree", help="Newick tree")
p.add_argument("--metadata", help="TSV containing a leaf_label column")
args = p.parse_args()

tree = Path(args.tree).read_text().strip()
labels = labels_from_newick(tree)
print(f"Tree tips parsed: {len(labels)}")
duplicates = sorted({x for x in labels if labels.count(x) > 1})
if duplicates:
    print("Duplicate labels:", ", ".join(duplicates))
if args.metadata:
    with open(args.metadata, newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    meta = {r["leaf_label"].strip() for r in rows if r.get("leaf_label","").strip()}
    tips = set(labels)
    print("Tree tips without metadata:", *sorted(tips-meta), sep="\n  ")
    print("Metadata labels absent from tree:", *sorted(meta-tips), sep="\n  ")
