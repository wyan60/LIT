#!/bin/bash
# Run once from the normal Mac Terminal. No installs, network, prompts, or exports.
set -euo pipefail
umask 077
here="$(cd -- "$(dirname -- "$0")" && pwd)"
root="$(dirname -- "$here")"
python="$HOME/miniforge3/envs/lit_p5_mps/bin/python"
export PYTHONDONTWRITEBYTECODE=1
if [[ "${1:-}" == --check ]]; then
    exec "$python" -B "$here/train_g10.py" --root "$root" --check
fi
if [[ -n "${CODEX_SANDBOX:-}" ]]; then
    printf '%s\n' 'WAITING_FOR_NATIVE_TERMINAL_EXECUTION' >&2
    exit 78
fi
if [[ "$(uname -s)" != Darwin || "$(uname -m)" != arm64 ]]; then
    printf '%s\n' 'Native Apple Silicon Mac is required for this primary run.' >&2
    exit 78
fi
set +e
"$python" -B "$here/train_g10.py" --root "$root" --device mps
rc=$?
set -e
if [[ "$rc" -eq 75 && -x /opt/anaconda3/bin/python3 ]]; then
    printf '%s\n' 'Native MPS unavailable or failed. Starting separately labelled CPU natural-only control.' >&2
    exec /opt/anaconda3/bin/python3 -B "$here/train_g10.py" --root "$root" --device cpu
fi
exit "$rc"
