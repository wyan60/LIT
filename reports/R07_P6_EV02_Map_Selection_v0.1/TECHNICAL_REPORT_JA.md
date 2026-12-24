# R07-P6 v0.1 — EV02登録ポリゴンの地図選択とP5対照の連動
2026-12-24 JST｜**診断読取専用・機械検証PASS・Mac一括Viewer検収HOLD**

## 現物再利用
R07-P5 ZIP SHA256 `1235d4fdbd108cabb293ec40151fea99538b7cc6a9057d857ac859465063404d` とEV02 Private ZIP SHA256 `93e3b52248f4899371427d070dbf5dcd0d70bede8e031f24e77fbe8e90c25e51` を直接取得・照合。EV02 `EV02_CASE_POLYGONS_PRIVATE.gpkg` のEPSG:32654からMapLibre用WGS84へ幾何変換。原EV02 32固有ポリゴンと、18対照組・36 high/low役割は**36/36厳密対応**。一部ポリゴンは複数役割。

## Viewer機能
既存EV02登録32ポリゴンを診断レイヤとして表示・非表示切替。地図で登録ポリゴンをクリックするとP5の該当対照を選択し、元の13指標表示を再利用。多重役割は最初の組を選択し、他の候補も提示。元10mセル選択は保持。**GH50ポリゴンだけ**（GH75は未整備）。任意ポリゴン、幾何生成、評価値の再計算は行わない。

## 変更・保全
R07-P5の`lit-es-viewer/index.html`、`src/app.mjs`、`src/ev02_contrast_panel.mjs`の3ファイルを別版で変更し、`src/ev02_map_selection.mjs`、Private GeoJSON、Node試験を追加。Package Manifestを新規生成。旧P5の他143ファイルはbyte identical。特に対照評価JSONは完全不変。原EV02 ZIPは再同梱しない。

## 検証
新Node1、JS構文3、旧Node回帰4の**8/8コマンドPASS**。GPKGジオメトリ妥当性・CRS・対照対応一致。Private ZIP `LIT-P3-R07-P6-001_v0.1_20261224_PRIVATE.zip` は**6,760,908 bytes**、SHA256 `53c2183f299a533680d972b00706260dc3cf5dc7d1ade5a2a575dc18a4c26eec`。Private Library `/LIT_R07_Private/Prototypes/` に保存・raw再取得SHA一致、ZIP CRC・内部152ファイルSHA一致。

## HOLD
Mac実ブラウザでのMapLibre描画・クリック・P5更新は未検収。P3〜P6を一括Viewer検収。正式Viewer更新・科学的承認・GH75ポリゴン・任意領域GIS・外部公開は別ゲート。本チャットの同期実装であり独立Work Agent実行ではない。

![R07-P6構成](P6_FLOW.svg)
