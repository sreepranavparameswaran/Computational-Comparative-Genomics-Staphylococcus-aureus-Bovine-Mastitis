#!/usr/bin/env bash
set -euo pipefail

# CSI Phylogeny v1.4-compatible workflow using the official CGE container.
# Input genomes may be assembled FASTA files or FASTQ reads.
# Reference: S. aureus K5 (NZ_CP020656.1).

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INPUT_DIR="${1:-$ROOT/data/genomes}"
REFERENCE="${2:-$ROOT/data/reference/K5_reference.fasta}"
OUTPUT_DIR="${3:-$ROOT/results/csi_phylogeny/run_01}"
IMAGE="${CSI_PHYLOGENY_IMAGE:-genomicepidemiology/csiphylogeny:latest}"
CPUS="${CSI_CPUS:-8}"

if ! command -v docker >/dev/null 2>&1; then
  echo "ERROR: Docker is required. Install Docker and retry." >&2
  exit 1
fi
[[ -d "$INPUT_DIR" ]] || { echo "ERROR: input directory not found: $INPUT_DIR" >&2; exit 1; }
[[ -s "$REFERENCE" ]] || { echo "ERROR: reference FASTA not found: $REFERENCE" >&2; exit 1; }

shopt -s nullglob
inputs=("$INPUT_DIR"/*.fasta "$INPUT_DIR"/*.fa "$INPUT_DIR"/*.fna \
        "$INPUT_DIR"/*.fastq "$INPUT_DIR"/*.fq \
        "$INPUT_DIR"/*.fastq.gz "$INPUT_DIR"/*.fq.gz)
((${#inputs[@]} > 0)) || { echo "ERROR: no FASTA/FASTQ inputs found in $INPUT_DIR" >&2; exit 1; }

mkdir -p "$OUTPUT_DIR"
ROOT_ABS="$(cd "$ROOT" && pwd)"
INPUT_REL="${INPUT_DIR#"$ROOT"/}"
REF_REL="${REFERENCE#"$ROOT"/}"
OUT_REL="${OUTPUT_DIR#"$ROOT"/}"

# Inputs and reference must be inside the project root for this mount layout.
[[ "$INPUT_REL" != "$INPUT_DIR" && "$REF_REL" != "$REFERENCE" && "$OUT_REL" != "$OUTPUT_DIR" ]] || {
  echo "ERROR: keep input, reference, and output paths inside the project directory." >&2
  exit 1
}

docker run --rm --cpus="$CPUS" \
  -v "$ROOT_ABS:/app" \
  "$IMAGE" \
  --input_files "$INPUT_REL"/* \
  --reference "$REF_REL" \
  --output_dir "$OUT_REL" \
  --depth 10 \
  --relative_depth 10 \
  --prune 10 \
  --snp_qual 30 \
  --mapping_qual 25 \
  --z_score 1.96

echo "CSI Phylogeny completed. Review output directory: $OUTPUT_DIR"
