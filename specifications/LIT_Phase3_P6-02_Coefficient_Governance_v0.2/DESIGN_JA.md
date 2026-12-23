# P6-02 v0.2 — Agentic Coefficient Intelligence 設計方針
2026-12-23｜ユーザー合意を反映した設計草案。実装・科学的承認は未実施。

## 設計の核心
原単位を「定義・数値の保管」から「Mission・根拠・適用条件・不確実性・改善方針をもつ知的資産」に拡張する。AIは探索・解読・比較・地域移転提案・検証計画・不整合解消案を支援し、人間は正式承認・採用範囲・重要な仮定を判断する。原単位ごとに常駐LLM Agentは設置せず、共通Coordinator/Source/Alignment/Quality Agentが必要時に契約に沿って働く。

## 1 過度に厳格な停止を避ける運用原則
- 原単位の年次、空間尺度、対象母集団、ソース、分母、境界は一致しないことが一般的である。厳密一致だけを許す設計にしない。
- 不整合を「不適合」「補正可能」「代替可能」「不確実性付き利用可能」に分類し、理由と影響を記録する。
- **禁止すべきもの**：単位次元不一致のままの演算、秘匿値を0に置換、stockとflowの無断加算、非公開原典の無許諾公開、未承認候補の正式値への自動昇格、元DBの非破壊原則違反。
- **許容し得るもの**：年次が異なる係数の診断利用、県/全国平均の地域代理利用、既存値と異なる候補の並列比較、条件付き推計、Scenario override、感度分析。いずれも状態・方法・適用範囲・不確実性を表示する。
- 権利・計算の次元整合・欠測保護はhard gate。代表性、時点差、精度、地域差は原則soft gateとして推奨・警告・条件付き利用を判断。ただし正式用途の科学的条件は用途別承認で強化可能。

## 2 運用モード（停止一択にしない）
| Mode | 典型的な条件 | 利用方針 |
|---|---|---|
| REFERENCE | 原典値の閲覧・比較 | 定義・年・地域・出典を保持。計算には未投入 |
| EXPLORATORY | 未審査・代理・研究候補を仮説として比較 | 明示的選択なら診断計算を許し、警告・根拠・仮定を結果へ継承 |
| CONDITIONAL | 補正方法・移転根拠・利用範囲が検証された条件付き計算 | 対象Context限定、条件と不確実性を表示 |
| APPROVED_FOR_SCOPE | 人間が指定したモデル・地域・期間・目的で採用 | 承認範囲に限り正式利用 |
| HOLD | 法的権利、次元整合、出所不明、欠測処理、重大な科学上の禁則に抵触 | 該当演算のみ停止、他の処理は継続 |
運用モードは原単位の由来・技術検証・科学承認・公開権限の各状態軸と別に保持する。CONDITIONALは正式承認と同義ではない。

## 3 Agentic Coefficientオブジェクト
| Block | フィールド候補 |
|---|---|
| Identity & Mission | coefficient_id, version, measurement_concept, mission, intended_models |
| Semantics | quantity_kind, dimensional_unit, denominator, boundary, classification, population_universe |
| Context | reference_year, region, spatial_support, technology, facility/activity/resource, valid_conditions |
| Evidence | source_ids, observation_ids, method_refs, evidence_status, competing_sources |
| Reliability | quality, n, spread/distribution_if_supported, uncertainty_method, known_bias |
| Adaptation | temporal_adjustment_options, spatial_transfer_options, proxy_options, forbidden_transformations |
| Dependencies | other_coefficient_refs, data_refs, method/run refs |
| Governance | verification_events, human_decision_refs, publication_state, revision_history |
| Actions | search, explain, compare, diagnose, propose_adjustment, flag_review; no auto_approve |
既存45登録値・249 K18u候補のIDは維持。v0.2で各値に全項目を必須入力させず、必須最小項目＋必要に応じた拡張とする。欠落は欠落として表示する。

## 4 AI協調の役割
1. Coordinator: 問い・地域・年・用途を受け、必要な原単位とリスクを特定。
2. Source Agent: 既存原典・登録値・外部資料から根拠付き候補を探す。架空の値を生成しない。
3. Alignment Agent: 年代、空間尺度、母集団、用途、計算境界、単位の差を構造的に記述し、変換・移転案を提示。
4. Quality Agent: 対立する原典・サンプル・不確実性・データ欠損を検査。自動の「最高値選択」はしない。
5. Human reviewer: 科学的採否、利用目的、仮定、公開・正式化を決定。
AI出力は提案/説明。決定的な数値演算と検算はPython/SQLで再現可能に行う。

## 5 Nexusへの拡張
評価指標に従属するIDのみに依拠しない。共通CoefficientDefinitionを需要、生産、技術性能、資源変換、環境負荷、空間占有・機能影響、経済に分類。Facility / Technology / Actor / Activity / Resource / Flow / Placeとの関係をKnowledge Coreでリンクする。同じ原単位をESとFEW Nexusで再利用可能にするが、モデルごとの境界と利用承認を分離する。Stock/Nexus/Flow Matrixは原単位レジストリの複製ではない。

## 6 選択の順序
(1) hard gate → (2)候補検索・条件差の説明 → (3)代替/移転/補正手法の比較 → (4)モード別実行可否 → (5)感度・不確実性の記録 → (6)人間判断 → (7)選択と結果のlineage保存。最適性は最新・最細・最小誤差のみでなく、目的適合・代表性・透明性・取得コスト・不確実性で評価する。

## 7 段階的導入と最小受入例
- Step 1: 現行12指標のMissionカードとhard/soft gateを試作。まずEN03（2015/2020 125m資料未採用と年次差）、EN04（用途・規模・電力/全燃料境界）、PR03（露地/施設の分母問題）で実証。
- Step 2: 同一Contextに対する複数原単位候補と対応案をAIが説明し、探索・条件付き診断で継続できることを検証。
- Step 3: Nexusの施設・活動・資源フローへ接続。原単位間協調と資源収支検証。
- Acceptance A: 2015年世帯×2023年係数を、未承認の正式利用にはしないが、年次不一致を明示した探索計算は可能。
- Acceptance B: 単位次元不一致や秘匿値の0化は停止。
- Acceptance C: 研究候補と旧baselineを並列表示し、どちらも自動承認しない。
- Acceptance D: 原単位の条件変更では関係するRunのみ更新し、旧結果を保存。
- Acceptance E: 原典不一致の原因候補をAIが提示し、不明な点は未確認と記録。

## 8 未決・次の議論
用途別「条件付き利用」と正式採用の境界、AI提案の信頼度評価、Missionの最小共通必須項目、Agent調整の費用・再現性、Nexusでの機能・関係モデルの粒度。これはP6-02 v0.1の管理設計に対する補強であり置換しない。現行係数・ES計算・125m派生層・原典の追加処理は行わない。

## 参照
P6-02 v0.1 設計、P6-01 v0.2、ES evidence_catalog/README.md、2026-12-17 LIT-Nexus methodology review（note）、Master Catalog README/Management Policy。
