#!/usr/bin/env python3
"""Prepare validated, tab-delimited input files for PHYLOViZ goeBURST.

The script does not run PHYLOViZ or the goeBURST algorithm. It prepares the
Typing Data and Isolate Data files that are loaded into the PHYLOViZ GUI.
Only the Python standard library is required.
"""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source_data"
OUTPUT = ROOT / "goeBURST_analysis" / "inputs"

LOCUS_COLUMNS = ["arcC", "aroE", "glpF", "gmk", "pta", "tpi", "yqiL"]
PROFILE_FILE = SOURCE / "mlst_profiles_by_isolate.tsv"
METADATA_FILE = SOURCE / "isolate_metadata.tsv"


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(f"Required input file not found: {path}")
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if not reader.fieldnames:
            raise ValueError(f"No header row found in {path}")
        return [
            {str(k).strip(): (v or "").strip() for k, v in row.items()}
            for row in reader
        ]


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fields, delimiter="\t",
            lineterminator="\n", extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(rows)


def st_sort_key(value: str):
    return (0, int(value)) if value.isdigit() else (1, value)


def require_columns(rows: list[dict[str, str]], required: set[str], name: str) -> None:
    if not rows:
        raise ValueError(f"{name} contains no data rows.")
    missing = required - set(rows[0])
    if missing:
        raise ValueError(f"{name} is missing required columns: {', '.join(sorted(missing))}")


def main() -> int:
    profiles = read_tsv(PROFILE_FILE)
    metadata = read_tsv(METADATA_FILE)

    require_columns(
        profiles, {"Strain", "ST", *LOCUS_COLUMNS}, "mlst_profiles_by_isolate.tsv"
    )
    require_columns(
        metadata,
        {"Strain", "ST", "Reported_CC", "Isolation_location",
         "Isolation_Source", "Collection_date"},
        "isolate_metadata.tsv",
    )

    profile_by_strain = {}
    for row in profiles:
        strain = row["Strain"]
        if not strain:
            raise ValueError("A profile row has an empty Strain identifier.")
        if strain in profile_by_strain:
            raise ValueError(f"Duplicate strain in profile table: {strain}")
        if not row["ST"]:
            raise ValueError(f"Missing ST for strain {strain}")
        for locus in LOCUS_COLUMNS:
            if not row[locus]:
                raise ValueError(f"Missing {locus} allele for strain {strain}")
            if not row[locus].isdigit():
                raise ValueError(
                    f"Non-numeric {locus} allele for {strain}: {row[locus]!r}"
                )
        profile_by_strain[strain] = row

    metadata_by_strain = {}
    for row in metadata:
        strain = row["Strain"]
        if not strain:
            raise ValueError("An isolate metadata row has an empty Strain identifier.")
        if strain in metadata_by_strain:
            raise ValueError(f"Duplicate strain in metadata table: {strain}")
        if not row["ST"]:
            raise ValueError(f"Missing ST for strain {strain}")
        metadata_by_strain[strain] = row

    profile_strains = set(profile_by_strain)
    metadata_strains = set(metadata_by_strain)
    if profile_strains != metadata_strains:
        missing_metadata = sorted(profile_strains - metadata_strains)
        missing_profiles = sorted(metadata_strains - profile_strains)
        raise ValueError(
            "Strain identifiers do not match between source tables. "
            f"Missing metadata: {missing_metadata}; missing profiles: {missing_profiles}"
        )

    profile_for_st = {}
    merged = []
    for strain in sorted(profile_strains):
        p = profile_by_strain[strain]
        m = metadata_by_strain[strain]
        if p["ST"] != m["ST"]:
            raise ValueError(
                f"ST mismatch for {strain}: profile table={p['ST']}, "
                f"metadata table={m['ST']}"
            )
        allele_profile = tuple(p[locus] for locus in LOCUS_COLUMNS)
        st = p["ST"]

        if st in profile_for_st and profile_for_st[st] != allele_profile:
            raise ValueError(
                f"ST{st} has more than one seven-locus allele profile. "
                "Resolve the source data before preparing PHYLOViZ input."
            )
        profile_for_st[st] = allele_profile
        merged.append((st, strain, p, m))

    # PHYLOViZ Typing Data: one row per distinct ST/profile.
    typing_rows = []
    for st in sorted(profile_for_st, key=st_sort_key):
        alleles = profile_for_st[st]
        typing_rows.append({"ST": st, **dict(zip(LOCUS_COLUMNS, alleles))})

    # PHYLOViZ Isolate Data: one row per isolate. The first column (ST) is
    # the key to link each isolate record to its Typing Data profile.
    isolate_rows = []
    for st, strain, p, m in sorted(merged, key=lambda x: (st_sort_key(x[0]), x[1])):
        isolate_rows.append({
            "ST": st,
            "Strain": strain,
            "Reported_CC": m.get("Reported_CC", ""),
            "Isolation_location": m.get("Isolation_location", ""),
            "Isolation_Source": m.get("Isolation_Source", ""),
            "Collection_date": m.get("Collection_date", ""),
        })

    write_tsv(OUTPUT / "typing_data.tsv", ["ST", *LOCUS_COLUMNS], typing_rows)
    write_tsv(
        OUTPUT / "isolate_data.tsv",
        ["ST", "Strain", "Reported_CC", "Isolation_location",
         "Isolation_Source", "Collection_date"],
        isolate_rows,
    )

    print(f"Validated {len(profiles)} isolate-level MLST profiles.")
    print(f"Validated {len(metadata)} isolate metadata records.")
    print(f"Prepared {len(typing_rows)} unique ST profiles for PHYLOViZ.")
    print(f"Prepared {len(isolate_rows)} isolate records for PHYLOViZ.")
    print(f"Typing Data: {OUTPUT / 'typing_data.tsv'}")
    print(f"Isolate Data: {OUTPUT / 'isolate_data.tsv'}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
