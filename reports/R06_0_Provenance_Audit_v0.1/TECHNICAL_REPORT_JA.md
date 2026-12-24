# R06-0 計算資産・原単位・Run系譜の読取専用監査 v0.1
2026-12-24 JST｜**構造・所在の選択監査完了／A05結果行の係数系譜HOLD／研究責任者検収待ち**

## 目的と監査境界
R06「シナリオ・係数変更と計算」の前段R06-0のみを実施。Master CatalogのREADME/管理規程とR05-A1 v0.3、ES-K19 closeout、ES専門台帳、A03/A04/A05/A07/A08の実config・RUN_MANIFEST、MasterのScript/Run/Computation台帳を選択的に確認した。**元DB、GIS、既存係数、計算結果、Viewerを変更しない**。上流演算の再実行なし。

## 1. R06入力の実在と区分
- LIT-ES指標：**12**、原単位baseline登録：**45**（この監査のCSVで45の一意value_idを再確認）、K18u研究候補**249**（既存専門台帳の登録事実を引継ぎ）、地域移転プロファイル**12**。
- K19既存Mac監査：45/45 value-rule、312/312 lineage、元資料23/23 SHA、算術41 MATCH／1 MISMATCH／3 BLOCKED。**今回Mac実DBを直接再実行した結果ではない**。家庭CO₂の`RULE-EN-HOUSEHOLD-K14-V01` 1件MISMATCH、施設農業`RULE-PR-GH-K15-FOOTPRINT-V01` 3件BLOCKEDは解消していない。
- Master台帳：A02/A03/A04/A05/A07/A08に対応する登録**Script32／Run32／Computation19**件を選択確認。台帳の存在は実入力の再実行・科学的承認ではない。
- A05基準結果：**12指標・27変種**。A05統合のRun Manifestに**392,877評価行・105技術チェック**の既往記録がある。今回その実評価ZIPの原バイト取得／再実行は行っていない。
- DM01最新結果索引：**36 metric_key**（A05元27＋A07/A08後続9）。A07/A08をA05の歴史Baselineへ無断で置換しない。

## 2. A05の27変種の系譜照合
| 上流群 | 変種数 | 記録された計算関係 | 明示的な未確定要素 |
|---|---:|---|---|
| A02 | 5 | Price proxy; EC02 hypothetical 3/5/7% | Raw price unit/rights not approved |
| A03 | 8 | PR01/02/04/05/06 historical production | A05 applied IDs missing; PR03 older result superseded |
| PR03 v0.1.1 | 1 | Corrected PR03_FieldLegacy | Non-facility residual / municipality scope HOLD; nonadditive |
| A04 | 3 | EN01, EN02_NID and legacy | EN02 sign preserved; model bounds and coefficients unapproved |
| K14 | 3 | Historic EN01_K14, EN02_K14, EN03 | EN03 K19 household arithmetic MISMATCH; spatial year gap |
| A04/K18u | 7 | EN04 Q1/median/Q3 primary & electricity, full fuel CO2 HOLD | No approved baseline EN04; non-electric CO2 missing |

[個別27行の系譜マトリクス](A05_27_LINEAGE_MATRIX.csv)では、指標・metric_key・上流工程・A03設定の候補value_id・Run Manifest所在・最終結果のlineage状態を分離した。A03の**9シナリオ15参照IDは登録45値内に全て存在**する。ただし上流configに存在するIDと**A05最終結果で実際に用いたID**は同義ではない。最終A05結果行の`value_id/rule_id/run_id` は**27/27件とも未保存／未立証**、したがって正式なBaseline再計算一致を宣言しない。

## 3. 計算Run・保存来歴
A03は9シナリオ、A04は環境3系統/K18u7候補、A05はA02/A03/PR03訂正版/A04等を統合した。A05 configは旧PR03を除外してv0.1.1へ置換。A07はPR05/06の2015地域別更新候補、A08はEN03人口世帯配分とEN04電力由来CO₂を別系列で作成した。既存A05出力は保持し、新候補への自動切替はしていない。

**既存台帳中のRun IDやCode SHAは発見可能**である一方、結果値の各行から`run_id→method→value_id/rule_id`へ直接たどれる保証はない。R06-1において推定埋戻しを禁ずる。

## 4. R06-1着手前のゲート提案
1. ScenarioOverrideは**正式DBとは別保存**し、`baseline_result_ref`, `metric_key`, `coefficient_id`, `candidate_value_id`（存在すれば）、`quantity_kind`, 単位、分母、年次、地域、用途、`status`, `warnings`, `source_refs`, `method_ref`, `run_ref`を保存する。
2. `original_baseline_run_id` 等が不明なら**NULL/UNVERIFIEDを明示**。AIによる推測補完を行わない。旧結果は読取専用の比較参照とし、厳密Baseline再現の対象を分離。
3. Hard gate：次元・分母・秘匿・権利・stock/flow不当混合・NULLの0化を禁止。Soft gate：地域・時点・標本代表性は警告と条件付き研究利用を判断する。
4. 初期Pilot候補はEN03、EN04、PR03。ただし**初期モデルの採否は別検収**。EN03 K19算術MISMATCH、EN04非電力CO₂欠損、PR03施設分離残差HOLDを維持。
5. 新Runはコード・設定・入力fingerprint・方法・出力SHAと差分対象を事前／事後記録。現行A05と別命名・別保存にする。

## 5. 検証の水準・制限
- **PASS**：GitHub原CSVとconfig/台帳を選択取得した構造チェック、45 unique IDs、A03 9シナリオ15値ID照合、A05 27変種の工程分類（5+8+1+3+3+7）、DM01 36変種、Script/Run/Computation登録所在の選択照合。
- **REUSE（過去の検証記録）**：K19の312リンク・41/1/3算術、A05 ZIP SHA／105既往チェック。今工程で原実体・Mac DBを新規再計算／独立SHA回読していない。
- **HOLD**：A05最終27行の適用value_id/rule_id/run_id、独立Baseline数値再現、EN03 K19不一致、GH3原単位、PR03残差、EN04全燃料、科学的採用・公開権限。
- **NOT_STARTED**：R06-1 ScenarioOverride実装、R06-2計算Runner、Viewerのon-the-fly更新。

## 6. 提出・保全
[構造検証記録](SOURCE_CHECKS.json)／[27変種系譜CSV](A05_27_LINEAGE_MATRIX.csv)／[上流6群台帳](UPSTREAM_STAGE_REGISTER.csv)。この報告のMarkdown・図版入りHTML・原図SVGはGitHub公開可能なメタデータのみ。Private GIS・原単位DBや個別計算結果を公開しない。元コード、台帳、原計算、Viewer不変更。

**R06-0_SOURCE_LINEAGE_STRUCTURAL_PASS__FINAL_ROW_LINK_HOLD__DIRECTOR_GATE**。研究責任者の明示的ACCEPTまでR06-1に進まない。

![系譜ゲート](R06_0_LINEAGE_GATE.svg)
