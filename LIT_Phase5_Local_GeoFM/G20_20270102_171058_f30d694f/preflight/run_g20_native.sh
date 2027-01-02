#!/bin/bash
set -euo pipefail
umask 077
here="$(cd -- "$(dirname -- "$0")/.." && pwd)"
if [[ -n "${CODEX_SANDBOX:-}" ]]; then
    printf '%s\n' WAITING_FOR_NATIVE_TERMINAL_EXECUTION >&2
    exit 78
fi
export PYTHONDONTWRITEBYTECODE=1
if [[ "${1:-}" == "--collect" ]]; then
    exec "$HOME/miniforge3/envs/lit/bin/python" -B "$here/safe/g20.py" collect
fi
if [[ $# != 0 ]]; then
    printf '%s\n' 'Usage: run_g20_native.sh [--collect]' >&2
    exit 64
fi
rc=0
"$HOME/miniforge3/envs/lit_p5_mps/bin/python" -B "$here/safe/g20.py" native || rc=$?
if [[ -f "$here/restricted/NATIVE_SESSION.json" ]]; then
    "$HOME/miniforge3/envs/lit/bin/python" -B "$here/safe/g20.py" collect
fi
exit "$rc"
