# R00 Mac正式Release読取専用検証 — 実行手順 v0.1
2026-12-23｜実Macは未実行｜研究責任者のR00継続承認の範囲内

## 目的
`~/LIT/LIT_Phase2_v1.0/release`（正式LIT-AE、旧LIT 1）の原本改変なしで、
1. `release_manifest.json` のSHA-256を既存正式記録 `13dfd3f1b70cf00e687cf815f4af683ba65fe291347bb7aa61fcd8b6b1126bb6` と比較。
2. `SHA256SUMS.txt` の629登録ファイルを個々に照合、release本体630ファイルとシンボリックリンクを確認。
3. Viewerソース・APIソース・レポート関連実装を一覧し、GEE版Z03レポート移植の候補を表示。

**サービス起動・ファイル移動・パッケージ再ビルド・DB編集・ネットワークデータ取得はしない。** 保存先は既存Releaseとは独立の新規フォルダ。正式Release原本の全SHA検査は大きなファイルを読み取るが、書き込まない。

## Macで一度実行
既存のGitHub CLI `gh`（認証済みの場合）を使用。GitHubから取得したスクリプトを確認してから実行。検査スクリプトは次を参照：
`https://github.com/wyan60/LIT/blob/main/reports/R00_Asset_Recovery_Readback_v0.2/R00_MAC_RELEASE_READONLY_AUDIT.py`

```bash
set -euo pipefail
P="$HOME/LIT_R00_Audit_Script_20261223.py"
test ! -e "$P"
gh api "repos/wyan60/LIT/contents/reports/R00_Asset_Recovery_Readback_v0.2/R00_MAC_RELEASE_READONLY_AUDIT.py" \
  -H "Accept: application/vnd.github.raw+json" > "$P"
python3 -m py_compile "$P"
E="$HOME/LIT_R00_Audit_$(date +%Y%m%d_%H%M%S)"
python3 "$P" --release "$HOME/LIT/LIT_Phase2_v1.0/release" --out "$E"
cat "$E/R00_MAC_RELEASE_READONLY.json"
```

Pythonによる`py_compile`はスクリプトと同じ場所に`__pycache__`を新規生成する可能性があるため、不要なら省略可。原Releaseの内部には書き込まない。

## 審査する項目
- `overall=PASS` は**Releaseの既存ハッシュ台帳との一致**に限る。実APIのHTTP動作、Viewer実ブラウザ、科学的精度は別。
- `report_implementation_candidates` で該当ソースが見つからなくても、動的生成・他フォルダでの実装不在を証明するわけではない。
- `overall=REVIEW` は入力不足/ハッシュ差/安全性警告で、修復作業を自動実行しない。
- 生成結果JSONと.sha256を、確認のためこのチャットへ添付するか、権限を確認した保存先に置く。非公開の原CSV/GeoTIFF/DBを公開GitHubにアップしない。

## 今回の作業状態
**SCRIPT_SAVED / MAC_RUNTIME_TEST_PENDING / R00_CONTINUES / R01_NOT_STARTED**。スクリプトの実Mac出力が得られるまでは正式Release照合完了とはしない。
