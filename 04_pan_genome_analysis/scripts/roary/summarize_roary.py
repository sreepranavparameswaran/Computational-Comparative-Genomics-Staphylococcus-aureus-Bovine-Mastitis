#!/usr/bin/env python3
"""Summarize Roary gene_presence_absence.csv into prevalence classes."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

CATEGORIES = (
    ("Core", 99.0, 100.0, "99-100%"),
    ("Soft core", 95.0, 99.0, "95-<99%"),
    ("Shell", 15.0, 95.0, "15-<95%"),
    ("Cloud", 0.0, 15.0, "<15%"),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Count Roary gene families in core, soft-core, shell and cloud classes."
    )
    parser.add_argument("gene_presence_absence_csv", type=Path)
    parser.add_argument("--expected-genomes", type=int, default=41)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--core", type=float, default=99.0)
    parser.add_argument("--soft-core", type=float, default=95.0)
    parser.add_argument("--shell", type=float, default=15.0)
    return parser.parse_args()


def category_for(prevalence: float, core: float, soft_core: float, shell: float) -> str:
    if prevalence >= core:
        return "Core"
    if prevalence >= soft_core:
        return "Soft core"
    if prevalence >= shell:
        return "Shell"
    return "Cloud"


def main() -> int:
    args = parse_args()
    input_csv = args.gene_presence_absence_csv

    if not input_csv.is_file():
        print(f"ERROR: input file not found: {input_csv}", file=sys.stderr)
        return 1
    if args.expected_genomes < 1:
        print("ERROR: --expected-genomes must be at least 1.", file=sys.stderr)
        return 2
    if not (0 <= args.shell <= args.soft_core <= args.core <= 100):
        print("ERROR: thresholds must satisfy 0 <= shell <= soft-core <= core <= 100.", file=sys.stderr)
        return 2

    counts = {name: 0 for name, *_ in CATEGORIES}
    total = 0

    try:
        with input_csv.open("r", newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames or "No. isolates" not in reader.fieldnames:
                raise ValueError("Roary CSV is missing the 'No. isolates' column.")

            for line_number, row in enumerate(reader, start=2):
                raw_value = (row.get("No. isolates") or "").strip()
                try:
                    present = int(raw_value)
                except ValueError as exc:
                    raise ValueError(
                        f"Invalid 'No. isolates' value on CSV line {line_number}: {raw_value!r}"
                    ) from exc

                if not 0 <= present <= args.expected_genomes:
                    raise ValueError(
                        f"Presence count {present} on line {line_number} is outside 0..{args.expected_genomes}."
                    )

                prevalence = (present / args.expected_genomes) * 100.0
                counts[category_for(prevalence, args.core, args.soft_core, args.shell)] += 1
                total += 1
    except (OSError, csv.Error, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if total == 0:
        print("ERROR: no gene-family rows were found in the Roary CSV.", file=sys.stderr)
        return 1

    rows = []
    for name, _, _, prevalence_range in CATEGORIES:
        value = counts[name]
        percentage = (value / total) * 100.0
        rows.append((name, prevalence_range, value, f"{percentage:.1f}"))
    rows.append(("Total", "0-100%", total, "100.0"))

    output = args.output
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(("category", "prevalence_threshold", "gene_families", "percentage_of_pan_genome"))
            writer.writerows(rows)

    print(f"Genomes assessed: {args.expected_genomes}")
    print(f"Total gene families: {total}")
    for name, _, value, percentage in rows[:-1]:
        print(f"{name:10s} {value:>6d} ({percentage}%)")
    if output:
        print(f"Summary written to: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
