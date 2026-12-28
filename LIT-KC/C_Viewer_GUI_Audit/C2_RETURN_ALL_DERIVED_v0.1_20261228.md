# Phase3-C2 「全地域へ戻る」操作の非破壊派生 v0.1
2026-12-28 | Asset LIT-KC-C2-RETURN-ALL-001 | SOURCE_QA_PASS / MAC_GUI_HOLD / RELEASE_NO_GO

## 目的と変更
G3 Viewerの研究責任者が先行検収したrc7を親版として、共通操作が折り畳まれていても押せる「全地域へ戻る」を追加。親版は無変更。Private ZIP原本260エントリを直接展開し、index.html, shell.js, shell.cssの3ファイルだけを変更。C2_CHANGELOG.mdを追加してPACKAGE_MANIFEST.jsonを再生成。元のM01〜M06、GIS、評価原データ、係数、GH75 A/B比較は変更なし。既存shared-areaをallにしてchangeイベントを発火、SELECT_Z03(null)でZ03選択解除、既存sync()とresizeMap(true)を利用。評価群や結果区分はそのまま保持。

## 原本・検証
親rc7 ZIP SHA256: 47e7ff065def6fb8bece736cc6a2f9af8585f55bca07bbb0f64c74f0e26d702d。
派生ZIPは10,689,176 bytes、SHA256 6b8776960c47fbfc76232932df0985cd95d615f31a6e8d620ee43d027d65b5f5。
Manifest 259/259ファイルSHA・サイズ一致、派生ZIP全261エントリCRC PASS、JS/MJS40/40構文PASS、静的・Manifest・差分等の311/311項目PASS。
JS VMで実クリックハンドラのall指定・null通知・モジュール同期委譲・地図fit要求・繰返し操作5/5 PASS。ただし隔離テストでありGUI実機検証ではない。
Headless Chromiumでlocalhost / file URLを試みたが両方 ERR_BLOCKED_BY_ADMINISTRATOR。Mac GUIも未実施でHOLD。

## 成果
- [Private派生Viewer ZIP](https://drive.google.com/file/d/1v8GYJpLzd0r2J-pxeZunxR4TdqFIE6cQ/view) — Drive SHA完全一致。原評価データ等を含むためGitHub公開禁止。
- [技術報告PDF](https://drive.google.com/file/d/1qgNnxR0KtxuJ_0xExddn_Q2S5igLtC6m/view) — ローカルPDFはレンダリング確認。Driveアップロード後にバイト変換がありSHA一致とは主張しない。
- [フロー図を含む技術HTML](https://drive.google.com/file/d/1G-kZCWRNUyP6ylLWqXiFJGwfVfftjhSs/view) — Drive SHA一致。
- [Evidence ZIP](https://drive.google.com/file/d/1ixEXs3EpkjFs3F05qIWX1z7_7rDUcDZZ/view) — SHA256 e350c09698c5905785b8877a34db074b0be926bf76b75a8ea14bcd8e82de8722、Drive一致、ソースViewer本体は含めない。

## 次ゲート
Mac実機でZ03選択→全地域へ戻る、地図の全域fit、折畳み状態のボタン、M01〜M06とGH75 A/Bの非回帰を確認してから判断。既存rc7原本、NDVI炭素評価、正式KC、M04・G2/G4/G5は変更なし。正式リリースはNO-GO。