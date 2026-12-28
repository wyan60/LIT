# Phase3-C1 統合Viewer v1.0-rc7 原本・機能監査

2026-12-28 | 資産 `LIT-KC-C1-VIEWER-RC7-AUDIT-001` | **SOURCE_SHA_MANIFEST_JS_PASS / PRIOR_DIRECTOR_GUI_ACCEPT_RECORDED / NEW_GUI_NOT_RUN / RELEASE_HOLD**

## 先行C0記録の重要な訂正
C0は旧v1.0-rc3のMac GUI未検収を現行課題としていたが、Master Catalogの後続詳細レコードでは**v1.0-rc7の研究責任者によるMacビジュアル・M01〜M06機能受入記録**が存在する。今回のC1では最終の受入済み基準版を**rc7**へ更新。過去の研究責任者検収は尊重するが今回新たなMac GUI再現を実施したとは主張しない。

## 原本の直接取得と検証
ChatGPT Private Libraryの `/LIT_R07_Private/Integrated_Viewer_G3/LIT-ES-G3-INTEGRATION-001_v1.0-rc7_20261225_PRIVATE.zip`（10,688,400 bytes）を直接materializeし、Catalog登録SHA `47e7ff065def6fb8bece736cc6a2f9af8585f55bca07bbb0f64c74f0e26d702d` と実バイトSHA256が完全一致。親rc6 ZIPも直接取得し、SHA `7ffb32b67d9829e231257b63ef73517901192cbed0685d386d9443259b639a7f` と一致。両ZIP CRC PASS。

rc7 ZIPには260エントリ、Manifest `PACKAGE_MANIFEST.json` に259ファイル。**Manifest記載259ファイルすべてSHA256/size PASS、missing 0。** 同一原本内のJS/MJS40ファイルをNode `--check` で検査し**40/40構文PASS**。

rc6→rc7で内容が変わった既存ファイルは `PACKAGE_MANIFEST.json`、`TECHNICAL_REPORT_JA.md`、`TECHNICAL_REPORT_JA.html`、`index.html`、`shell.css`、`shell.js` の6件のみ。追加は `RC7_LAYOUT.svg` の1件。モジュールHTML（M01〜M06等）・元GIS・評価データ・原単位は**rc6との差分なし**。rc7のUI変更は地図高さrc6比80%（横:縦5:4）およびスクロール時の固定コンパクト6モジュールメニュー表示・同期。

## 現在のゲート
- **PASS（新規実測）**：原本2ZIP SHA、rc7 Manifest259/259、CRC、rc6差分、JS40/40構文。
- **過去の研究責任者受入あり**：rc7 Mac GUIビジュアル、M01〜M06機能、M03比較（Master Catalog後続の受入記録）。
- **今回新規GUI検収**：NOT_RUN。GUI追加変更もなし。
- **TODO**：「全地域へ戻る」操作の再設置。
- **HOLD**：ES評価ボタンとM04表示結果の不一致、G2科学的評価、G4/G5正式運用・リリース、個別Value/Rule/Run真正性。
- **不変**：K3-05の地形・PCA解釈はNDVI炭素算式やEN01値、正式KC/Viewerへ反映しない。

## 保存
- [1頁PDF（原本SHAとゲート一覧）](https://drive.google.com/file/d/17Gucmb0RTRLyiTAlIhBWPoyHVlgTsHzX/view) SHA256 `4f6b73448527562fa18b9c735f58616f1ee33e181ca87868d31091beb1be020e`
- [図版付きHTML](https://drive.google.com/file/d/1x1ViB8TH_dRQx192cf58iUU5OwUC3Zdi/view) SHA256 `058ba02cf8d4f4d0fd87840ea90e1d6d69dc5408dee277db3b2f319334ebdf44`
- [監査JSON・コード系譜・MD/HTML/PDF・SHA ZIP](https://drive.google.com/file/d/13xpqds6BPopSHMYDwnghz0JOxgqWWSX1/view) 7785 bytes、SHA256 `3537c61f88fd4f751682e8fc9415f6387f9025a007373b8003e66bb65aa92024`。ZIPには**Private Viewer本体を含めない**。Drive metadataと実バイトSHA一致、PDF画像レンダリング目視確認済み。

C1はここで研究責任者判断ゲート停止。既存rc7 Viewerを改変せず、次工程では未解決の「全地域へ戻る」の仕様を元UIで検査したうえで機能修正を別版として検討する。