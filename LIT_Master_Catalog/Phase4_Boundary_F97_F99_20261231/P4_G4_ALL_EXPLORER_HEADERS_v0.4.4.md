# P4-G4 v0.4.4 — LIT-AE / LIT-ES / LIT-LI 共通ヘッダー統合

2026-12-31 / 非破壊派生候補 / **実HTTP・原本整合技術PASS** / Mac GUI HOLD / 科学的採用HOLD

## 直接のMac GUI指摘
v0.4.3はLIT-LIだけの共通ヘッダーを実装した。統合トップは既に承認済み新コピーと略称を表示していたが、LIT-AE・LIT-ESの内部Viewerは固有ヘッダーのままだった。旧画面内部に独立ヘッダーを持つことと、単一ポートでつながることは別の事項である。

## v0.4.4 の派生表示仕様
- LIT-AE `/viewer/base/LIT-AE/index.html` とLIT-ES `/viewer/index.html` の**HTTP応答HTMLに限り**、ダークグリーンの共通Workbenchヘッダー／共通ナビ／現在位置を追加。配布済みF91–F95と凍結RC8の実ファイルは変更しない。
- 各Viewerの旧ヘッダーのDOMを削除せず、折畳み「元Viewerの版・状態情報を表示」に移して維持。元のJS、科学的詳細画面、地図データ、状態IDを保全する。元画面内のすべてのJS操作が正常に動くかはMac GUIで検収する。
- Local Intelligenceはv0.4.3の直接表示／応答時ヘッダーをそのまま維持し、CSP `frame-ancestors 'none'` を緩めない。
- 統合トップは採用済み「地域を読み解き、環境を評価し、未来を育てる。」および英語版を維持。AE・ES・LIは共通ヘッダーを持つ独立トップレベル画面へ移動し、DashboardとGraphは従来の共通シェルの下で使用。
- 起動ボタンは `LIT-AEを開く`, `LIT-ESを開く`, `LIT-LIを開く`。正式名称／略称の対応は変更しない。
- 科学的HOLD 216件、NULL、各種係数の未承認状態を保持。自動科学的採用、正式原単位DB書込み、RC8変更はしない。

## 実行した検証
- 元F91/RC8の `single_port.py --verify-only`: PASS。
- ZIP内部ハッシュ/CRC: PASS。
- localhost実HTTP 200: canonical top, shell, direct AE, direct ES, direct LI, Dashboard, Graph の7ルート PASS。
- AE/ES応答の共通ヘッダー、6ナビ項目、旧header折畳み、LIの共通headerと元CSP維持を静的に確認。
- Drive保存→再取得→SHA256・実バイト一致PASS。
- **Mac GUIでの新しいAE/ESの地図描画、選択操作・内部ナビ操作は未検収**。今回の技術HTTP PASSをGUI PASSとしない。

## 配布物
`LIT-P4-G4_All_Headers_v0.4.4_20261231_PRIVATE.zip`、79,056,618 bytes、SHA256 `6bb6ed5d66a8dc703266cc35ee09e1238a28e1fbfa3ea75cb16b4eedc38acaff`。
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`、file id `1GJBrHmVEZe2228M0B96vYLGMsd2J404x`。
含有物は元2親ZIP・実行可能サーバー・UIオーバーレイ・ビルドスクリプト・SHA manifest・日本語README・図版入り自己完結HTML・原図SVG。原本と既存v0.4.3は保全。

## Mac検収
旧18816サーバーを終了→別フォルダへ展開→ `shasum -a 256 -c SHA256SUMS.txt` → `bash START_G4_SINGLE_PORT.command`。正式トップからLIT-AE、LIT-ES、LIT-LIをそれぞれ開き、共通ヘッダー、ナビ、地図/指標操作、戻り先を確認する。元Viewerの版・状態表示は折畳み内に保存。正式リリースは研究責任者判断ゲート。
