#!/usr/bin/env bash
set -euo pipefail
# Record the versions of every executable used by the SNP-phylogeny workflow.
for tool in bwa bedtools genomeCoverageBed samtools FastTree fasttree python3; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf '\n### %s\n' "$tool"
    case "$tool" in
      bwa) bwa 2>&1 | head -n 3 || true ;;
      bedtools) bedtools --version 2>&1 || true ;;
      genomeCoverageBed) genomeCoverageBed --version 2>&1 || true ;;
      samtools) samtools --version 2>&1 | head -n 3 || true ;;
      FastTree|fasttree) "$tool" 2>&1 | head -n 3 || true ;;
      python3) python3 --version ;;
    esac
  else
    printf '\nMISSING: %s\n' "$tool"
  fi
done
