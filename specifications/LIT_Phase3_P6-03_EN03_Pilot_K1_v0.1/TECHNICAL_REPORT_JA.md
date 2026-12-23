# P6-03 Pilot K1：EN-03 原単位・時空間整合・KG接続の最小実証 v0.1
2026-12-23｜限定的な読取専用構造照合。科学的検証・実DB・AI・Viewer実機検証ではない。

## 1. 問い・目的
「藤沢市住宅CO₂排出を評価する際、2015年世帯数と2023年原単位、追加候補の2015/2020年125mメッシュを、どこまで利用できるか？」
既存の EN03 source→coefficient→indicator→method→run→result と異年次/地域/分母の問題を、Knowledge Graphのtyped edge＋P6-02の柔軟な適用ゲートで説明可能にする。凍結計算・既存係数・原本は変更しない。

## 2. 登録事実と論理ノード
| Node | 既存登録の意味 | 状態 |
|---|---|---|
| Indicator EN-03 | 住宅CO₂排出原単位、t-CO₂/household/year | draft / scientific_approval=not_established |
| CoefficientDefinition EN-HOUSEHOLD | EN-03に対応 | 登録済み |
| Value VAL-65cdd214f2fe81c23c7eb350c8aa05b6698cee9eb0b1fe7fdb403d704a43408e | 2.38 t-CO₂/世帯/年、2023年、関東甲信（神奈川県に適用） | candidate, rule RULE-EN-HOUSEHOLD-K14-V01 |
| 2015国勢調査小地域 | A08は468統計領域を10mセルへ均等配分し、既存K14の31ゾーンと照合 | 診断既存・住宅実位置を表さない |
| 2015/2020年125mメッシュ原資料 | T001218 / T001225、E14の原本ZIP/定義PDF | 原資料照合済み・GIS派生未実施・HOLD |
| EN03既存評価 | 小地域と2023係数の混合年次シナリオ | 診断結果、正式承認なし |

注意：125m原資料の存在は125m GIS面の検証・採用を意味しない。現行値のmain_householdと125m資料のgeneral/total householdsは同一概念と仮定しない。秘匿値や欠測を0とみなさない。

## 3. Agentic Coefficient Mission実例
「対象の住宅由来CO₂を正確な活動量分母で推定し、年次・地域・世帯定義・排出境界の差を明示して、使える候補と追加検証計画を提示する。」
- 既存IDと出典を探索し、現行基準結果を先に参照する。
- 年次差（2015 vs 2023）、地域差（関東甲信 vs 藤沢）、母集団差（main/general/total）、空間差（小地域均等配分 vs 125m資料）を区別する。
- AIは対案と資料候補を提示し、決定的な計算・次元検査はプログラムが担う。
- 人間の承認前には、既存結果の正式置換、秘匿推計、未検証125m配分をしない。

## 4. 最小Typed Edge（設計候補・現行KGへの登録ではない）
- EN-03 **uses_coefficient** EN-HOUSEHOLD
- EN-HOUSEHOLD **has_value** VAL-65cdd…
- VAL-65cdd… **governed_by** RULE-EN-HOUSEHOLD-K14-V01
- A08-EN03 **uses_population** CensusSmallArea2015
- VAL-65cdd… **has_reference_year** 2023
- CensusSmallArea2015 **has_observation_year** 2015
- Mesh125Source2015/2020 **candidate_alternative_for** EN03PopulationInput
- Mesh125Source2015/2020 **blocked_as_derived_data_by** ExistingHOLDDecision
- EN03Run **produced_by** existing method/run; **requires_approval_for** formal release
これらのIDのうち例示名の実在レコードにはまだ正式IDを付与していない。完全な実KG構築・逆引きは未実施。

