#!/usr/bin/env python3
"""Stage one BPGA-compatible GenBank or protein FASTA file per isolate."""

from __future__ import annotations

import argparse
import csv
import shutil
import sys
from pathlib import Path


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def default_input_dir(file_format: str) -> Path:
    sibling_annotation = project_root().parent / "03_genome_annotation"
    folder = "03_genbank_files" if file_format == "gbff" else "01_protein_sequences"
    return sibling_annotation / folder


def first_nonempty_line(path: Path) -> str:
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            text = line.strip()
            if text:
                return text
    return ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prepare the 41 per-isolate input files for BPGA v1.3."
    )
    parser.add_argument("--format", choices=("gbff", "faa"), default="gbff")
    parser.add_argument("--input-dir", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--expected-genomes", type=int, default=41)
    args = parser.parse_args()

    if args.expected_genomes < 1:
        print("ERROR: --expected-genomes must be at least 1.", file=sys.stderr)
        return 2

    source_dir = (args.input_dir or default_input_dir(args.format)).expanduser().resolve()
    output_dir = (args.output_dir or (project_root() / "work" / f"bpga_inputs_{args.format}")).expanduser().resolve()
    extension = ".gbff" if args.format == "gbff" else ".faa"

    if not source_dir.is_dir():
        print(f"ERROR: input directory not found: {source_dir}", file=sys.stderr)
        print("Supply the source directory explicitly with --input-dir.", file=sys.stderr)
        return 1

    files = sorted(path for path in source_dir.glob(f"*{extension}") if path.is_file())
    if len(files) != args.expected_genomes:
        print(
            f"ERROR: expected {args.expected_genomes} {extension} files, found {len(files)} in {source_dir}",
            file=sys.stderr,
        )
        return 1

    for path in files:
        first_line = first_nonempty_line(path)
        if args.format == "faa" and not first_line.startswith(">"):
            print(f"ERROR: protein FASTA header not found in {path}", file=sys.stderr)
            return 1
        if args.format == "gbff" and not first_line.startswith("LOCUS"):
            print(f"ERROR: GenBank LOCUS record not found at the start of {path}", file=sys.stderr)
            return 1
        if path.stat().st_size == 0:
            print(f"ERROR: empty input file: {path}", file=sys.stderr)
            return 1

    if output_dir.exists() and any(output_dir.iterdir()):
        print(f"ERROR: output directory is not empty: {output_dir}", file=sys.stderr)
        print("Choose a new output directory to avoid overwriting staged inputs.", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = output_dir / "bpga_input_manifest.tsv"
    with manifest_path.open("w", newline="", encoding="utf-8") as manifest_handle:
        writer = csv.writer(manifest_handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("isolate", "input_format", "staged_file", "source_file", "size_bytes"))
        for source in files:
            destination = output_dir / source.name
            shutil.copy2(source, destination)
            writer.writerow((source.stem, args.format, destination.name, str(source), destination.stat().st_size))

    print(f"Staged {len(files)} BPGA input files ({args.format}) in: {output_dir}")
    print(f"Input manifest: {manifest_path}")
    print("Select these 41 files together in BPGA's Input Preparation stage.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
