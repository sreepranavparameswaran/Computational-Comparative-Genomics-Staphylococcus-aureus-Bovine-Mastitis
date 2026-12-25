#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ALIGNMENT="${1:-$ROOT/results/csi_phylogeny/snp_tree.aln.fasta}"
OUT="${2:-$ROOT/results/tree/fasttree_snp_tree.nwk}"
THREADS="${THREADS:-1}"
mkdir -p "$(dirname "$OUT")"
FT="$(command -v FastTree || command -v fasttree || true)"
[[ -n "$FT" ]] || { echo "FastTree 2 executable not found." >&2; exit 1; }
[[ -s "$ALIGNMENT" ]] || { echo "SNP alignment not found: $ALIGNMENT" >&2; exit 1; }
# Nucleotide alignment; FastTree 2 infers an approximately maximum-likelihood tree.
"$FT" -nt -gtr "$ALIGNMENT" > "$OUT"
echo "Newick tree written to $OUT"
