#!/bin/bash
set -euo pipefail
umask 077
run="$(cd "$(dirname "$0")" && pwd -P)"
if [[ -n "${CODEX_SANDBOX:-}" ]]; then
  echo 'Run in the normal Mac Terminal for native MPS.' >&2
  exit 2
fi
export PYTORCH_ENABLE_MPS_FALLBACK=0
export OPENBLAS_NUM_THREADS=2
"$HOME/miniforge3/envs/lit_p5_mps/bin/python" -B "$run/safe/native.py"
"$HOME/miniforge3/envs/lit/bin/python" -B "$run/safe/collect.py"
