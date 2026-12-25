#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INPUT_DIR="${1:-$ROOT/data/genomes}"
REF="${2:-$ROOT/data/reference/K5_reference.fasta}"
OUT="${3:-$ROOT/results/mapping}"
THREADS="${THREADS:-8}"
mkdir -p "$OUT" "$ROOT/logs"
[[ -d "$INPUT_DIR" && -s "$REF" ]] || { echo "Genome directory or reference missing." >&2; exit 1; }
command -v bwa >/dev/null && command -v samtools >/dev/null || { echo "BWA and SAMtools are required." >&2; exit 1; }
shopt -s nullglob
files=("$INPUT_DIR"/*.fasta "$INPUT_DIR"/*.fa "$INPUT_DIR"/*.fna)
((${#files[@]})) || { echo "No assembled genome FASTA files found." >&2; exit 1; }
for genome in "${files[@]}"; do
  sample="$(basename "$genome")"
  sample="${sample%.*}"
  echo "Mapping assembled genome: $sample"
  bwa mem -t "$THREADS" "$REF" "$genome" 2>"$ROOT/logs/${sample}.bwa.log" \
    | samtools view -bS - \
    | samtools sort -o "$OUT/${sample}.sorted.bam" -
  samtools index "$OUT/${sample}.sorted.bam"
  samtools flagstat "$OUT/${sample}.sorted.bam" > "$OUT/${sample}.flagstat.txt"
done
