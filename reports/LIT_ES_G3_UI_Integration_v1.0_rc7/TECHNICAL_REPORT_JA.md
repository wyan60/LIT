# LIT-ES G3 v1.0-rc7：スクロールメニューと地図高さ調整
2026-12-25／親v1.0-rc6を保全した非破壊UI修正版

## 変更
- 右上の6モジュールメニュー（3列×2行）はそのまま。ページスクロールで元のメニューが画面上端より外れたときに限り、上端固定の6項目メニューを表示。元の位置に戻ると隠れる。2つのメニューの選択状態は同じ`switchModule`を通して同期。狭い画面では固定メニュー3列×2行。
- 地図の横幅はそのまま、地図描画領域の高さをrc6の80%に変更（aspect-ratio:5 / 4、横:縦=5:4）。地図本体を変形せず、MapLibreに既存ResizeObserverでリサイズを通知。
- 既存の共通操作折畳、右セル情報と折畳凡例、M03の地図下A/Bバー、全幅モジュール出力を維持。ES評価選択とM04の見かけ上の差は研究責任者の指示により対象外。

## 変更境界・検証
親v1.0-rc6から実行ファイルの変更は `index.html`、`shell.css`、`shell.js` の3件。GIS、元M01〜M06、原単位DB、評価値を無変更で継承。
- Node JS構文 PASS。固定メニューDOM、スクロール閾値、モジュール選択連動、CSS 5:4 の静的検査 PASS。
- ZIP CRC PASS、Manifest **259項目 SHA256** PASS（Manifestファイルを含むZIPエントリは260）。
- Private Library保存→再取得ZIP SHA256一致PASS。
- Private ZIP: `LIT-ES-G3-INTEGRATION-001_v1.0-rc7_20261225_PRIVATE.zip`、10,688,400 bytes、SHA256 `47e7ff065def6fb8bece736cc6a2f9af8585f55bca07bbb0f64c74f0e26d702d`。
- 保存先：`/LIT_R07_Private/Integrated_Viewer_G3/`

**未検収**：Macでスクロール中の固定メニューの表示・選択切替、地図5:4へのMapLibre再描画、M03 A/B、モジュール各出力。G4総合GUI、G2科学的受入、G5正式昇格はHOLD。

![rc7のレイアウト](RC7_LAYOUT.svg)
