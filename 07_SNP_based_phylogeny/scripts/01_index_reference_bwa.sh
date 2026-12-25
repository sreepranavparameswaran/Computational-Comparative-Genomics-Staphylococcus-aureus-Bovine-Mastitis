#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REF="${1:-$ROOT/data/reference/K5_reference.fasta}"
[[ -s "$REF" ]] || { echo "Reference FASTA not found: $REF" >&2; exit 1; }
command -v bwa >/dev/null || { echo "BWA is not installed." >&2; exit 1; }
# BWA index files are written beside the reference FASTA.
bwa index "$REF"
echo "BWA reference index created for: $REF"
