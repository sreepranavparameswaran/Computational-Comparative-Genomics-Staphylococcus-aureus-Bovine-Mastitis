#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MANIFEST="${1:-$ROOT/data/genomes/read_manifest.tsv}"
REF="${2:-$ROOT/data/reference/K5_reference.fasta}"
THREADS="${THREADS:-8}"
export THREADS
bash "$ROOT/scripts/01_index_reference_bwa.sh" "$REF"
bash "$ROOT/scripts/02_map_reads_bwa.sh" "$MANIFEST" "$REF"
bash "$ROOT/scripts/03_coverage_bedtools.sh"
bash "$ROOT/scripts/04_call_snps_samtools.sh"
echo "Mapping, coverage and mpileup stages completed."
echo "Next: parse mpileup into a candidate SNP table, apply validated CSI-equivalent filters/site validation, build the SNP alignment, then run FastTree."
echo "For the published CSI Phylogeny v1.4 analysis, use the official CSI Phylogeny workflow as the authoritative end-to-end implementation."
