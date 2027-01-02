#!/bin/bash
set -euo pipefail
umask 077
if [[ -n "${CODEX_SANDBOX:-}" ]]; then
  printf '%s\n' 'WAITING_FOR_NATIVE_TERMINAL_EXECUTION' >&2
  exit 78
fi
here="$(cd -- "$(dirname -- "$0")/.." && pwd)"
"$HOME/miniforge3/envs/lit_p5_mps/bin/python" -B "$here/safe/g18_2_model.py" "$here" native
"$HOME/miniforge3/envs/lit/bin/python" -B "$here/safe/g18_2_analysis.py" "$here"
