#!/usr/bin/env python3
"""Calculate contig-level assembly statistics from SPAdes contigs.fasta files."""

import argparse
import csv
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ASSEMBLY_DIR = SCRIPT_DIR.parent
DEFAULT_ASSEMBLIES = ASSEMBLY_DIR / "results" / "assemblies"
DEFAULT_OUTPUT = ASSEMBLY_DIR / "results" / "statistics" / "assembly_statistics.tsv"


def fasta_stats(path):
    lengths = []
    gc = 0
    called = 0
    ambiguous = 0
    current = 0
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if current:
                    lengths.append(current)
                current = 0
            else:
                seq = line.upper()
                current += len(seq)
                gc += seq.count("G") + seq.count("C")
                called += sum(seq.count(base) for base in "ACGT")
                ambiguous += len(seq) - sum(seq.count(base) for base in "ACGT")
    if current:
        lengths.append(current)
    if not lengths:
        raise ValueError("No FASTA sequences found")
    sorted_lengths = sorted(lengths, reverse=True)
    total = sum(sorted_lengths)
    half = total / 2.0
    cumulative = 0
    n50 = 0
    for length in sorted_lengths:
        cumulative += length
        if cumulative >= half:
            n50 = length
            break
    gc_pct = (100.0 * gc / called) if called else 0.0
    return {
        "contigs": len(lengths),
        "total_length_bp": total,
        "largest_contig_bp": sorted_lengths[0],
        "N50_bp": n50,
        "GC_percent": "{:.3f}".format(gc_pct),
        "ambiguous_bases": ambiguous,
    }


def main():
    parser = argparse.ArgumentParser(description="Summarize SPAdes contigs.fasta files.")
    parser.add_argument("--assemblies-dir", type=Path, default=DEFAULT_ASSEMBLIES)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    records = []
    for fasta in sorted(args.assemblies_dir.glob("*/contigs.fasta")):
        try:
            stats = fasta_stats(fasta)
            records.append({"sample_id": fasta.parent.name, "fasta": str(fasta), **stats})
        except Exception as exc:
            print("WARNING: {}: {}".format(fasta, exc))
    if not records:
        raise SystemExit("No readable */contigs.fasta files found under {}".format(args.assemblies_dir))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = ["sample_id", "fasta", "contigs", "total_length_bp", "largest_contig_bp", "N50_bp", "GC_percent", "ambiguous_bases"]
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    print("Wrote {} sample record(s) to {}".format(len(records), args.output))


if __name__ == "__main__":
    main()
