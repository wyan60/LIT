# LIT Phase3-6｜P6-02 原単位DBマネジメント設計 v0.1
2026-12-23｜状態：設計草案・未実装・科学的承認なし

## 0. 目的と結論
LITの原単位管理を「数値の保存」から、原典→観測→定義→候補→検証→人間の採否→用途別適用→計算→改訂の循環へ拡張する。ただし**新しい正本DBを作らない**。既存LIT-ES v1.0-rc1 Mac SQLiteを凍結維持し、GitHub公開専門台帳（値・候補・出典・履歴）と既存統合検索用SQLiteビルダーを再利用。新規管理機能は別添参照・イベント・適用ゲートとして疎結合に追加する。

## 1. 既存資産と確認済みの境界
| 資産 | 現状 | 重要な制約 |
|---|---|---|
| INDICATOR_CATALOG.csv | 12指標（EC2/PR6/EN4） | 単位・分母・科学的採否を区別 |
| COEFFICIENT_VALUE_REGISTER_BASELINE.csv | v1.0-rc1登録値45件 | DB登録値であり学術承認45件ではない |
| COEFFICIENT_REGISTRY_K18U_RESEARCH_CANDIDATES.csv | K18u別ID系249件 | 候補、公開可能な集計のみ、自動統合禁止 |
| INDICATOR_TRANSFER_PROFILES.csv | 12件、A/B/C型と条件変数 | 個別値の移転承認を意味しない。すべてNot_assessed |
| SOURCE_REGISTER_BASELINE/PUBLIC | 原典16件、公開/制限を分離 | 非公開原資料・個票はGitHubへ置かない |
| Mac側SQLiteとLIT_ES_MASTER | 係数定義、値、規則、原観測、系譜の正本 | 現時点でMac実体の本チャット直接再監査は未実施 |
| build_integrated_registry.py | 12/45/249/16/12件の別名SQLiteを生成 | 生成DBは検索用。旧本体DBを置換しない |
| ES-K19 | 45件の算術41一致、1不一致、3条件保留（既存報告） | 原典行レベルlineageの完全移植は未完 |
| EV-DM01/PR03表示判断 | 「露地畑作」に統一 | 内部ID・原単位・既存数値の変更を伴わない |

上記件数は既存ES台帳記載値。今回、原単位の再計算・新規科学的評価はしない。旧K18u係数IDと通常のcoefficient_idを直接JOINしない。

## 2. 6管理機能と正本の位置
1. **登録**：係数の定義と観測／候補値を別々に識別する。観測値、推計値、地域移転候補、授業仮説、ユーザーoverrideを値の由来として区分。
2. **検証**：単位・分母・年次・地域・対象分類・原典系譜・標本/秘匿・算術・カバレッジ・空間対応・モデルの前提をチェック。検証合格は科学採用とは別。
3. **承認**：人間が用途、site、対象年、Method版、許容条件、有効期間を指定して署名的決定IDを与える。却下・保留・撤回も履歴。
4. **地域移転**：地域依存型A/B/Cを先行フィルタとして使うが、値の移転は適用対象で再審査。局所的な再推定・移転係数・算定Ruleを版管理。
5. **シナリオ**：baseline snapshotに対する変更差分をscenario_id、base_value_id、override、変更理由で保存。DBの正式値を書き換えない。未承認値の診断利用と正式利用をUIで区別。
6. **改訂・履歴**：新値・新rule版を新しいversion/IDで登録し、旧run・旧基準シナリオを再現可能に保持。差分影響解析で必要な計算だけUPDATE。

## 3. 4つの独立した状態軸（同一列に潰さない）
| 軸 | 例 | 注意 |
|---|---|---|
| provenance_type | source_observation / derived_estimate / transfer_candidate / scenario_assumption / user_override | 値の由来 |
| verification_state | unexamined / checking / verified / discrepancy / invalid | 算術・出典・定義の照合 |
| approval_state | not_assessed / proposed / approved_for_scope / hold / rejected / revoked | 人間の用途別採否 |
| publication_state | private / metadata_only / releasable / released | 利用許諾・公開審査 |
既存CSVのstatusは原本のまま保存し、上記の新規管理状態へは明示的な対応表・イベントで結ぶ。既存のcandidate/draftを自動的にapprovedへ写像しない。適用時にはversioned approval decisionを必須参照する。

