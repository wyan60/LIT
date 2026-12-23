# LIT Phase3-6 P6-03 Knowledge Graph 最小構造・接続設計 v0.1
2026-12-23｜設計草案｜実DB・ブラウザ試験未実施

## 1 目的と原則
P6-02 Agentic Coefficient Intelligence（原単位ごとのMissionと共通Agent）をKnowledge Coreに接続し、Data Core・Computation・Tool Layer・Viewerの関係を説明・検索・追跡可能にする。DM02既決の地図・図表・知識グラフ・解釈・根拠履歴の5連動表現と共通研究Contextを尊重。Graphは正本DBを置換しない。既存SQLite・CSV・GIS・run manifestを参照する軽量な関係層から開始。RDF/OWL/Graph DB導入は必須としない。

## 2 適用関係の区別
- Semantic relation：「意味的に関係する」。例 EN-03 measures residential CO2 emissions。
- Evidence relation：「出典・検証が支持する／反証する」。例 source_observation supported_by source_artifact。
- Operational relation：「計算に採用してよい」。例 value applicable_to scope はP6-02 gateにより別判断。
- Proposed relation：「AIの未承認候補」。必ず提案状態、出典、信頼度の根拠、人間判断ステータスを保存。
これらを単一の「関係あり」edgeへ潰さず、状態/版/適用条件付きの型付きEdgeとして扱う。未確認はNULL/unknown、無関係や数値ゼロと混同しない。

## 3 最小Nodeと参照対象
| Node type | 既存ID/参照例 | 主な役割 |
|---|---|---|
| Place/SpatialUnit | site, Z03, 10m, 125m、建物 | 範囲、時点、CRS、空間版 |
| Landscape/LandUseConcept | 16景観型、H27土地利用 | 意味辞書・分類対応（候補/承認を区別） |
| Resource/Activity/Facility | energy, household, open-field farming, GH等 | ES・将来Nexusの分析対象 |
| Indicator | EN-03, EN-04, PR-03 | 評価の対象、分母、unit |
| CoefficientDefinition | EN-HOUSEHOLD等、PR-FIELD | 数値とは独立した意味・Mission |
| CoefficientValue | baseline value_id / K18u candidate ID | 原典値・推定値、実数値は専門台帳へ |
| Method/Rule | rule_id / method_id提案 | 適用条件、評価式、境界 |
| Evidence/Claim | source_id, observation_id, claim_id | 原典と解釈、対立する仮説 |
| Computation/Run/Result | computation_id, run_id | 実装・実行・検証値 |
| Decision/Scenario | decision_id, scenario_id, CoefficientSet | 用途別承認、条件付き利用、override |
| Tool | LIT-TOOL-ES-M02-001 | 個別実行、成果登録 |
IDの存在しない新規型は段階的に安定IDを付ける。existing IDを変更せず、名前空間を明示。特にK18u candidate_idと標準coefficient_idは直接同一視しない。

## 4 Edgeの最小語彙（すべて版・状態・条件付き）
| Edge | 意味・注意 |
|---|---|
| denotes / classifies | 主題や景観の意味（分類候補は未承認） |
| located_in / overlaps | 地物/地域と空間関係。実際のCrosswalk計算に依拠 |
| measures / uses_denominator | Indicator・係数と物理量・分母 |
| has_mission / intended_for | 原単位が何を評価するか |
| requires / depends_on | Method・Coefficient・Data・Runの依存 |
| supported_by / contested_by | 主張と根拠／反証・競合 |
| derived_from / produced_by / validated_by | データ・係数・計算の来歴 |
| candidate_for / corresponds_to | 異なるスキーマ・分類の候補対応。自動joinを禁止 |
| applicable_to / transferable_to | P6-02で条件・範囲・人間判断を付与する。KG単体のedgeでは承認にならない |
| approved_by / held_by / overridden_in | 用途別Decisionとscenarioに接続 |
| supplies / consumes / converts_to / affects | 将来Nexusでの施設・活動・資源フロー。物理収支と整合チェックが必要 |
Edge最小フィールド: edge_id, subject_ref, predicate, object_ref, scope, evidence_refs, claim_state, approval_decision_ref, valid_time, recorded_time, version, provenance, access。事実や係数をedge本文へ複製しない。

## 5 Mission-aware retrieval
問い（Context）→指標・概念解決→必要なCoefficient Mission→候補値・条件・原典→差異分析（時間、地域、空間support、定義、境界、分母）→P6-02 gate→適用可能/探索/条件付き/HOLDと理由→Method/Runで計算→グラフ・地図・図表・説明・履歴へ返す。
AI Coordinatorは探索・差異説明・代替提案を担当。Python/SQLの決定的検査は単位・型・許諾・欠測を扱う。承認済み関係の自動作成、未承認値の正式昇格は許さない。

