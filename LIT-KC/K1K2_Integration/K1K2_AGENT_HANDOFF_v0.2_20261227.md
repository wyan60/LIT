# K1/K2 統合設計検収パッケージ — Agent実行指示 v0.2
2026-12-27 / 承認待ち実行仕様 / 基準 Issue #56 / **準備済み・未実行**

## 0. 今回のAgentの責務と到達点
既存 K1/K2 Agent v0.1 および、追加で完了したK2四系列監査（単位・分母、時空間、O→C→R Formula、A04環境性上流）の成果を再利用し、**同じ既存36評価系列の統合Model MatrixとK1概念・関係契約の検収候補 v0.2** を作成する。新しい研究モデルの実装・原典の全面再計算ではない。資料の認証確度を分けた「研究責任者が承認/保留を判断できるパッケージ」を唯一の成果とする。研究責任者の採否判断はAgentが代行しない。

## 1. 実行時必須参照（最初に読み、必要範囲だけ取得）
- Master Catalog: `LIT_Master_Catalog/README.md`, `MANAGEMENT_POLICY.md`; `ASSET_REGISTER.csv`, `LOCATION_REGISTER.csv`, `DATASET_REGISTER.csv`, `REFERENCE_REGISTER.csv`, `SCRIPT_REGISTER.csv`, `RUN_REGISTER.csv`, `WORKFLOW_REGISTER.csv`, `COMPUTATIONAL_ASSET_REGISTER.csv`, `AUDIT_LOG.csv` の関連行。全台帳全件走査はしない。
- 旧委任設計：`LIT-KC/K1K2_Integration/K1K2_AGENT_HANDOFF_v0.1_20261227.md`。成果：`Agent_v0.1/`、補遺 `SEMANTIC_CONTEXT_ADDENDUM_v0.1.1.md`、既存36行 `K2_36_SERIES_MODEL_MATRIX.csv`。
- **4つの増分原本監査**：
  1. `K2_Source_Units_v0.1/K2_36_SOURCE_EVIDENCE_MATRIX.csv`（出力単位保存記録35/36。PR03_NonfacilityResidual最終結果HOLD）。
  2. `K2_Temporal_Spatial_v0.1/K2_36_TEMPORAL_SPATIAL_EVIDENCE.csv`（観測年、係数参照年、土地利用年、評価年、観測空間・適用空間）。
  3. `K2_Formula_OCR_v0.1/K2_36_FORMULA_OCR_CROSSWALK.csv`（36系列のO/C/R、実コード確認と取り込み経路の区別）。
  4. `K2_A04_Upstream_v0.1/A04_A05_TEN_SERIES_RECONCILIATION.csv`（A04実コード・10系列×14,551行=145,510照合PASS）。**(3)の「A04未検証」は過去版の状態**。該当10系列は(4)の増分証拠を参照し、旧監査記録は上書きしない。
- `LIT-KC/Design_16/TIER0_36_VARIANT_EVIDENCE_GATE_20261227.csv`、Issue #51〜#56。DM02のIC03–IC11/G01–G10、Design03の既存7提案表SQL、G2 Decision Record、G2-04の指標別目的変数方針。ES16, AE15, Z03, GH50を原義のまま保持。
- 原資料の実バイト確認が必要な場合だけ登録所在から既存Private Library ZIPを選択取得・SHA/CRC確認。既往検証済み結果は `REUSE` にし、同じ全行照合・GIS再実行を既定で繰り返さない。Mac原本など取得不可は `NOT_ACCESSED`、不存在と混同しない。

## 2. 既定の研究判断（変更・再提案してはならない）
- **現行LIT-ESのK1/K2にPlace–Program–Peopleは導入しない。** People/Program/participates_in/organizes/消費・需要行為は将来FEW Nexusで再検討する。過去v0.1の19概念候補に含まれていても今回の現行ES採用候補から除外し、旧候補は履歴として残す。これを「K1の欠落」問題とみなさない。
- 景観区分≠土地利用≠施設≠機能。観測空間と適用空間、面積と施設実利用、森林とGH施設農業、ストックとフロー、原単位と結果、観測年・土地利用年・係数年・評価年をそれぞれ明示する。
- 原単位/Formulaは固定値・景観別関数型候補・採用済みを分ける。**G2-04 の `NDVI ~ PC2 + PC5 + PC10` はNDVIを目的変数とする中間検証であり、EN01炭素密度の最終Formulaではない**。目的変数と説明変数・モデル族は指標別でよい。
- 既存36系列（A05 27＋A07/A08 9）、12指標、キー・原本値を維持。旧A05 392,877行の承認状態は未変更。旧PR01の2,622数値行は `ROW_TRACE_CANDIDATE`、歴史的 `ROW_VERIFIED=0`。旧36系列のValue/Rule/Run各欄=108欄HOLD。
- PR03露地・施設の二重控除禁止とK13-4残差、EN01 t-CストックとEN02 t-CO2/yearフロー、EN03 2015世帯・2023係数、EN04 primary MJ/year/electric kWh/year/電力由来CO2を混同しない。EC仮定貨幣単位を正式JPYとして承認しない。
- 新規GH50 ID16 PR01 34セルの技術レシート 34/34 PASS、16負試験PASS は**旧A05 Run認証とは別**。外部署名/actor認証、科学的係数採用、本番shadowはHOLD/NO-GO。
- 既存のKnowledge Core・原単位DB・A02/A03/A04/A05/A07/A08原本・Viewer、GitHub既往成果の上書きは禁止。K3関数推定、K4 UI実装、外部公開設定変更、既存正式データ承認は禁止。

