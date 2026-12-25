#!/usr/bin/env python3
"""Create a publication-style gene-family composition graphic from the TSV."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


CATEGORY_ORDER = ("Core", "Soft core", "Shell", "Cloud")
CATEGORY_COLORS = {
    "Core": "#447FAE",
    "Soft core": "#80AED8",
    "Shell": "#8DB5DE",
    "Cloud": "#B7CEE8",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "data" / "gene_family_distribution.tsv",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "figures",
    )
    args = parser.parse_args()

    input_path = args.input.resolve()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    values = {}
    with input_path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            name = row["category"].strip()
            if name in CATEGORY_ORDER:
                values[name] = int(row["gene_families"])

    missing = [name for name in CATEGORY_ORDER if name not in values]
    if missing:
        raise SystemExit(f"Missing categories in {input_path}: {', '.join(missing)}")

    counts = [values[name] for name in CATEGORY_ORDER]
    total = sum(counts)
    if total <= 0:
        raise SystemExit("Gene-family total must be positive.")

    labels = [f"{name}\n{values[name]:,} ({values[name] / total * 100:.1f}%)" for name in CATEGORY_ORDER]
    colors = [CATEGORY_COLORS[name] for name in CATEGORY_ORDER]

    fig, ax = plt.subplots(figsize=(9, 6.5), dpi=180)
    wedges, _ = ax.pie(
        counts,
        startangle=90,
        counterclock=False,
        colors=colors,
        wedgeprops={"width": 0.38, "edgecolor": "white", "linewidth": 2.0},
    )
    ax.text(0, 0.08, f"{total:,}", ha="center", va="center", fontsize=25, fontweight="bold")
    ax.text(0, -0.17, "gene families", ha="center", va="center", fontsize=11)
    ax.legend(
        wedges,
        labels,
        title="Gene-family distribution",
        loc="center left",
        bbox_to_anchor=(0.98, 0.5),
        frameon=False,
        fontsize=11,
        title_fontsize=12,
    )
    ax.set_title("Pan-genome composition across 41 S. aureus isolates", fontsize=15, pad=18)
    ax.set_aspect("equal")
    fig.subplots_adjust(left=0.04, right=0.72, top=0.88, bottom=0.06)

    png_path = output_dir / "pan_genome_composition.png"
    svg_path = output_dir / "pan_genome_composition.svg"
    fig.savefig(png_path, bbox_inches="tight", facecolor="white")
    fig.savefig(svg_path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"PNG written to: {png_path}")
    print(f"SVG written to: {svg_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
