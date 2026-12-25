#!/usr/bin/env bash
set -Eeuo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: bash run_bpga.sh <BPGA_bin_directory>" >&2
    exit 2
fi

BIN_DIR=$(realpath "$1")
if [[ ! -d "$BIN_DIR" ]]; then
    echo "ERROR: BPGA bin directory not found: $BIN_DIR" >&2
    exit 1
fi

cd "$BIN_DIR"

if [[ -x "./BPGA-Version-1.3" ]]; then
    echo "Launching native BPGA v1.3 from: $BIN_DIR"
    exec ./BPGA-Version-1.3
elif [[ -f "./BPGA-Version-1.3.exe" ]]; then
    if ! command -v wine >/dev/null 2>&1; then
        echo "ERROR: BPGA-Version-1.3.exe was found, but Wine is not installed or not in PATH." >&2
        exit 1
    fi
    echo "Launching the Windows BPGA v1.3 executable through Wine from: $BIN_DIR"
    exec wine ./BPGA-Version-1.3.exe
else
    echo "ERROR: could not find BPGA-Version-1.3 or BPGA-Version-1.3.exe in $BIN_DIR" >&2
    exit 1
fi
