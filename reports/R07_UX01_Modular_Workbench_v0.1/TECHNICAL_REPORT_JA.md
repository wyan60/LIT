# R07-UX01 v0.1 モジュール型LIT Viewer・選択ポリゴン強調表示

2026-12-24 JST | **独立試作・Node/構文22コマンドPASS／新UIのMac実機検収HOLD**

## 目的と受入済み基盤
R07-P11 v0.1（研究責任者Mac 29/29技術ACCEPT）からの非破壊派生。入力ZIPの現物SHA-256 `c70f4d65f5fbb6a496958db9d14a9cbe7293a73fdada5115464d0ec2ecf772bb` を再照合。従前のP3〜P11評価・地理データ、localhost T1 API、起動スクリプトは保持する。

## 画面再構成
地図共通基盤の下部に、既存結果DOMを移動して4タブを追加。**1 Z03地域プロフィール、2 同質景観・EV02対照、3 任意領域T1幾何、4 A05評価・根拠**。タブは表示の整理であり、計算ロジックを変更しない。元の要素IDとイベント連動を維持し、表示切替と既存ハッシュリンクの対応を実装。キーボード左右矢印、Home/Endでタブ移動可能。

## クリック選択の可視化
GH50 EV02選定32件・GH75全7,264件の実選択時、別GeoJSONレイヤに高コントラストのピンク輪郭・半透明塗りを重ねる。GH系列の切替・T1領域描画開始で強調表示を解除し、以前の選択図形を残さない。地図上の既存Z03境界・GH診断データには書込みなし。GH50全7,255件境界レイヤは未追加（将来別工程）。

## 変更・検証
R07-P11の既存ファイルで変更したのは `lit-es-viewer/index.html`、`style.css`、`src/gh75_polygon_panel.mjs`、`src/ev02_map_selection.mjs`、`src/roi_t1_panel.mjs` の5ファイル。既存172ファイルはバイト不変。新規 `ui_module_workbench.mjs`、`ui_polygon_highlight.mjs`、Node試験などを追加。
Node新旧回帰と全JavaScript構文チェック**22コマンドPASS**。Private Library保存後のZIP SHA完全一致、ZIP CRC正常、内部Manifest183ファイルSHA一致。新UIのChrome実機、MapLibre選択強調、Z03・GH切替・T1モードの操作検収は**未実施**。

## 保存・境界
資産ID `LIT-P3-R07-UX01-001`。Private Library `/LIT_R07_Private/Prototypes/LIT-P3-R07-UX01-001_v0.1_20261224_PRIVATE.zip`、**9,359,467 bytes**、SHA256 `acd0fed93c12540e5144ae2ed89e56ab3aa813f3cbdb7e39d045c2d1fa434486`。Private実評価JSON・GH75幾何・元GPKGは公開せず、技術方法と模式図だけGitHubに登録する。

旧R07-P11の29項目ACCEPTは維持するが、UX01を29/29実機PASSと昇格しない。科学的未承認、T2の任意領域ES値計算、正式Viewer統合・外部公開は引き続きHOLD。

![R07-UX01 architecture](UX01_ARCHITECTURE.svg)
