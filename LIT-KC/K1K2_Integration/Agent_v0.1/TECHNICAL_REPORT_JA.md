# LIT K1–K2 統合設計 Agent 実行報告 v0.1
2026-12-27｜研究責任者ゲート｜実装・科学的採否は未承認

## 結論
**既存指標・系列の原本横断照合はPASS（12指標・36系列・キー重複0）。** L2 Knowledge CoreとComputation Coreの横断意味契約は提案版。原本で根拠を確認できなかった時空間・出力単位・Formula・Program定義は `UNRESOLVED` / `HOLD`。正式SQLite/原単位DB/Viewerの変更なし。

## 1. 入力原本
- `ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip` 内 `workflow/inputs/indicators_snapshot.csv` と `LIT_ES_MASTER_CATALOG_20261221.zip` の `INDICATOR_CATALOG.csv` の12レコードの値一致（表現バイトSHAは相違、改行/BOM等の形式差）。
- `TIER0_36_VARIANT_EVIDENCE_GATE.csv`（Google Drive 36系列原本）を読み取り専用で取得し36件・12指標・A05 27＋A07/A08 9を確認。既存行別Value/Rule/Runの108欄すべてHOLD。
- GitHubのDM02契約IC03–IC11とG01–G10、G2-04指標別目的変数方針を直接回読。
- Design03/T7の**詳細DDLおよびPlace–Program–Peopleの原研究定義は今回原本未確認**。候補クラスの見かけ上の一致を実装済みGraphに読み替えない。

## 2. K1意味構造：確認と保留
19候補クラス（Place, SpatialUnit, LandscapeClass, LandUse, Facility, Program, People, Observation, Indicator, Value, Rule, Formula, Parameter, ExecutionRun, Result, Claim, Hypothesis, Evidence, Decision）の既存語彙への対応を作成。これはクラスの科学的な採用でも新しいDB schemaでもない。対応関係11候補は意味属性・空間/時間/根拠を要求する。景観≠土地利用≠施設≠機能、Program≠施設という非同一性を維持。

## 3. K2 12指標・36評価系列
`K2_36_SERIES_MODEL_MATRIX.csv` は全36行の正本metric_key、indicator_id、原単位COEFFICIENTのunit/denominatorを原本から保持。**原単位単位と結果のunitを混同しない**。観測空間単位、個別系列の年次、実使用Formulaなど原本未特定項目を `UNRESOLVED`。目的変数はG2-04に従う設計候補であって測定・科学的採用済みの値ではない。

**G2-04の特別な境界**：`NDVI ~ PC2 + PC5 + PC10` の従属変数はNDVI（中間観測）、EN01炭素密度ではない。EC01地価候補はJPY/m²。観測年／土地利用年／評価年、統計観測単位と適用単位の区別を必須とする。

## 4. 3つの指標横断説明経路
- **EC-01 / EC01_mean**：Land price proxy coefficient catalog verified; physical price surface & model target proposed; observation/current year unresolved。**境界**：Original result-level rule/run HOLD。
- **PR-01 / PR01_Forest2024**：A02 baseline Value + ES-K12 Rule snapshot + A03 2622 numeric source mapping already separately audited。**境界**：Current K1K2 matrix does not promote old row attestation。
- **EN-01 / EN01**：K14 vs A04 shared-coefficient carbon stock consistency recorded under purpose-scoped G2 decision。**境界**：NDVI model is not directly carbon density; science scope limited。

## 5. 自動検査・検収
構造的根拠確認13項目 PASS。科学的な関数形の正当性、個別系列の時空間適用、旧36系列のROW_VERIFIEDは新たにPASSとしない。表の状態を正式Value/Rule/Runに自動昇格させない。Agentの作業は資料整理・初期構造提案・単純整合検査まで。

## 6. 研究責任者に残す判断
1. Place–Program–Peopleの原論文/定義に基づくProgram・Placeと施設/人との対応。
2. 既存Design03/T7のテーブル/列・Knowledge Core実体へ候補Graphをどの程度対応させるか。
3. EC/PR/ENそれぞれの目的変数と、12指標36系列の結果単位、分母、時点、観測/適用空間。
4. 科学的なFunction Familyの候補・G2独立検証・承認状態。
5. K3・K4に渡すインターフェースの契約と実装開始承認。

## 7. 管理・版・禁止事項
入力原本と旧A05、Knowledge Core、原単位DB、Viewerは無変更。出典・版・実SHA照合と本稿で作成した提案は別のもの。成果は独立の`LIT-KC-K1K2-INTEGRATED-001` v0.1として保存・登録・回読する。**設計資料は研究者承認までPROPOSED/HOLD**。
