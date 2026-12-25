#!/usr/bin/env python3
"""Summarize MLST and reported clonal-complex assignments for the 41 isolates.

The reported CC assignments are read from isolate_metadata.tsv, which was
compiled from the study's isolate metadata workbook. The separate uploaded
CCs.xlsx is retained as supplied and compared row-by-row for discrepancies.
This script does not execute goeBURST or infer CCs.
"""

from __future__ import annotations

import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source_data"
OUT = ROOT / "goeBURST_analysis" / "outputs"

PROFILE_FILE = SOURCE / "mlst_profiles_by_isolate.tsv"
METADATA_FILE = SOURCE / "isolate_metadata.tsv"
UPLOADED_CC_FILE = SOURCE / "cc_assignments_as_supplied.tsv"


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


def st_key(st: str):
    return (0, int(st)) if st.isdigit() else (1, st)


def main() -> int:
    profiles = read_tsv(PROFILE_FILE)
    metadata = read_tsv(METADATA_FILE)
    uploaded_cc = read_tsv(UPLOADED_CC_FILE)

    profile_sts = Counter(row["ST"] for row in profiles)
    metadata_by_strain = {row["Strain"]: row for row in metadata}
    workbook_by_strain = {row["Strain"]: row for row in uploaded_cc}

    if len(metadata_by_strain) != len(metadata):
        raise ValueError("Duplicate Strain values detected in isolate_metadata.tsv.")
    if len(workbook_by_strain) != len(uploaded_cc):
        raise ValueError("Duplicate Strain values detected in cc_assignments_as_supplied.tsv.")
    profile_by_strain = {row["Strain"]: row for row in profiles}
    if len(profile_by_strain) != len(profiles):
        raise ValueError("Duplicate Strain values detected in mlst_profiles_by_isolate.tsv.")
    if set(profile_by_strain) != set(metadata_by_strain):
        raise ValueError("Strain identifiers differ between profile and metadata tables.")
    for strain, profile_row in profile_by_strain.items():
        if profile_row["ST"] != metadata_by_strain[strain]["ST"]:
            raise ValueError(
                f"ST mismatch for {strain}: profile table={profile_row['ST']}, "
                f"metadata table={metadata_by_strain[strain]['ST']}"
            )

    # ST distribution
    st_rows = []
    total = len(profiles)
    for st, count in sorted(profile_sts.items(), key=lambda item: st_key(item[0])):
        st_rows.append({
            "ST": f"ST{st}",
            "Isolate_count": str(count),
            "Percentage": f"{(count / total) * 100:.2f}",
        })
    write_tsv(OUT / "st_distribution.tsv",
              ["ST", "Isolate_count", "Percentage"], st_rows)

    # CC and ST-to-CC summaries based on the study metadata table.
    st_to_cc = defaultdict(set)
    for row in metadata:
        st_to_cc[row["ST"]].add(row["Reported_CC"])

    conflicts = {st: values for st, values in st_to_cc.items() if len(values) != 1}
    if conflicts:
        raise ValueError(f"An ST maps to multiple reported CC labels: {conflicts}")

    st_cc_rows = []
    cc_counts = Counter()
    cc_sts = defaultdict(set)
    for st, count in profile_sts.items():
        cc = next(iter(st_to_cc[st]))
        cc_counts[cc] += count
        cc_sts[cc].add(f"ST{st}")
        st_cc_rows.append({
            "ST": f"ST{st}",
            "Isolate_count": str(count),
            "Reported_CC": cc,
        })

    cc_order = ["CC8", "CC97", "CC5", "CC1", "CC30", "Unassigned"]
    cc_rows = []
    for cc in cc_order:
        if cc not in cc_counts:
            continue
        cc_rows.append({
            "Reported_CC": cc,
            "Isolate_count": str(cc_counts[cc]),
            "STs": ";".join(sorted(cc_sts[cc], key=lambda x: st_key(x[2:]))),
        })
    write_tsv(OUT / "st_to_cc_mapping.tsv",
              ["ST", "Isolate_count", "Reported_CC"],
              sorted(st_cc_rows, key=lambda r: st_key(r["ST"][2:])))
    write_tsv(OUT / "cc_distribution.tsv",
              ["Reported_CC", "Isolate_count", "STs"], cc_rows)

    # Row-wise audit of CC labels in the uploaded CCs.xlsx versus the
    # CC labels in the study metadata workbook.
    audit_rows = []
    for strain in sorted(metadata_by_strain):
        if strain not in workbook_by_strain:
            raise ValueError(f"{strain} is missing from the uploaded CC workbook.")
        m = metadata_by_strain[strain]
        c = workbook_by_strain[strain]
        workbook_cc = c["CC_label_from_uploaded_workbook"]
        metadata_cc = m["Reported_CC"]
        audit_rows.append({
            "Strain": strain,
            "ST": f"ST{m['ST']}",
            "CC_label_from_uploaded_workbook": workbook_cc,
            "Reported_CC_in_study_metadata": metadata_cc,
            "Status": "MATCH" if workbook_cc == metadata_cc else "DISCREPANCY",
        })
    write_tsv(
        OUT / "cc_assignment_audit.tsv",
        ["Strain", "ST", "CC_label_from_uploaded_workbook",
         "Reported_CC_in_study_metadata", "Status"],
        audit_rows,
    )

    mismatches = sum(row["Status"] == "DISCREPANCY" for row in audit_rows)
    print(f"Summarized {total} isolates across {len(profile_sts)} distinct STs.")
    print("Reported CC counts:")
    for row in cc_rows:
        print(f"  {row['Reported_CC']}: {row['Isolate_count']}")
    print(f"CC workbook discrepancies: {mismatches} of {len(audit_rows)} isolates.")
    print(f"Output directory: {OUT}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
