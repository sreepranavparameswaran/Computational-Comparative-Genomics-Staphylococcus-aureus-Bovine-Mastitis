#!/usr/bin/env bash
set -Eeuo pipefail

usage() {
    cat <<'EOF'
Usage:
  bash run_roary.sh <prokka_gff3_directory> <output_directory> [threads]

Environment variables:
  EXPECTED_GENOMES     Expected GFF/GFF3 input count (default: 41)
  ROARY_IDENTITY       Minimum BLASTP identity (default: 95)
  ROARY_CORE_PERCENT   Core-gene prevalence percentage (default: 99)

Run:
  bash run_roary.sh /data/prokka_gff3 ./roary_output 8
EOF
}

if [[ $# -lt 2 || $# -gt 3 ]]; then
    usage >&2
    exit 2
fi

GFF_DIR=$(realpath "$1")
OUT_INPUT=$2
THREADS=${3:-8}
EXPECTED_GENOMES=${EXPECTED_GENOMES:-41}
ROARY_IDENTITY=${ROARY_IDENTITY:-95}
ROARY_CORE_PERCENT=${ROARY_CORE_PERCENT:-99}

if [[ ! -d "$GFF_DIR" ]]; then
    echo "ERROR: GFF3 input directory not found: $GFF_DIR" >&2
    exit 1
fi
if ! [[ "$THREADS" =~ ^[1-9][0-9]*$ ]]; then
    echo "ERROR: thread count must be a positive integer." >&2
    exit 1
fi
if ! [[ "$EXPECTED_GENOMES" =~ ^[1-9][0-9]*$ ]]; then
    echo "ERROR: EXPECTED_GENOMES must be a positive integer." >&2
    exit 1
fi

command -v roary >/dev/null 2>&1 || {
    echo "ERROR: roary was not found in PATH." >&2
    exit 1
}
command -v python3 >/dev/null 2>&1 || {
    echo "ERROR: python3 was not found in PATH." >&2
    exit 1
}

VERSION_TEXT=$(roary -w 2>&1 || true)
if [[ "$VERSION_TEXT" != *"3.13.0"* ]]; then
    echo "ERROR: this workflow targets Roary 3.13.0; detected version output:" >&2
    printf '%s\n' "$VERSION_TEXT" >&2
    exit 1
fi

mapfile -d '' -t GFF_FILES < <(
    find "$GFF_DIR" -maxdepth 1 -type f \( -iname '*.gff' -o -iname '*.gff3' \) -print0 | sort -z
)

if [[ ${#GFF_FILES[@]} -ne $EXPECTED_GENOMES ]]; then
    echo "ERROR: expected $EXPECTED_GENOMES GFF/GFF3 files, found ${#GFF_FILES[@]} in $GFF_DIR" >&2
    exit 1
fi

for gff in "${GFF_FILES[@]}"; do
    if ! grep -q -m1 '^##gff-version[[:space:]]\+3' "$gff"; then
        echo "ERROR: file does not declare GFF3 format: $gff" >&2
        exit 1
    fi
done

mkdir -p "$(dirname "$OUT_INPUT")"
mkdir -p "$OUT_INPUT"
OUT_DIR=$(cd "$OUT_INPUT" && pwd)
if [[ -n "$(find "$OUT_DIR" -mindepth 1 -maxdepth 1 -print -quit)" ]]; then
    echo "ERROR: output directory is not empty: $OUT_DIR" >&2
    echo "Choose a new output directory to avoid overwriting previous results." >&2
    exit 1
fi

LOG_FILE="${OUT_DIR}.roary.log"
MANIFEST_FILE="${OUT_DIR}.input_manifest.tsv"

{
    printf 'sample_or_filename\tinput_gff\n'
    for gff in "${GFF_FILES[@]}"; do
        printf '%s\t%s\n' "$(basename "$gff")" "$gff"
    done
} > "$MANIFEST_FILE"

printf 'Roary version: 3.13.0\n'
printf 'Input genomes: %s\n' "${#GFF_FILES[@]}"
printf 'Threads: %s\n' "$THREADS"
printf 'Minimum BLASTP identity: %s\n' "$ROARY_IDENTITY"
printf 'Core-gene prevalence: %s\n' "$ROARY_CORE_PERCENT"
printf 'Output directory: %s\n' "$OUT_DIR"
printf 'Run log: %s\n' "$LOG_FILE"

roary \
    -p "$THREADS" \
    -i "$ROARY_IDENTITY" \
    -cd "$ROARY_CORE_PERCENT" \
    -f "$OUT_DIR" \
    "${GFF_FILES[@]}" 2>&1 | tee "$LOG_FILE"

PRESENCE_ABSENCE="$OUT_DIR/gene_presence_absence.csv"
if [[ -s "$PRESENCE_ABSENCE" ]]; then
    SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
    python3 "$SCRIPT_DIR/summarize_roary.py" \
        "$PRESENCE_ABSENCE" \
        --expected-genomes "$EXPECTED_GENOMES" \
        --output "$OUT_DIR/gene_family_distribution.tsv"
else
    echo "WARNING: gene_presence_absence.csv was not found; summary step was skipped." >&2
fi

printf '\nRoary workflow finished.\n'