## 4. 最小契約（案）
既存IDは維持し、以下は別のオーバーレイ管理（概念スキーマ）とする。物理実装・名称はP6-02実装時に確定。
| Entity | 必須キー | 主フィールド |
|---|---|---|
| CoefficientDefinitionRef | coefficient_id | indicator_id, quantity_kind(stock/flow/rate), measure, denominator, unit, classification, source_definition |
| CoefficientValueRef | value_id or source_candidate_id + source_registry | rule_id, reference_year, region, class, value/nullable, unit, provenance_type, source_obs_ids, existing_status |
| VerificationEvent | verification_id, target_ref | check_type, result, evidence_ref, test_version, reviewer, date |
| ApplicabilityDecision | decision_id, target_ref, revision | site/region, year interval, method_id+version, classification_version, denominator, allowed_use, approval_state, rationale, approver, evidence_refs |
| TransferAssessment | transfer_id, source_value_ref, target_context | dependency_type, comparability, local_data_refs, adjustment_method, derived_value_ref, status |
| ScenarioOverride | scenario_id + entry_id | baseline_ref, value_ref, proposed_value, unit, assumptions, temporal_scope, author, created_at, temporary_flag |
| CoefficientSet | set_id + immutable version | indicator→value/decision/rule refs, snapshot hash, validity, method, restrictions |
| ImpactDependency | input_ref + output_ref | run_id, affected_method, affected_area, recompute_disposition |
人の識別は公開可能な監査主体IDに限定し、実名・個人情報は公開GitHubへ記録しない。

## 5. 値を採用するまでの状態遷移
SOURCE_REGISTERED → CANDIDATE_REGISTERED → UNDER_REVIEW → {SCOPE_APPROVED | HOLD | REJECTED}
SCOPE_APPROVED → REVISED_CANDIDATE（新値版で審査し旧承認は残す）／REVOKED（既存結果は旧承認履歴を保持）。
技術検証 verified だけで SCOPE_APPROVED に移行しない。
旧DB登録baseline45件も自動昇格しない。rejected/revoked/holdは計算モードによって除外・警告・診断用途だけ許可。

## 6. 適用判定アルゴリズム（論理順）
1. 要求Context: site, geometry/spatial_unit, year, indicator, method_version, baseline_set, scenario_id, computation_mode, access role。
2. 正本参照解決: indicator_id→coefficient_id→value_id or explicit candidate ref→rule_id→provenance/evidence。
3. 基本整合: dimensional unit・分母定義・stock/flow/rate・対象用途・対象年・分類版・地域/標本・データ権限。
4. 年度または空間移転が必要なら TransferAssessment を要求。未審査を正式利用にしない。
5. approval decisionの用途スコープを照合。正式モードならapproved_for_scopeのみ許可。診断モードは明示的な候補利用を許可し、結果全面へDIAGNOSTIC/UNAPPROVEDを付す。
6. 欠測/秘匿・NULL・期間外・分母0・不整合は理由コードを付けHOLD。0を代入しない。
7. CoefficientSetと実入力ハッシュをrun manifestに固定。変更により依存する結果だけUPDATE。
8. Viewerは基準と差分、由来、制約、適用率と部分評価を常時確認できる。

## 7. Viewer動作
- 基準シナリオはimmutableなCoefficientSet + Data Core版 + Method/Computation版。
- 係数スライダー・値入力による変更はScenarioOverrideのみ。簡易操作は元値に対する倍率変更も可能だが、表示/保存単位を検証。
- 詳細Inspector：原単位値・単位・分母・参照年・対象地域・統計対象・科学的採用範囲・出典・品質・計算式・影響する地図を連動。
- 診断値（例EC-02の5%収益率仮説）は**仮説**として表示。土地価格の単位/原資料許諾未解決は正式結果への昇格不可。
- PR-03は表示「露地畑作」。内部PR03_FieldLegacyを保持し、施設農業との二重計上を避ける。
- 比較では単位不一致、異年度、機能面積分母、NULL/部分適用を誤って加算しない。