## 6 時空間・原典の不整合はNode/Edge属性として保持
- 2015年世帯数と2023年係数：差を説明し exploratory/conditionalで比較可能。正式利用には範囲内Decisionが必要。
- 全国原単位と藤沢市：regional transfer candidateを別Method/Decisionで管理。地域一致と誤認させない。
- 125m人口・世帯の原資料は存在するが共通GIS派生層未作成HOLD。グラフに「available source」と「validated derived dataset」を別Nodeで登録し、計算に自動投入しない。
- K18u建物電力係数と全燃料CO2は評価境界が異なる。単位変換だけで同一視せず、対応を明示。
- 施設農業GHの屋根面積・作付面積・H27露地畑は同じ分母でない。PR03表示名「露地畑作」、既存内部ID保持。
- 競合原典はcontested_byを保持し、AIが勝手に単一真値を選ばない。

## 7 Viewerとの同期（DM02）
ResearchContext候補: {site_id,selected_feature_ref,selection_kind,spatial_unit_ref,crs,observation_year,dataset_version,landscape_version,indicator_id,coefficient_set_ref,scenario_id,run_id,question,visible_evidence_state}。
地図は実空間位置が確認できるノードだけをハイライト。概念node選択を自動的に座標へ変換しない。Viewerは対象Contextに関する部分グラフを描画し、Knowledge Coreが版付き正本edgeを保持。選択の変更は5つの表現を同時に同期するが、表示するのは必要なものだけ。

## 8 Pilot設計（実装前の2つの実証）
Pilot K1：EN03 2015/2020の125m世帯原資料、既存小地域・係数、参考年度差をつなぐ。source_existsとdata_readyを分け、未承認数値への置換を禁止。2015世帯×2023係数を診断する場合も年次差注記を伝播。
Pilot K2：EN04 DECC K18u候補（用途・床面積規模・電力/一次エネルギー）を既存EN04と比較。候補間の適合条件・標本数・不確実性を並列表示し、全燃料CO2への自動変換を禁止。
追加Pilot K3：PR03/04の露地・施設農業二重計上を防ぐ検査。Nexus技術台帳に展開する前の関係検証。
DM02既存Pilot A-D、class_indicator_candidate 1,275件は既存未承認候補のまま扱い、代表レコードだけ選択試験。新規1,275承認関係を作らない。

## 9 受入試験提案
P6-K01既存ID/Versionを維持し必要分のみグラフ取得。
P6-K02 node/edgeから原典・人間判断・run・データ・係数へ双方向lineage。
P6-K03意味edgeと用途承認edgeが分離され、未承認候補の自動採用を禁止。
P6-K04異年次・異空間の比較を探索的に許容し差分と不確実性を継承。
P6-K05 hard gate違反（次元/秘匿/権利）を該当計算のみ停止、他を継続。
P6-K06 K18u候補IDが旧基準値のIDと混同されない。
P6-K07 5連動表現を同一Contextで同期、概念nodeを無根拠に地図化しない。
P6-K08 125m原資料存在と派生Data Core未完成を別状態で返す。
P6-K09 施設・活動・資源フローを拡張できるが数値保存則はComputation側で検算。
P6-K10 合格の根拠、検索件数、所要時間、AI提案と人間判断をログ化。

## 10 開発方針・未決
Phase1：SQLite既存辞書＋CSV参照からread-only node/edge viewを作る。独立Graph DBや常駐Agentを導入しない。
Phase2：Pilot K1/K2/K3で有用性、柔軟性、探索効率、誤採用防止を測る。提案edgeはレビューゲートへ。
Phase3：Nexus Facility/Technology/Resource/FlowとStock/Nexus/Flow Matrixへ拡張。
未決：edgeの物理実装、適用判定結果のキャッシュ、公開版の証拠粒度、contextのUIイベント仕様。既存Mac SQLiteの実体回読・実ブラウザ接続は未実施。
今回の新規作業は設計文書・概念図作成のみ。既存GIS、係数、DB、run、研究結果の更新なし。

## 11 参照
- LIT_Master_Catalog/DM02_Linked_Representation_v0.1/DESIGN_DECISION_JA.md
- LIT_Master_Catalog/DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/TECHNICAL_REPORT_JA.md
- specifications/LIT_Cross_Phase_Specification_v0.7.md
- specifications/LIT_Phase3_P6-02_Coefficient_Governance_v0.2/DESIGN_JA.md
- specifications/LIT_Phase3_P6-01_Common_Contract_v0.2.md
- LIT_Phase3_ES/evidence_catalog/README.md
