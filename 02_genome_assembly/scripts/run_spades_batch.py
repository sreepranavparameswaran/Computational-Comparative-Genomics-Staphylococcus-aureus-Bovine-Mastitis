#!/usr/bin/env python3
"""Run SPAdes 3.11.1 for paired-end samples listed in metadata/sample_manifest.tsv."""

import argparse
import csv
import datetime as dt
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ASSEMBLY_DIR = SCRIPT_DIR.parent
PROJECT_ROOT = ASSEMBLY_DIR.parent
DEFAULT_MANIFEST = ASSEMBLY_DIR / "metadata" / "sample_manifest.tsv"
DEFAULT_OUTPUT = ASSEMBLY_DIR / "results" / "assemblies"
DEFAULT_LOGS = ASSEMBLY_DIR / "results" / "logs"
RUN_RECORDS = ASSEMBLY_DIR / "results" / "run_records.tsv"


def parse_args():
    p = argparse.ArgumentParser(
        description="Batch de novo assembly of paired-end reads with SPAdes v3.11.1."
    )
    p.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST,
                   help="Tab-delimited sample manifest (default: metadata/sample_manifest.tsv).")
    p.add_argument("--spades-bin", default="spades.py", help="SPAdes executable (default: spades.py).")
    p.add_argument("--threads", type=int, required=True, help="CPU threads per SPAdes process.")
    p.add_argument("--memory", type=int, required=True, help="SPAdes memory limit in GB.")
    p.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT,
                   help="Root directory for per-sample assembly outputs.")
    p.add_argument("--logs-dir", type=Path, default=DEFAULT_LOGS,
                   help="Directory for captured console logs.")
    p.add_argument("--skip-incomplete", action="store_true",
                   help="Skip rows without both reads or with missing input files; default is to stop before running.")
    p.add_argument("--check-gzip", action="store_true",
                   help="Run gzip -t on .gz inputs before assembly (reads each compressed file fully).")
    return p.parse_args()


def resolve_input(raw_path):
    p = Path(raw_path).expanduser()
    if not p.is_absolute():
        p = PROJECT_ROOT / p
    return p.resolve()


