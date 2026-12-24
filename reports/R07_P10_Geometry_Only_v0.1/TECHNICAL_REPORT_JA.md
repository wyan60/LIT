# R07-P10 v0.1 — 任意領域の純幾何交差（T1）実装・検証

2026-12-24 JST。**A02実幾何×人工ROIで11/11 unittest PASS**。新たなES指標値は計算しない。Mac Viewer・正式Release・科学的採用はHOLD。

## 入力と演算境界
A02のPrivate ZIP `ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip`（SHA-256 `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9`）を直接検査し、既存GeoPackage `homogeneous_polygons_candidates_PRIVATE.gpkg` のEPSG:32654、GH50=7,255件、GH75=7,264件をREAD ONLYで利用。STRtreeで候補を抽出しROIとのintersection・投影平面面積・元ポリゴン内交差率・完全内包・ROI被覆面積を計算。面積総和と交差形状unionの面積差を検査し、二重計上を禁止。

## 実A02×合成ROIの確認
研究対象内の実ポリゴンを基点として150m×130mの人工矩形を設定。GH50/GH75を**別々に実行**。両系列ともROI面積19,500m²、景観ポリゴン被覆16,400m²、域外3,100m²、交差22件（完全内包13、境界切断9）、二重計上差0m²。これは一例の幾何検査であり、任意領域全般の精度や科学的評価ではない。

## 試験とFail-Closed
Python11/11 unittest PASS。GH両系列、決定性、境界切断、二重計上、ES出力未生成、空・不正図形、CRS不一致、混合系列禁止、完全域外拒否を検証。入力EPSG:32654明示必須。評価出力は常に `metric_values=null`、`scientific_approval=NOT_APPROVED`。幾何交差率をESの原単位適用率とは扱わない。

## 保存・再利用
資産ID `LIT-P3-R07-P10-001`。Private Library `/LIT_R07_Private/Prototypes/LIT-P3-R07-P10-001_v0.1_20261224_PRIVATE.zip`、13,469 bytes、SHA-256 `0c2c99dc01bcdbbc5a992c264ca30aacd7d582a7d58585df387b8d7a684b82ff`。Library raw再取得バイト完全一致、ZIP CRCとManifest13ファイルSHA照合PASS。ソースコード、11試験、人工ROIと幾何結果、入力SHA・Run manifest、図版入りHTML/MD/SVGを保存。A02原GeoPackageの再同梱なし。公開報告にPrivateポリゴン座標・評価値は含まない。

## HOLD
T1のViewer地図描画・Mac一括操作検収、T2新規指標評価（対象分母・被覆・原単位・stock/flow・Run系譜）、T3正式統合・科学的採用は未着手。元Viewer、A02、A05、EV02、係数DBは無変更。

![T1幾何演算とT2の境界](REPORT_DIAGRAM.svg)
