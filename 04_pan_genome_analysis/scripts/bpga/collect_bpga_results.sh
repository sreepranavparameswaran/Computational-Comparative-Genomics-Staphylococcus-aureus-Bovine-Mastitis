#!/usr/bin/env bash
set -Eeuo pipefail

if [[ $# -lt 1 || $# -gt 2 ]]; then
    echo "Usage: bash collect_bpga_results.sh <BPGA_bin_directory> [destination_directory]" >&2
    exit 2
fi

SOURCE_DIR=$(realpath "$1")
if [[ ! -d "$SOURCE_DIR" ]]; then
    echo "ERROR: BPGA result directory not found: $SOURCE_DIR" >&2
    exit 1
fi

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
PROJECT_DIR=$(cd "$SCRIPT_DIR/../.." && pwd)
DEST_INPUT=${2:-"$PROJECT_DIR/results/BPGA"}
mkdir -p "$(dirname "$DEST_INPUT")"
mkdir -p "$DEST_INPUT"
DEST_DIR=$(cd "$DEST_INPUT" && pwd)

if [[ -n "$(find "$DEST_DIR" -mindepth 1 -maxdepth 1 -print -quit)" ]]; then
    echo "ERROR: destination is not empty: $DEST_DIR" >&2
    echo "Choose a new destination to avoid overwriting existing results." >&2
    exit 1
fi

MANIFEST="$DEST_DIR/bpga_result_manifest.tsv"
printf 'source_relative_path\tstatus\tsize_bytes\tportfolio_path\n' > "$MANIFEST"
COPIED=0
MISSING=0

copy_one() {
    local source_relative="$1"
    local destination_relative="$2"
    local source_file="$SOURCE_DIR/$source_relative"
    local destination_file="$DEST_DIR/$destination_relative"

    if [[ -f "$source_file" ]]; then
        mkdir -p "$(dirname "$destination_file")"
        cp -p "$source_file" "$destination_file"
        printf '%s\t%s\t%s\t%s\n' \
            "$source_relative" "copied" "$(stat -c '%s' "$source_file")" "$destination_relative" >> "$MANIFEST"
        COPIED=$((COPIED + 1))
    else
        printf '%s\t%s\t%s\t%s\n' "$source_relative" "not_found" "0" "$destination_relative" >> "$MANIFEST"
        MISSING=$((MISSING + 1))
    fi
}

# Pan-genome profiles and tabular summaries.
copy_one "Results/Default_Core_Pan_Plot.pdf" "pan_genome/Default_Core_Pan_Plot.pdf"
copy_one "Results/Histogram.pdf" "pan_genome/Histogram.pdf"
copy_one "Results/New_Genes_Plot.pdf" "pan_genome/New_Genes_Plot.pdf"
copy_one "Results/stats.xls" "pan_genome/stats.xls"
copy_one "Core_Pan_Dot_Plot.pdf" "pan_genome/Core_Pan_Dot_Plot.pdf"
copy_one "Core_Pan_Plot.pdf" "pan_genome/Core_Pan_Plot.pdf"
copy_one "pan_genome.txt" "pan_genome/pan_genome.txt"
copy_one "core_genome.txt" "pan_genome/core_genome.txt"
copy_one "pan_box.txt" "pan_genome/pan_box.txt"
copy_one "core_box.txt" "pan_genome/core_box.txt"
copy_one "curve.xls" "pan_genome/curve.xls"
copy_one "histogram.txt" "pan_genome/histogram.txt"
copy_one "new_genes_count.txt" "pan_genome/new_genes_count.txt"
copy_one "matrix.txt" "pan_genome/matrix.txt"

# Functional and pathway summaries.
copy_one "COG_DISTRIBUTION.pdf" "functional/COG_DISTRIBUTION.pdf"
copy_one "COG_DISTRIBUTION_DETAILS.pdf" "functional/COG_DISTRIBUTION_DETAILS.pdf"
copy_one "Major_Cog_Category1.txt" "functional/Major_Cog_Category1.txt"
copy_one "Cog_Category1.txt" "functional/Cog_Category1.txt"
copy_one "KEGG_DISTRIBUTION.pdf" "functional/KEGG_DISTRIBUTION.pdf"
copy_one "KEGG_DISTRIBUTION_DETAILS.pdf" "functional/KEGG_DISTRIBUTION_DETAILS.pdf"
copy_one "kegg_histogram1.txt" "functional/kegg_histogram1.txt"
copy_one "Kegg_count_details1.txt" "functional/Kegg_count_details1.txt"

# Pan-genome and core-genome phylogeny outputs.
copy_one "Pan_phylogeny.pdf" "phylogeny/Pan_phylogeny.pdf"
copy_one "Core_phylogeny.pdf" "phylogeny/Core_phylogeny.pdf"
copy_one "PAN_PHYLOGENY_MOD.nwk" "phylogeny/PAN_PHYLOGENY_MOD.nwk"
copy_one "PAN_PHYLOGENY_MOD.ph" "phylogeny/PAN_PHYLOGENY_MOD.ph"
copy_one "CORE_PHYLOGENY_MOD.ph" "phylogeny/CORE_PHYLOGENY_MOD.ph"

# Representative protein sequences for gene-family classes.
copy_one "REPSEQ_CORE.txt" "representative_sequences/REPSEQ_CORE.txt"
copy_one "REPSEQ_ACCESSORY.txt" "representative_sequences/REPSEQ_ACCESSORY.txt"
copy_one "REPSEQ_UNIQUE.txt" "representative_sequences/REPSEQ_UNIQUE.txt"

printf '\nBPGA results copied: %s\n' "$COPIED"
printf 'Files not found: %s\n' "$MISSING"
printf 'Manifest: %s\n' "$MANIFEST"