def load_manifest(path):
    if not path.is_file():
        raise RuntimeError("Manifest not found: {}".format(path))
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        required = {"sample_id", "read1", "read2"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise RuntimeError("Manifest must contain columns: sample_id, read1, read2")
        rows = list(reader)
    if not rows:
        raise RuntimeError("Manifest contains no sample rows.")
    seen = set()
    for row in rows:
        sample = (row.get("sample_id") or "").strip()
        if not sample:
            raise RuntimeError("A manifest row has an empty sample_id.")
        if sample in seen:
            raise RuntimeError("Duplicate sample_id in manifest: {}".format(sample))
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", sample):
            raise RuntimeError("Unsafe sample_id '{}'. Use letters, numbers, dot, underscore or hyphen.".format(sample))
        seen.add(sample)
        row["sample_id"] = sample
        row["read1"] = (row.get("read1") or "").strip()
        row["read2"] = (row.get("read2") or "").strip()
    return rows


def validate_rows(rows, skip_incomplete):
    ready, problems = [], []
    for row in rows:
        sample = row["sample_id"]
        if not row["read1"] or not row["read2"]:
            problems.append("{}: read1/read2 mapping is incomplete".format(sample))
            continue
        r1 = resolve_input(row["read1"])
        r2 = resolve_input(row["read2"])
        missing = [str(p) for p in (r1, r2) if not p.is_file()]
        if missing:
            problems.append("{}: input file(s) not found: {}".format(sample, ", ".join(missing)))
            continue
        if r1 == r2:
            problems.append("{}: read1 and read2 point to the same file".format(sample))
            continue
        ready.append((sample, r1, r2))
    if problems and not skip_incomplete:
        raise RuntimeError(
            "Manifest validation failed. No assemblies were started:\n  - " +
            "\n  - ".join(problems) +
            "\nComplete the manifest or rerun with --skip-incomplete to process only fully mapped rows."
        )
    if problems:
        print("WARNING: skipping {} incomplete/missing manifest row(s):".format(len(problems)), file=sys.stderr)
        for item in problems:
            print("  - " + item, file=sys.stderr)
    if not ready:
        raise RuntimeError("No samples with both input files were available to assemble.")
    return ready


def check_spades_version(spades_bin):
    executable = shutil.which(spades_bin) if not Path(spades_bin).exists() else spades_bin
    if not executable:
        raise RuntimeError("SPAdes executable not found: {}".format(spades_bin))
    completed = subprocess.run([executable, "--version"], text=True,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    version_text = completed.stdout.strip()
    if completed.returncode != 0:
        raise RuntimeError("Could not obtain SPAdes version:\n{}".format(version_text))
    if "3.11.1" not in version_text:
        raise RuntimeError("SPAdes v3.11.1 is required. Detected: {}".format(version_text))
    return executable, version_text


def check_gzip(path):
    if path.name.lower().endswith(".gz"):
        result = subprocess.run(["gzip", "-t", str(path)])
        if result.returncode != 0:
            raise RuntimeError("gzip integrity check failed: {}".format(path))


def append_record(record):
    RUN_RECORDS.parent.mkdir(parents=True, exist_ok=True)
    exists = RUN_RECORDS.exists()
    with RUN_RECORDS.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(record.keys()), delimiter="\t", lineterminator="\n")
        if not exists:
            writer.writeheader()
        writer.writerow(record)


def main():
    args = parse_args()
    if args.threads < 1 or args.memory < 1:
        raise RuntimeError("--threads and --memory must both be positive integers.")
    rows = load_manifest(args.manifest.resolve())
    samples = validate_rows(rows, args.skip_incomplete)
    spades_bin, version_text = check_spades_version(args.spades_bin)

    args.output_root.mkdir(parents=True, exist_ok=True)
    args.logs_dir.mkdir(parents=True, exist_ok=True)
    print("Detected {}".format(version_text))
    print("Validated {} sample(s). Assemblies will run sequentially.".format(len(samples)))

    failures = []
    for sample, read1, read2 in samples:
        out_dir = args.output_root / sample
        log_path = args.logs_dir / (sample + ".stdout.log")
        if (out_dir / "contigs.fasta").is_file() and (out_dir / "contigs.fasta").stat().st_size > 0:
            print("[SKIP] {}: contigs.fasta already exists".format(sample))
            append_record({
                "sample_id": sample, "read1": str(read1), "read2": str(read2),
                "spades_version": version_text, "threads": args.threads,
                "memory_GB": args.memory, "command": "", "started": "", "finished": "",
                "status": "skipped_existing_contigs", "output_dir": str(out_dir), "log_file": str(log_path)
            })
            continue
        if out_dir.exists():
            failures.append("{}: output directory exists but no completed contigs.fasta; move/remove it before rerunning".format(sample))
            print("[ERROR] " + failures[-1], file=sys.stderr)
            continue
        if args.check_gzip:
            check_gzip(read1)
            check_gzip(read2)
        command = [spades_bin, "-1", str(read1), "-2", str(read2),
                   "-o", str(out_dir), "-t", str(args.threads), "-m", str(args.memory)]
        command_text = shlex.join(command)
        started = dt.datetime.now().astimezone().isoformat(timespec="seconds")
        print("[RUN] {}".format(sample))
        print("      {}".format(command_text))
        status = "failed"
        try:
            with log_path.open("w", encoding="utf-8") as log_handle:
                log_handle.write("Sample: {}\nSPAdes: {}\nCommand: {}\nStarted: {}\n\n".format(
                    sample, version_text, command_text, started))
                log_handle.flush()
                result = subprocess.run(command, stdout=log_handle, stderr=subprocess.STDOUT)
            if result.returncode == 0 and (out_dir / "contigs.fasta").is_file() and (out_dir / "contigs.fasta").stat().st_size > 0:
                status = "completed"
            else:
                status = "failed_exit_{}".format(result.returncode)
                failures.append("{}: SPAdes returned {}; inspect {}".format(sample, result.returncode, log_path))
        except Exception as exc:
            failures.append("{}: {}".format(sample, exc))
            with log_path.open("a", encoding="utf-8") as log_handle:
                log_handle.write("\nRunner error: {}\n".format(exc))
        finished = dt.datetime.now().astimezone().isoformat(timespec="seconds")
        append_record({
            "sample_id": sample, "read1": str(read1), "read2": str(read2),
            "spades_version": version_text, "threads": args.threads,
            "memory_GB": args.memory, "command": command_text, "started": started,
            "finished": finished, "status": status, "output_dir": str(out_dir),
            "log_file": str(log_path)
        })
        print("[{}] {}".format(status.upper(), sample))

    if failures:
        print("\nAssembly finished with {} issue(s):".format(len(failures)), file=sys.stderr)
        for failure in failures:
            print("  - " + failure, file=sys.stderr)
        return 1
    print("\nAll eligible samples processed. Run records: {}".format(RUN_RECORDS))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print("ERROR: {}".format(exc), file=sys.stderr)
        sys.exit(2)
