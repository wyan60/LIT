#!/bin/bash
# Prospective G11-C runner. Default only checks binding and mask schedule.
set -euo pipefail
umask 077
here="$(cd -- "$(dirname -- "$0")" && pwd)"
root="$(dirname -- "$here")"
g10="$HOME/LIT/LIT_Phase5_G10_Runs/G10_20270102_095657_2c1bd9eb"
python="$HOME/miniforge3/envs/lit_p5_mps/bin/python"
export PYTHONDONTWRITEBYTECODE=1
case "${1:-}" in
    ""|--check) exec "$python" -B "$here/train_g11_next.py" --root "$root" --g10 "$g10" ;;
    --run)
        if [[ -n "${CODEX_SANDBOX:-}" ]]; then
            printf '%s\n' 'WAITING_FOR_NATIVE_TERMINAL_EXECUTION' >&2
            exit 78
        fi
        exec "$python" -B "$here/train_g11_next.py" --root "$root" --g10 "$g10" --run ;;
    *) printf '%s\n' 'Usage: run_g11_next_native.sh [--check|--run]' >&2; exit 64 ;;
esac
