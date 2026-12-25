#!/usr/bin/env python3
"""Summarize spa typing calls from the isolate-level TSV file."""

from collections import Counter
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "spa_typing_results_41_isolates.tsv"


def main():
    with INPUT.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))

    counts = Counter(row["spa_type"].strip() or "unknown" for row in rows)
    unknown = counts.pop("unknown", 0)
    typeable = sum(counts.values())

    print(f"Total isolates: {len(rows)}")
    print(f"Typeable isolates: {typeable}")
    print(f"Untypeable/unknown records: {unknown}")
    print(f"Distinct named spa types: {len(counts)}")
    print("\nspa type\tisolates")
    for spa_type, count in sorted(counts.items()):
        print(f"{spa_type}\t{count}")


if __name__ == "__main__":
    main()
