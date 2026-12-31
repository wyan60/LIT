# P4-G4 v0.4.2 — 正式キャッチコピーとLITモジュール略称のGUI反映

2026-12-31 / NON-DESTRUCTIVE COPY UPDATE / MACHINE PASS / DRIVE_BYTE_READBACK_PASS / MAC_GUI_HOLD / SCIENCE_HOLD

## 研究責任者採用済み文言
- Spatial Intelligence Workbench
- 日本語：**地域を読み解き、環境を評価し、未来を育てる。**
- English: **Understanding Places · Evaluating Environments · Nurturing the Future**
- 正式説明文：**Global・Regional・Local Intelligenceを統合し、地理的理解、地域評価、知識形成を支援する研究基盤**
- Landscape Intelligence Explorer = **LIT-AE**／**LIT-AEを開く**
- Ecosystem Services Explorer = **LIT-ES**／**LIT-ESを開く**
- Local Intelligence Explorer = **LIT-LI**／**LIT-LIを開く**

承認記録 [P4_G4_WORKBENCH_COPY_APPROVAL_20261231.md](P4_G4_WORKBENCH_COPY_APPROVAL_20261231.md) に準拠。

## 変更内容
- 先行v0.4.1の正式モジュール略称を維持し、派生統合トップ `UI_OVERLAY/launch.html` と共通シェル `UI_OVERLAY/shell.html` に新しい日本語・英語コピー、正式説明文を表示。
- `single_port.py` の派生HTML SHA256ピン2件を現物に合わせて更新。元のF91–F95 ZIPとG4派生親ZIPは実バイト不変、個別Explorer・RC8・Knowledge Core・係数DBは無変更。
- `WORKBENCH_COPY_APPROVED.csv` と `MODULE_TERMINOLOGY.csv` に正式表記を分離。旧コピーは採用履歴としてのみ維持。
- HTML単独で読める図版内包の増補報告 `TECHNICAL_REPORT_COPY_v0.4.2.html`、原図SVG、PDF、試験ログ・SHA一覧を追加。従来のBUILD_SOURCE.pyは旧基底版用として保持し、差分適用なしでv0.4.2を再生成できると誤表示しない。

## 実行検証
15/15 表示文言・略称・不変性・SHAピン検査PASS。Python構文PASS。元サーバー `single_port.py --verify-only` PASS、正規トップの実HTTP 200を確認。ZIP 26メンバーのCRC・SHA PASS。増補PDFを画像に描画し、日本語を目視確認。
**Mac GUIはこの版に関して未検収**。本番統合・正式凍結・科学的採用は行わない。

## 成果物の正式保存
`LIT-P4-G4_Terminology_v0.4.2_20261231_PRIVATE.zip`、79,032,723 bytes、SHA256 `9cda70e82faa55cc460d6a363182ab41b97d482baf6e6eff64ac42a25858f295`。
Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/` file ID `1JgwS2ZLNa1GmKK15sd0_2w9So2a4QZ0z`。アップロード後に実体を再取得し、原ZIPとSHA256・バイト一致PASS。

## Mac確認
v0.4.1等の既存18816サーバーを終了後、新ディレクトリに展開し、`shasum -a 256 -c SHA256SUMS.txt`、`bash START_G4_SINGLE_PORT.command`。正規トップ `http://127.0.0.1:18816/phase4/launch.html` を開き、トップの日本語・英語キャッチコピー、説明文、3ボタン名、シェル内表示を確認する。既存のLI独立ページ・CSPを保持する。

Parent [Issue #75](https://github.com/wyan60/LIT/issues/75).
