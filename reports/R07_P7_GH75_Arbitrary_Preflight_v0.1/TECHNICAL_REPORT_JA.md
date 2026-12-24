# R07-P7 v0.1 GH75・任意領域の既存資産再利用監査
2026-12-24 JST｜**A02/A05/EV02原本を直接取得、33/33項目PASS。GUI/任意領域計算/科学的承認HOLD**

## 入力（全てREUSE、上流再計算なし）
- A02評価基盤 Private ZIP 3,470,489 bytes SHA256 `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9`
- A05統合評価 Private ZIP 16,727,397 bytes SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`
- EV02同型内対照 Private ZIP 5,437,018 bytes SHA256 `93e3b52248f4899371427d070dbf5dcd0d70bede8e031f24e77fbe8e90c25e51`
各ZIPのCRC PASS。非公開原本・実評価値・幾何は新ZIPに再収録しない。

## 現物確認
A02 `homogeneous_polygons_candidates_PRIVATE.gpkg`はEPSG:32654、`gh50` 7,255件、`gh75` 7,264件。両系列の全14,519ポリゴンについてEV02 `POLYGON_PROFILES_PRIVATE.csv`とA05 `evaluation_units_PRIVATE.csv`の`series + unit_id`を照合し、ID・景観型・cells・area_m2の不一致は**0**。各系列のセル総数は167,245、面積16,724,500m²。EV02の分布は各256行、合計512行。

## 工程判断
- **REUSE:** GH75の7,264ポリゴン幾何・評価プロフィール・型内分布。GH75形状の新生成や既存指標再計算は不要。
- **NEW/HOLD:** EV02で選定済みHigh/Low 18組・36側事例はGH50のみ。GH75の対照事例選定を新たな検証計画で行う必要がある。GH50の選定を自動移植しない。
- **HOLD:** 任意領域を描いた際の新しい値の計算。空間交差、分母、被覆量、NULL、異なる単位、stock/flow、原単位・Run系譜を処理する独立契約が必要。既存ポリゴン値の平均だけで代用しない。

## 証拠と保全
系列別14項目×2＋共通5項目の**33/33機械試験PASS**、元ZIPのCRC・SHAを記録。成果ZIP `LIT-P3-R07-P7-001_v0.1_20261224_PRIVATE.zip`（7,678 bytes、SHA256 `f1b0b2e7eabe88533c011b61c7b87f73dc353ba7d24071ac1cc00710cec6fdb3`）をPrivate Library `/LIT_R07_Private/Prototypes/`に保存・再取得。ZIP CRC・8登録ファイルSHA一致。公開値は集計数と方法のみ。独立Work Agentではなくこのチャットの同期実行。

## 未完了ゲート
R07-P3/P5/P6のMac一括実機検収、GH75 Viewer新規表示、GH75対照候補選定、任意領域GIS計算、科学的承認、正式Viewer統合と公開は**HOLD**。

![GH75再利用と任意領域評価の境界](P7_REUSE_BOUNDARY.svg)
