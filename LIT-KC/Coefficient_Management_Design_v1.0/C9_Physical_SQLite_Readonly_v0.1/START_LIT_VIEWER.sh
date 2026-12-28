#!/bin/bash
# LIT-ES C6/C7 Viewer — safe localhost launcher for macOS.
# Put this file next to index.html, then run: bash START_LIT_VIEWER.sh
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"

if [[ ! -f "$ROOT/index.html" ]]; then
  echo "ERROR: index.html が見つかりません: $ROOT" >&2
  echo "このスクリプトを、Viewer の index.html があるフォルダに置いてください。" >&2
  exit 2
fi
if [[ ! -f "$ROOT/base/lit-es-viewer/index.html" ]]; then
  echo "ERROR: base/lit-es-viewer/index.html が見つかりません。" >&2
  echo "ZIPを展開した最上位のViewerフォルダから実行してください。" >&2
  exit 2
fi
if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 がありません。Python 3 のある環境で実行してください。" >&2
  exit 3
fi

echo "Viewer folder: $ROOT"
# C9: original SQLite is checked read-only, only a derived local snapshot is written.
# Missing or mismatched sources must not stop the normal Viewer launch.
python3 "$ROOT/kc_adapter/c9_connect.py" --viewer-root "$ROOT" || true
exec python3 -u - "$ROOT" <<'PY'
import os
import subprocess
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

root = sys.argv[1]
handler = partial(SimpleHTTPRequestHandler, directory=root)
server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
url = f"http://127.0.0.1:{server.server_port}/index.html"
print(f"\nLIT-ES Viewer: {url}", flush=True)
print("終了するときは、このターミナルで Control + C を押してください。\n", flush=True)
try:
    if sys.platform == "darwin":
        subprocess.Popen(["open", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    server.serve_forever()
except KeyboardInterrupt:
    print("\nViewer server stopped.", flush=True)
finally:
    server.server_close()
PY
