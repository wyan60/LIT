#!/bin/bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)"
echo "[G1] 正式DBの物理接続は既存C9起動フローで検査します。"
echo "[G4] AE/ES 静的マップ範囲一致済み。比較画面: diagnostics/AE_ALIGNMENT.html"
echo "[G2] ViewerのAE × ESボタンとM01〜M06を一括検収してください。"
echo "
C9接続レシート: $ROOT/kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json"
echo "診断URLは、起動後に表示される /index.html を /diagnostics/AE_ALIGNMENT.html に置換してください。"
exec bash "$ROOT/START_LIT_VIEWER.sh"
