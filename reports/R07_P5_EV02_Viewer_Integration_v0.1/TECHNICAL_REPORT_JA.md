# R07-P5 v0.1 EV02同質景観対照のViewer読取専用接続
2026-12-24 JST | **機械的8/8 PASS／新規Mac GUI・正式統合・科学的承認HOLD**

## 前提と変更範囲
R07-P3 v0.1の既存Viewerを非破壊で再利用。R07-P4 v0.1のPrivate対照JSONを改変せず追加。基準P3の既存ファイル変更は `lit-es-viewer/index.html` 1ファイルのみ。新規 `lit-es-viewer/src/ev02_contrast_panel.mjs` と `lit-es-viewer/data/ev02_pair_comparison_PRIVATE.json` を追加。その他既存140ファイルはbyte identical。R07-P3本体・EV02原本・正式Viewer・A05・原単位DBは無変更。

## 実装機能
Viewerの評価エリアにEV02対照読取専用パネルを追加。18組から対照組を選択し、13指標から評価対象を選択。High/Lowの2事例について、ポリゴンID、診断系列、面積、セル数、原本値、値状態、対象量・適用量・適用率を**文字列のまま**表示。NULLをゼロ化せず、DIAGNOSTIC / HOLD状態を維持。差分、ランキング、因果、追加のGIS・原単位評価計算は行わない。地図上のポリゴンクリック選択は**未実装**。

## 現物・試験
- R07-P4 ZIP SHA256 `8e65bd3f0b51384a9f3c2f7a1acc2ad96bf8025842633da542dfacfc03808e20` を入力として確認。
- R07-P4の18対照組36事例×13指標の元JSONとViewer同梱JSONが同一。
- JavaScript構文3件、既存Node回帰4件、JSON整合1件、**合計8/8 PASS**。
- 成果ZIP内部Manifest146実ファイル SHA・ZIP CRC合格。
- Private Library `/LIT_R07_Private/Prototypes/LIT-P3-R07-P5-001_v0.1_20261224_PRIVATE.zip`、6,748,728 bytes、SHA256 `1235d4fdbd108cabb293ec40151fea99538b7cc6a9057d857ac859465063404d`、保存後のraw再取得完全byte一致。

## 検収境界
P3・P4とP5のViewer操作は研究責任者の一括Macブラウザ検収までHOLD。正式Viewer正本の上書き、科学的受入、任意領域計算、ポリゴンの幾何選択、公開は行わない。今回の実行はチャット内の同期実装であり、独立Work Agentではない。

![P5構成図](P5_VIEWER_FLOW.svg)
