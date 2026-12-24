# R07-UX02 v0.1 — GH75同質景観ポリゴンを主題図として利用

2026-12-24 JST｜**GH50評価既定、GH75は参考主題図、原本・計算不変。Mac実機GUI検収HOLD。**

## 研究責任者の決定
GH75の同質景観ポリゴンの地図表現を保全し、LIT-AEと同様に「主題図」の選択肢に配置する。GH50を通常のES評価基準とする。主題図をGH75へ変更しても評価条件を勝手に切り替えない。Z03境界・道路・GH候補などは補助レイヤとして重ねる。

## 実装
- 主題図のラジオ的単一選択：`土地利用景観16区分（候補）`（基準GH50ラスタ）／`同質景観ポリゴン（GH75参考・16景観型）`。
- GH75主題図を選択すると元GH75 7,264ポリゴンのFillを既存16景観型凡例カラーで塗り、細い輪郭を描画。ラスタ主題図は非表示にする。Z03/道路オーバーレイの設定は変更しない。
- GH75の主題図表示は分析シリーズGH50から独立。クリックによるポリゴンID・属性Inspector・ピンク色選択強調は既存実装を利用。
- GH50/GH75計算側のセレクトは詳細の「感度分析・抽出条件（研究用）」へ格納。既定GH50で開始する。両案の元データは削除しない。
- 起動スクリプトは、アクティブな`CONDA_PREFIX`と既存lit候補Pythonを実際に`shapely/fiona/pyproj`が使えるかで選別し、以前のFiona環境誤選択を回避するよう改修。

## 差分・検証
親R07-UX01 ZIP SHA-256 `acd0fed93c12540e5144ae2ed89e56ab3aa813f3cbdb7e39d045c2d1fa434486` を実体照合。変更した既存4ファイル：`lit-es-viewer/index.html`、`lit-es-viewer/src/app.mjs`、`lit-es-viewer/src/gh75_polygon_panel.mjs`、`start_r07_p11_t1.command`。既存180ファイルはbyte不変。

新しい主題図契約のNode試験、全既存`test_*.mjs`、全`src/*.mjs`構文、shell `bash -n`がPASS。新規実機Chrome・地図の着色／クリック・GH50評価不変のGUI検収は未実施。データの新規計算・評価値の書換えなし。

## 成果
資産ID `LIT-P3-R07-UX02-001`、`LIT-P3-R07-UX02-001_v0.1_20261224_PRIVATE.zip`、**9,376,208 bytes**、SHA-256 `ca3e25b3d0f59b371390228357a02a839d6085bdce10a54cb2f516236b9fe0ba`。Private Library `/LIT_R07_Private/Prototypes/`へ正式保存し再取得バイト・SHA一致、ZIP CRCと内部Manifest190ファイル照合PASS。

## 残課題
GH50の全7,255件ポリゴン主題図は未実装（既存EV02選定32件表示のみ）。GH50はUI既定であり科学的正式採用ではない。T2任意領域のES指標計算・正式Viewer反映・外部公開はHOLD。

![主題図・評価条件の分離](UX02_LAYER_MODEL.svg)