## 5. 適用モードの比較
| 選択肢 | 可能な運用 | 要求・注意 |
|---|---|---|
| A：2015年小地域 × 2023年係数 | 既存結果の参照、明示的な探索評価 | 年次・母集団・地域差の警告。正式採用とは別 |
| B：2015年125m原資料 | 原本参照・将来の改訂案比較 | 共通GIS派生未作成、秘匿/統合処理・分母検証・人間の方針決定までHOLD |
| C：2020年125m原資料 | 原本参照・年次シナリオの候補 | 年次・排出係数・境界を再検証、現在はHOLD |
| D：地域補正係数 | 方法論の提案のみ | 追加の同条件地域統計・根拠・human decisionが必要 |

**hard gate**: 単位不整合、秘匿値の無根拠0化、無許諾原典公開、未承認125m正式置換は禁止。**soft gate**: 年次差・地域代表性・空間配分の不確実性は警告して探索継続可能。

## 6. 構造照合の実行と結果（2026-12-23）
GitHubの4原本を個別回読し、CSV/JSONの値・識別子およびA08報告の記述について、外部副作用のないJS判定を実行。**10/10項目 PASS（STRUCTURAL_PASS_WITH_HOLD）**。
| ID | チェック | 結果 |
|---|---|---|
| T01 | indicator→coefficient→value ID結合 | PASS |
| T02 | 指標と値の単位整合 | PASS |
| T03 | 2015活動量と2023係数の年次差を把握 | PASS |
| T04 | 関東甲信値を藤沢実測と混同しない | PASS |
| T05 | 125m原資料2015/2020と記録SHA存在 | PASS |
| T06 | 125m派生のHOLD/no_calculation/no_replacement | PASS |
| T07 | 既存登録を科学承認と混同しない | PASS |
| T08 | main / general / total世帯の不一致を明示 | PASS |
| T09 | 秘匿と欠測をゼロにしない | PASS |
| T10 | A08既存468領域記録・正式係数未承認維持 | PASS |

入力参照のGitHub blob SHA：INDICATOR_CATALOG 9fae420944baa119236071a277bdfc8d22c931cb；COEFFICIENT_VALUE_REGISTER_BASELINE fdd0af0b3f4f2afcaeedb627dc4d1ce91a8b301c；EN03_125M_REVISION_CANDIDATE c1760b34706014ed4b4de78d7b0db28713f2bb44；A08 TECHNICAL_REPORT 58a29e86e0c0b42b3f89faf1841942220195aa9f。

**今回確認していない事項：** GitHubのテキストでなく元125m ZIPの再読・変換、独立精度検証、Mac実Knowledge SQLite、Python評価エンジン、実AIモデル、実Viewer連動、KG全edgeの実体登録。10項目合格はシステム統合・科学的受入の合格を意味しない。

## 7. 説明パケット出力契約（次の実装対象）
question/context、selected_indicator、coefficient_candidate_refs、temporal_alignment、spatial_alignment、population_universe_alignment、relevant_sources、allowed_modes、blocked_actions、uncertainty、human_review、run_refs、knowledge_write=false。
表示例：『登録原単位は2023年関東甲信2.38 t-CO₂/主世帯/年。2015年小地域数との年次差があります。125m資料2015/2020は登録済みですが、計算利用は保留。現在は既存診断結果の参照か、条件を明記した探索的比較を提示します。』

## 8. 次工程・受入境界
K1-v0.2でP6-03 typed edge取得のread-onlyアダプタ、構造検査の実コード固定、説明パケット、DM02 Pilot A–D接続を行う。正本Mac環境に接続できる段階で実DB・実Contextを別途試験する。K2 EN04、K3 PR03/04へ段階的展開。実際の125m変換/置換は既存HOLDを守る。

## 9. 原典
- LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv
- LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/EN03_125M_REVISION_CANDIDATE.json
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A08_remaining_candidates_v0.1/TECHNICAL_REPORT_JA.md
- LIT_Master_Catalog/DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/vertical_pilot.py
- specifications/LIT_Phase3_P6-03_Knowledge_Graph_v0.1/DESIGN_JA.md
