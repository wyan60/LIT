#!/bin/bash
set -euo pipefail
umask 077
here="$(cd -- "$(dirname -- "$0")" && pwd)"
root="$(dirname -- "$here")"
export PYTHONDONTWRITEBYTECODE=1
python="$HOME/miniforge3/envs/lit_p5_mps/bin/python"
case "${1:-}" in
    --check) exec "$python" -B "$here/train_g12.py" --root "$root" --check ;;
    ""|--run)
        if [[ -n "${CODEX_SANDBOX:-}" ]]; then
            printf '%s\n' 'WAITING_FOR_NATIVE_TERMINAL_EXECUTION' >&2
            exit 78
        fi
        set +e
        "$python" -B "$here/train_g12.py" --root "$root"
        rc=$?
        set -e
        if [[ -f "$root/restricted/G12_NATIVE_SESSION_STATUS.json" ]]; then
            "$python" -B "$here/score_g12.py" "$root"
        fi
        exit "$rc" ;;
    *) printf '%s\n' 'Usage: run_g12_native.sh [--check|--run]' >&2; exit 64 ;;
esac
