#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BAM_DIR="${1:-$ROOT/results/mapping}"
OUT="${2:-$ROOT/results/coverage}"
REF="${3:-$ROOT/data/reference/K5_reference.fasta}"
mkdir -p "$OUT"
command -v genomeCoverageBed >/dev/null || { echo "BEDTools genomeCoverageBed is required." >&2; exit 1; }
command -v samtools >/dev/null || { echo "SAMtools is required." >&2; exit 1; }
[[ -s "$REF" ]] || { echo "Reference FASTA not found: $REF" >&2; exit 1; }
# Convert reference FASTA headers/lengths into a BEDTools genome file.
samtools faidx "$REF"
cut -f1,2 "$REF.fai" > "$OUT/reference.genome"
shopt -s nullglob
bams=("$BAM_DIR"/*.sorted.bam)
((${#bams[@]})) || { echo "No *.sorted.bam files in $BAM_DIR" >&2; exit 1; }
for bam in "${bams[@]}"; do
  sample="$(basename "$bam" .sorted.bam)"
  genomeCoverageBed -ibam "$bam" -g "$OUT/reference.genome" -d \
    > "$OUT/${sample}.per_position_depth.tsv"
  genomeCoverageBed -ibam "$bam" -g "$OUT/reference.genome" \
    > "$OUT/${sample}.coverage_histogram.tsv"
done