## 3. Agent連続実行タスク（A〜F）
**A. 資産・原本照合の差分監査** — 原本台帳のasset_id、版、SHA、出典、対象系列、旧/新工程ゲートを対応。各入力に REUSE/UPDATE/NEW/HOLD と取得実体状態（BYTE_VERIFIED, SOURCE_REFERENCED, NOT_ACCESSED, UNRESOLVED）を付ける。K2の上流A04 10系列を他シリーズの参照のみと区別し、2026-12-27の最後の確認版を利用。
**B. K1の「現行ES限定」意味契約の統合** — `LandscapeClass, LandUse, SpatialUnit, Facility, Function, Observation, Indicator, Value, Rule, Formula, Parameter, ExecutionRun, Result, Evidence, Claim, Decision` など必要な概念を**既存ID/既存辞書に対応させる**。新規概念と関係は proposed と明記。Program/Peopleは将来Nexusの参照資料に分離。既存Design03 7テーブルの実DDLと照らし、SQL/JSONの既存正本・候補対応表を作成。意味論の採否を勝手に確定しない。
**C. K2 36系列モデル行を一表に統合** — 主キー `(indicator_id,metric_key)` の36行を前工程の原本から維持。`source_group,provenance_level,target_variable,target_role,measurement_unit,result_unit,denominator,aggregation,observation_spatial_unit,application_spatial_unit,landuse_year,observation_year,coefficient_reference_year,evaluation_year,formula_source,formula_proof_level,value_id,rule_id,run_id,original_status,scientific_status,evidence_ref,unresolved_reason` を**原本根拠付き**で表にする。既存表から衝突する年/単位/適用領域は自動統合せず `CONFLICT_REVIEW` と根拠併記。未確認は `UNRESOLVED`、NullはNullのまま。Formula O→C→Rの各段階と証拠レベルを維持する。
**D. A04増分の統合** — EN01、EN02_NID/legacy、EN04_primary/electric_Q1/median/Q3、EN04_CO2の計10系列について、既存A04原本・セル算術・保存145,510行PASSに基づく `A04_UPSTREAM_CODE_AND_STORED_RESULT_VERIFIED` の経路を、旧 `A05_IMPORT_ONLY` の**監査時点を保持して**最新モデルへ併記。EN04_CO2全NULL保持。A04のK18u独立元原典と科学的採用HOLD。旧K14参照と新A04診断を別枝に保持。
**E. 3経路ウォークスルーと独立検査** — EC01_mean（単位仮定）、PR01_Forest2024（原単位・Ruleスナップショット・旧Run HOLD）、EN01（A04+G2用途別判断）について各O→C→R→Evidence→Decision経路を可視化。構造試験最低：12指標36キー一意、27+9ソース数、35/36単位のHOLD保存、A04 10系列の時点更新、NULL非ゼロ化、対象/時点/分母の不正自動変換拒否、価格仮定の正式承認拒否、旧Run後付け拒否、G2-04モデル意味保持、PPP非導入、K3/K4 non-deployment。**試験は件数と例外を記録し、実施前にPASSと書かない。**
**F. 検収用パッケージ・正式保存** — `K1_ES_CONCEPT_RELATION_REVIEW.csv`、`K2_36_SERIES_INTEGRATED_MATRIX.csv`、`SOURCE_AND_EVIDENCE_DELTA.csv`、`MODEL_WALKTHROUGHS_EC_PR_EN.md`、`OPEN_DECISIONS.csv`（人間の採否待ちを分類）、`VALIDATION_RESULTS.csv`、図版SVGと図版入り `TECHNICAL_REPORT_JA.html`、詳細Markdown・閲覧PDF、原本リファレンス/SHA一覧、検証コード、`PACKAGE_MANIFEST.json`、`SHA256SUMS.txt`、新規ZIP。図版・文字化け・リンク・数値右寄せ・列幅を検査。既存原本 ZIP/行別機密データは公開成果に同梱しない。
  - 正式公開可能成果：`wyan60/LIT/LIT-KC/K1K2_Integration/Consolidation_v0.2/` 下の新規ファイル。非公開詳細は既存Google Drive `GeoAI Platform/C_series/LIT開発` の正確な保存先確認後、別版。保存先から再取得・byte SHA/CRC・GitHub回読、Master Catalog ASSET/LOCATION/AUDIT/関係するSCRIPT/RUN/WORKFLOWを**追加または別版更新**。Issue #56へ結果・HOLD・成果物URLを追記。

## 4. 検収条件・成果の判定階層
1. **原本・統合処理の技術検収**：キー36/36、各フィールド出典とconfidence、旧/新Formula証拠を一意に追える、例外と衝突が明示、試験ログとハッシュ・再取得が揃う。
2. **研究責任者の意味論検収（承認待ち）**：K1の採用/保留概念とエッジ、K2のモデル記述・適用対象の妥当性、用途別の解釈、未解決例外。AgentのPASSから自動承認しない。
3. **科学的採否（G2別ゲート）**：原単位・式・精度・外部真値・関数の採用は別判断。今回移行しない。
4. **実装・本番**：KC正本/DBマイグレーション、K3/K4、正式shadow、公開設定の変更は全部NO-GO。

## 5. 停止条件
AgentはA〜Fを可能な範囲で連続実行する（途中HOLDの残存を理由に証拠集約を止めない）。原本が未アクセスならREASON・探索範囲を明記し、その原本に依存する判定だけHOLD。検証成果・保存実体・ハッシュ・カタログ回読が揃った時点で、**研究責任者のK1/K2統合設計検収ゲートに停止**。K3/K4・別用途拡張・DB書込みへ自律進行しない。単なる文書登録はAgent実行/成果完成ではない。

## 実行状態
**HANDOFF_READY / EXECUTION_NOT_STARTED**。本ファイルは委任可能な実行指示であり、ユーザーの次の明示的な「実行」指示を待つ。
