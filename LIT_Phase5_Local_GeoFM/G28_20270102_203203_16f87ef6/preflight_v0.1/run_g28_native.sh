#!/bin/bash
set -euo pipefail
umask 077
stage="$(cd -- "$(dirname -- "$0")" && pwd)"
if [[ -n "${CODEX_SANDBOX:-}" ]]; then
  printf '%s\n' WAITING_NATIVE_EXECUTION >&2
  exit 78
fi
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
"$HOME/miniforge3/envs/lit_p5_mps/bin/python" -B "$stage/g28_native.py"
"$HOME/miniforge3/envs/lit/bin/python" -B "$stage/g28_compare.py" --native
if [[ ! -f "$stage/../native_results/safe/G28_RUN_MANIFEST.json" ]]; then
    MPLCONFIGDIR="$stage/../qa/mpl" /opt/homebrew/bin/python3 -B "$stage/g28_report.py" --native
fi
