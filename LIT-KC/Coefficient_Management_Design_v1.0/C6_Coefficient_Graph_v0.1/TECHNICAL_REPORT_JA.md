# C6 — 原単位管理・関係グラフViewer統合 v0.1
2026-12-28 | **READONLY DERIVED IMPLEMENTATION / CHROMIUM DOM 9/9 PASS / MAC GUI HOLD / FORMAL KNOWLEDGE DB HOLD**

## 実施
研究責任者が承認した「原単位管理もKnowledge Explorerと同じ構造」を、既存C5 Viewerから非破壊の新しいC6派生版として実装。左「感度分析」の原単位管理入口を独立 `coefficient_explorer/index.html` に接続し、M01〜M06・Z03・評価群・結果区分の選択Contextを渡す。従前のM02出典表示自体は残す。

基準はA05既存Snapshot 27系列＋D1g既存公開コード証拠の増分9系列、合計**12指標36系列**。閲覧できる図は系列→出典・計算→適用条件→評価結果→科学判断の関係を可視化する。**緑実線は確認可能な記録上の参照、橙破線は未証明・候補**。未証明のValue/Rule/Runを推測で補完しない。全件NOT_APPROVED、歴史的Run HOLD、正式DB読込・書込・再計算なし。

## 技術検査
- 既存C5から変更された既存ファイルは `shell.js` のみ。追加 `coefficient_explorer/index.html` と `C6_COEFFICIENT_GRAPH_CHANGELOG.md`。M01〜M06・M04分析・GIS・原単位DBは不変。
- Chromiumの実HTMLメモリ描画：**9/9 PASS**（36 series options、7 nodes、7 edges、初期Context、指標フィルタ、系列詳細、ノード詳細、1行検索、JavaScript error 0）。
- Node構文PASS、ZIP全メンバーManifest 264/264バイト長・SHA256一致、ZIP CRC PASS。
- 私的原本ZIP SHA256 **`bf3c7a5c7eddfba6e16a3283c9fe1bccf8ed44100bee0cfcb453a128489b5c14`**。
- DriveへのZIP/PDF/図版HTML保存後、**3/3実体SHA256一致・ZIP CRC PASS**。

## 成果（保存・回読済）
- [非公開C6派生Viewer ZIP](https://drive.google.com/file/d/1q1LmKCESCHbNleuhZRXcVVyM_roTIiO3/view)
- [閲覧用PDF](https://drive.google.com/file/d/18ktpN2lhvcQ3ks1bUhAyrc4YCwB7u3Mf/view)
- [図版内包HTML](https://drive.google.com/file/d/1eYc28Bui_vUTN356jKkAQrBHBvUWjE6a/view)

## ゲート
Mac通常ブラウザの実機GUIとViewerからのボタン遷移は未検収。実Knowledge/Formula/Provenance DBへの行単位証拠リンクは未接続。正式C5/rc7を変更しない。科学的正式採用・本番リリースは研究責任者判断。単に構造図が表示されるだけで実証済み係数関係のグラフと称しない。
