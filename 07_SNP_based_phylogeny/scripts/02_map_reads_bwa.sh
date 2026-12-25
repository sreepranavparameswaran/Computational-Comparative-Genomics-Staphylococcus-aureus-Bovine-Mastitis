#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MANIFEST="${1:-$ROOT/data/genomes/read_manifest.tsv}"
REF="${2:-$ROOT/data/reference/K5_reference.fasta}"
OUT="${3:-$ROOT/results/mapping}"
THREADS="${THREADS:-8}"
mkdir -p "$OUT" "$ROOT/logs"
[[ -s "$MANIFEST" && -s "$REF" ]] || { echo "Manifest or reference missing." >&2; exit 1; }
command -v bwa >/dev/null && command -v samtools >/dev/null || { echo "BWA and SAMtools are required." >&2; exit 1; }
# TSV columns: sample_id, read1, read2. Paths may be absolute or relative to project root.
while IFS=$'\t' read -r sample r1 r2; do
  [[ -z "${sample:-}" || "$sample" == "sample_id" || "$sample" == \#* ]] && continue
  [[ -s "$r1" && -s "$r2" ]] || { echo "Missing reads for $sample: $r1 / $r2" >&2; exit 1; }
  echo "Mapping $sample"
  bwa mem -t "$THREADS" "$REF" "$r1" "$r2" 2>"$ROOT/logs/${sample}.bwa.log" \
    | samtools view -@ "$THREADS" -bS - \
    | samtools sort -@ "$THREADS" -o "$OUT/${sample}.sorted.bam" -
  samtools index "$OUT/${sample}.sorted.bam"
  samtools flagstat "$OUT/${sample}.sorted.bam" > "$OUT/${sample}.flagstat.txt"
done < "$MANIFEST"