## 8. 指標別ゲート例
| 対象 | 既知のリスク | HOLD条件の例 |
|---|---|---|
| EC-01/02 | 地価単位/用途・場所の違い、5%仮説 | 原価格単位・利用条件・地域適合が未承認 |
| PR-03/04 | 露地/施設面積重複、GH被覆/栽培面積差 | 非施設産出額の同条件確認なし、GH仮説未承認 |
| PR-05/06 | 売上・出荷額と土地面積の定義差 | 分子/分母の対応と地域移転未検証 |
| EN-01/02 | 炭素ストックと年間吸収フロー | 同じ単位として加減算しようとした時 |
| EN-03 | 世帯数・排出原単位の対象定義と年次 | 小地域/125m人口・世帯の未承認置換 |
| EN-04 | DECC用途・規模・燃料・床面積 | K18u候補や電力由来だけを全燃料CO2に拡張 |

## 9. 新DBを作らない実装案
- **Read layer**: 既存CSVとMac SQLiteを読み取り専用で検索。既存build_integrated_registry.pyを使う場合も別名・非上書き・ローカルで生成。
- **Management overlay**: CoefficientSet、Decision、Verification、Transfer、Scenarioを小規模SQLite/JSON等で後続実装。専門台帳は引き続き正本、オーバーレイは新規管理イベントの正本候補。単なる係数複製は不可。
- **Knowledge Core**: supported_by / derived_from / applicable_to / approved_by / computed_with を既存参照IDで部分グラフ化。Knowledge Coreは数値表の重複を持たない。
- **Computation/Tool**: バージョン付き契約、RUN_REGISTER、fingerprintと検証を再利用。
- **Publication**: 公開版は権利審査済み値・メタデータだけ配布。秘匿原典へのリンクはアクセス制御された参照で保持する。

## 10. 受入試験（設計案、未実施）
P6-C01 12/45/249/12件の既存表・IDを再利用でき、旧Mac DBへの書込みが0件。
P6-C02 既存baseline登録だけで承認状態へ昇格しない。
P6-C03 K18u→EN03/04の明示的クロスウォークがなく、ID直結しない。
P6-C04 単位・分母・対象年・地域・用途・stock/flowの不整合で正式実行をHOLD。
P6-C05 用途限定のhuman approvalとrevocationが版付きで追跡され、旧runを復元できる。
P6-C06 係数overrideは正本不変・基準値との比較可能・影響する演算だけ再評価。
P6-C07 未承認の地域移転候補は正式値に昇格しない。
P6-C08 原資料公開権限とメタデータ公開を分離し、K18u秘匿・欠測を0とみなさない。
P6-C09 PR03表示だけ更新し内部ID/既存係数/凍結成果を保持。
P6-C10 既存DM02共通研究ContextとViewerの5連動表現へvalue_id/decision_id/set_id/scenario_id/run_idを届ける。
P6-C11 認可されない価格単位、EN04全燃料CO2、PR03残差、125m未承認置換は拒否。
P6-C12 同一input/code/config/environment/approval fingerprintの既存結果をREUSEする。

## 11. 要承認の設計選択
A. 人間承認の主体・有効期限・取り消しを誰が管理するか。
B. オーバーレイ管理の物理実装（既存Mac SQLiteの隣に別管理DB、又はファイル＋生成キャッシュ）。
C. 診断モードの許容範囲と公開可能な仮説の線引き。
D. 既存45値・249候補の適用条件監査優先順位（K19・EN04・PR03から）。
この4点は実装前の判断対象。仕様v0.1はこれらを確定しない。

## 12. 既存成果の保全、残課題
- LIT-ES v1.0-rc1、A01 v0.8.0、EV-DM01、原単位CSVの内容は変更しない。
- 旧計算値は改訂を理由に再計算しない。原典-値の完全lineage移植、K19未解決、係数科学的承認、実Mac/Viewer統合は未了。
- 本件は研究設計草案であり計算処理・科学評価・運用受入は行わない。

## 参照
- LIT_Master_Catalog/README.md, MANAGEMENT_POLICY.md, AUDIT_LOG.md
- specifications/LIT_Phase3_P6-01_Common_Contract_v0.2.md
- LIT_Phase3_ES/evidence_catalog/README.md
- LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv
- LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv
- LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_REGISTRY_K18U_RESEARCH_CANDIDATES.csv
- LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_TRANSFER_PROFILES.csv
- LIT_Phase3_ES/evidence_catalog/tools/build_integrated_registry.py
- LIT_Phase3_ES/evidence_catalog/maintenance/REGIONAL_TRANSFER_POLICY.md
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-K19_BASELINE_AUDIT_CLOSEOUT_20261221.md
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/INTERPRETATION_ADDENDUM_v1.0.1.md
