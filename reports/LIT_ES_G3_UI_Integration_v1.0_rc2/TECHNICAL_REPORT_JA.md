# LIT-ES G3 統合Viewer v1.0-rc2 修正技術報告
2026-12-25｜研究責任者がv1.0-rc1のMac画面を確認し、上段UIの修正を指示。**静的PASS・Mac GUI再検収待ち**。

## 実画面の指摘と修正
1. **GIS・ラスタ選択候補が出ない**：元地図側の`r07-extra-select`は非同期で15 GISラスタ候補を追加する。共通シェルが初期ロード時しかコピーしていなかったため、`MutationObserver`で選択肢と無効状態を後追い同期するよう修正。GIS manifestは15 raster＋1 road vector、原本SHA不変。
2. **地図が中央で小さく見える**：iframe埋込み後にMapLibreの再サイズ処理とfitBoundsを行う`resizeMap(fit)`を追加。初期化完了時のrequestAnimationFrameで実行し、親シェルからも再呼出しする。
3. **凡例**：左から撤去し、右のセル情報直下に既定折りたたみの「凡例」を設置。景観型名・色のみ。面積と構成比はM01/M05に保持。
4. **分類比較**：右セル情報の「分類比較」見出し・内容を共通表示から削除。下の補足テキストも削除（元地図ソースの内部データは不変）。
5. **上段高さを抑える**：中央地図を460px→345px、右セル情報の上限375px→215pxに圧縮。右メニュー3×2、地図下M03専用A/B、下段全幅モジュールを維持。

## 保全と検証
親：v1.0-rc1（非破壊保管）。既存ファイルの変更は`index.html`、`shell.css`、`shell.js`、`base/lit-es-viewer/src/app.mjs`の4コードファイル＋技術報告。元のM01〜M06、`base/lit-es-viewer/data/`内GIS・分類・原単位・評価元データはSHA256一致。JS構文、既存Z03名称32件、同期契約NodeテストPASS。ZIP CRC、**Manifest 249ファイルのSHA256** PASS。Private Libraryに新規保存し再取得ZIP SHA256一致。 

ZIP: `LIT-ES-G3-INTEGRATION-001_v1.0-rc2_20261225_PRIVATE.zip`（10,582,437 bytes）。SHA256 `6721b6a56db7b8d50f83cb184cf57b95dae12b2d0d942efa3003ab1e1133de10`。
Private Library: `/LIT_R07_Private/Integrated_Viewer_G3/`。

**未検収**：MacでGIS15候補が表示されること、MapLibre地図の表示面積、M03 A/B操作、M01〜M06表示・出力の動的GUI。G4総合GUI、G2科学的受入、G5正式昇格はHOLD。

![新しい上段UIレイアウト](UI_RC2_LAYOUT.svg)
