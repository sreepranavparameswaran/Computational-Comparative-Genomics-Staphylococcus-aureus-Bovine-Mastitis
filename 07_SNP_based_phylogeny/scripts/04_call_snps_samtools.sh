#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BAM_DIR="${1:-$ROOT/results/mapping}"
REF="${2:-$ROOT/data/reference/K5_reference.fasta}"
OUT="${3:-$ROOT/results/samtools}"
mkdir -p "$OUT"
command -v samtools >/dev/null || { echo "SAMtools is required." >&2; exit 1; }
[[ -s "$REF" ]] || { echo "Reference FASTA not found: $REF" >&2; exit 1; }
samtools faidx "$REF"
shopt -s nullglob
bams=("$BAM_DIR"/*.sorted.bam)
((${#bams[@]})) || { echo "No sorted BAM files in $BAM_DIR" >&2; exit 1; }
# SAMtools mpileup output is retained for downstream SNP filtering/site validation.
samtools mpileup -f "$REF" -q 25 -Q 0 -d 100000 "${bams[@]}" \
  > "$OUT/all_samples.mpileup"
echo "mpileup written to $OUT/all_samples.mpileup"
echo "Apply the CSI Phylogeny v1.4 SNP quality, depth, relative-depth, distance and Z-score filters before alignment."
