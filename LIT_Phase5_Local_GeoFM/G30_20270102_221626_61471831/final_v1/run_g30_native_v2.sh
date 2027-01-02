#!/bin/bash
set -euo pipefail
umask 077
run="$(cd -- "$(dirname -- "$0")" && pwd -P)"
native="$HOME/miniforge3/envs/lit_p5_mps/bin/python"
collect="$HOME/miniforge3/envs/lit/bin/python"
if [[ -n "${CODEX_SANDBOX:-}" ]]; then
  printf '%s\n' 'WAITING_FOR_NATIVE_TERMINAL_EXECUTION' >&2
  exit 78
fi
if [[ ! -x "$native" || ! -x "$collect" ]]; then
  printf '%s\n' 'G28 Miniforge interpreter missing at the recorded absolute path' >&2
  exit 78
fi
if [[ $# -gt 1 || ( $# -eq 1 && "$1" != --check ) ]]; then
  printf '%s\n' 'Usage: run_g30_native_v2.sh [--check]' >&2
  exit 64
fi
export PYTORCH_ENABLE_MPS_FALLBACK=0
export OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
"$collect" -E -s -B -c 'import numpy, rasterio, PIL; from scipy.signal import fftconvolve; assert fftconvolve([1.0], [1.0]).item() == 1.0'
"$native" -E -s -B "$run/runtime_v2/native.py" "$@"
if [[ $# -eq 0 ]]; then
  "$collect" -E -s -B "$run/safe/collect.py"
fi
