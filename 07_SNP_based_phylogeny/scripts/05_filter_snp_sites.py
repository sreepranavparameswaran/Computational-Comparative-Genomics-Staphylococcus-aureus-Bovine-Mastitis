#!/usr/bin/env python3
"""Filter a tab-delimited SNP candidate table using the study's reported thresholds.

Input must contain: chrom, pos, depth, relative_depth, snp_quality,
mapping_quality, z_score, ref, alt, and one genotype column per sample.
This operates on a parsed candidate table, not raw mpileup text. The CSI
Phylogeny v1.4 workflow remains the reference implementation for its complete
SNP calling, site-validation and filtering procedure.
"""
import argparse
import csv
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input_tsv")
    ap.add_argument("output_tsv")
    ap.add_argument("--min-depth", type=int, default=10)
    ap.add_argument("--min-relative-depth", type=float, default=0.10,
                    help="Fraction, e.g. 0.10 for 10 percent")
    ap.add_argument("--min-distance", type=int, default=10)
    ap.add_argument("--min-snp-quality", type=float, default=30)
    ap.add_argument("--min-mapping-quality", type=float, default=25)
    ap.add_argument("--min-z-score", type=float, default=1.96)
    args = ap.parse_args()
    required = {"chrom","pos","depth","relative_depth","snp_quality",
                "mapping_quality","z_score","ref","alt"}
    with open(args.input_tsv, newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if not required.issubset(reader.fieldnames or []):
            raise SystemExit("Input lacks required columns: " + ", ".join(sorted(required-set(reader.fieldnames or []))))
        rows = list(reader)
        fields = reader.fieldnames
    candidates = []
    for row in rows:
        try:
            ok = (int(row["depth"]) >= args.min_depth and
                  float(row["relative_depth"]) >= args.min_relative_depth and
                  float(row["snp_quality"]) >= args.min_snp_quality and
                  float(row["mapping_quality"]) >= args.min_mapping_quality and
                  abs(float(row["z_score"])) >= args.min_z_score and
                  row["ref"] != row["alt"])
        except (ValueError, TypeError):
            continue
        if ok:
            candidates.append(row)
    candidates.sort(key=lambda r: (r["chrom"], int(r["pos"])))
    selected, last = [], {}
    for row in candidates:
        chrom, pos = row["chrom"], int(row["pos"])
        if chrom not in last or pos-last[chrom] >= args.min_distance:
            selected.append(row)
            last[chrom] = pos
    with open(args.output_tsv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(selected)
    print(f"Input candidates: {len(rows)}")
    print(f"Passing thresholds and distance filter: {len(selected)}")
    print(f"Output: {args.output_tsv}")

if __name__ == "__main__":
    main()
