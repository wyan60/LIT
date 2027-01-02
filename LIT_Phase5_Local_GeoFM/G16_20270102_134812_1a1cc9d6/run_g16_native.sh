#!/bin/bash
set -euo pipefail
umask 077
if [[ -n "${CODEX_SANDBOX:-}" ]]; then
  printf '%s\n' 'WAITING_FOR_NATIVE_TERMINAL_EXECUTION' >&2
  exit 78
fi
directory="$(cd -- "$(dirname -- "$0")/.." && pwd)"
exec "$HOME/miniforge3/envs/lit_p5_mps/bin/python" -B "$directory/safe/g16_parity.py" "$directory" --native
