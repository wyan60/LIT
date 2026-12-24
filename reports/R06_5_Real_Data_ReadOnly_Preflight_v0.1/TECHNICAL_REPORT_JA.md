# R06-5 実データ接続の読取専用事前検証 v0.1
2026-12-24 JST｜**CATALOG_JOIN_PASS / PRIVATE_ORIGINAL_ACCESS_HOLD / NO_REAL_COMPUTATION / DIRECTOR_GATE**

## 判断の経緯
研究責任者はR06-4合成データ40/40、増分・全量結果一致、独立再現SHA一致、実A05/GIS未検証を確認した後「はい、進めましょう」と指示。R06-4の**合成技術検収だけ**を了承として記録し、次の小工程R06-5は**実データ接続のpreflight（読取専用・再計算なし）**に限定した。R06-4の結果を実データ検証PASSに昇格しない。

## 元資料・チェック
- Master Catalog `README.md` / `MANAGEMENT_POLICY.md`、`STAGE_REGISTER.csv`を回読。
- GitHub実台帳 `LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv`、`maintenance/ES-M02_DM01_result_catalog_v2.0/METRIC_CATALOG.csv`、R06-0のA05 27行lineageマトリクス、A05 `RUN_MANIFEST.json`を選択回読。
- **原単位45レコード・value_id固有45**を検査。DM01 `metric_key` **36レコード**、うち旧A05 **27**・後続A07/A08 **9**をキーで区分。
- 36件を出典stage別に整理：A01/A02=5、A03=8、A03-correction=1、A04=13、A07=2、A08=7。これは**現在のMETRIC_CATALOGのorigin_stage値**による分類で、R06-0が旧A05 27件を6上流群へ分類した表と集計単位が異なる。
- 36行すべて`scientific_approval=NOT_APPROVED`の旧記録を維持し、未確認`value_id/rule_id/run_id`を`UNVERIFIED`と表示。原台帳の`selection`（CURRENT_DIAGNOSTIC、REFERENCE、SENSITIVITY、HOLD、SUPERSEDED_LEGACY、AUXILIARY）を保持し、選択済みを学術承認に変換しない。
- A05 Manifestが示す既往成果：12指標、27変種、392877評価行、105既往技術チェック、Z03=32、GH50 polygon=7255、GH75=7264。**今回はこれらのRunを再実行・数値突合していない**。

## Private実体の取得可否
Private Libraryの該当既知フォルダ`/LIT_R03_Private/`、`/LIT_R05_Private/`、`/LIT_ES_SOURCE_DATA/`を選択的に調査。R03派生Viewer ZIP `LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip` のLibraryエントリは確認できた。一方、A05元16,727,397 byteの`ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`とMac固有の`lit_coefficient_registry_v02.sqlite`は、**今回直接材料化・原バイトSHA検証できていない**。歴史記録にあるA05原ZIP SHA `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f` は旧実測の参照値であり、今回の実体照合PASSではない。**アクセス未確認を「ファイル不存在」と断定しない**。

## R06-4の受入判断
R06-4の**合成fixtureの依存グラフ、dirty-set増分再計算、fullとの一致、独立SHA replay**は研究責任者の指示に基づく限定技術ACCEPT。これを実A05/係数DB/実GIS演算・権限認証まで拡張しない。

## R06-5の安全ゲート
| 条件 | 現在の判定 | 次に必要な証拠 |
|---|---|---|
| 36 metricのsource archive/member/selectorの索引 | PASS（台帳記録） | 実体メンバー検証 |
| 45 baseline value_id/係数ID登録 | PASS（GitHub台帳） | Mac元SQLiteの読取専用突合 |
| 旧A05 27と後続9の区別 | PASS | 版・シナリオ別Run保持 |
| A05行→実使用value/rule/run | HOLD | 元計算・出力行の明示的追跡 |
| Private A05原ZIP SHA現物 | HOLD | 実Archiveのdirect SHA/CRC |
| 入力データ出典・権限・独立SHA | HOLD | trusted resolver と許諾/原本 |
| 実データの計算Runner動作 | NOT_STARTED | 別工程検収 |
| 正式係数・科学的採用 | NOT_APPROVED | 研究責任者判断 |

## 結論・引継ぎ
**R06-5_CATALOG_STRUCTURE_PASS__PRIVATE_A05_AND_DB_ACCESS_HOLD__NO_REAL_RUN__DIRECTOR_GATE**。

保存した`METRIC_CONNECTION_GATE_36.csv`と`SOURCE_CHECKS.json`はGitHub台帳メタデータから再構成した読取専用索引であり、個々の価格・活動量・A05計算値を含まない。旧GIS、A05、係数SQLite、Viewer、既存Runは変更していない。次の工程で必要なのは、まず既存Mac/Private原本を**非破壊に実体取得しSHA/スキーマ/許諾を照合すること**であり、いきなり再計算を始めない。

![Real data read-only readiness](REAL_DATA_GATE.svg)
