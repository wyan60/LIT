# K1–K2 ES専用モデル契約・Design03直接照合 v0.2（研究責任者検収草案）
2026-12-27 | K1K2 Issue #56 | **設計原典の確認PASS／正式SQLite実装・科学的採用HOLD**

## 1. 研究責任者の最新範囲判断
**現行LIT-ESにPlace–Program–Peopleを組み込まない。** 今回のES評価ではPeople/consumer/actionを中心としない。PPP自体は既存の別研究概念として保全し、Nexusに消費者・行為・供給・消費の関係が現れた時点で統合を再検討する。旧K1のPPPを必須とする監査・欠落扱いを撤回し、People→Programなどの新規エッジも追加しない。旧v0.1/補遺は時点記録として非破壊保全。

## 2. Design03の提案DDLを直接確認
Google Driveの**既存** `Design_03/PROPOSED_FORMULA_SCHEMA.sql`（2,786 bytes、原本ID `1OuRL_3OVQMA7tSiHT8E9mjFbTh4O845t`）を実取得し、下記7テーブルの`CREATE TABLE`を確認した。
- `kc_variable`: `variable_id,name,unit,dimension_role,time_basis,scale_ref,origin_asset_ref`。既存提案ロールは `OBSERVATION,COEFFICIENT,AGGREGATE,CONTEXT`。
- `kc_formula`: `formula_id,version,target_variable_id,expression_ref,family,status,output_unit`。
- `kc_formula_io`: `formula_id,version,variable_id,io_role(INPUT/OUTPUT),ordinal`。
- `kc_formula_applicability`: 指標・景観区分・地域・時点・分母・priority・`approval_state`。
- `kc_formula_asset_binding`: 元資産・版・SHA・grid・観測時点・役割。
- `kc_model_dependency`: `SUPPLIES_OUTPUT,CALIBRATES,VALIDATES` という明示的依存関係。
- `kc_external_key_bridge`: 外部キーを `DOCUMENTED,LIVE_VERIFIED,HOLD` と区別する。

**これはDesign03の設計SQLの同一性であり、Phase2/Phase3正本SQLiteのPRAGMA実測や7表の本番導入PASSではない。** T7派生契約の全DDLも別検査。

## 3. K1の現行ESスコープ
K1で優先する概念は LandscapeClass / LandUse / Facility / SpatialUnit / Observation / Indicator / Value / Rule / Formula / Parameter / ExecutionRun / Result / Evidence / Claim / Decision。Facilityも現実に必要な施設農業等の対象として扱い、Program/PeopleをESに強制しない。景観区分≠土地利用≠施設≠評価機能、観測空間単位≠評価適用単位。

旧11関係候補は正式採用済みのGraphエッジではない。既存のIDと出典が直接確認できる関係だけ採否判断へ提出する。

## 4. K2の3段とDesign03対応（候補、未実装）
| 層 | 意味 | 既存Design03の候補対応 | 重要な区別 |
|---|---|---|---|
| O:観測 | 統計・衛星・地理データの観測量 | kc_variable.dimension_role=OBSERVATION、asset_binding | observation_year、観測空間、元資産 |
| C:原単位/モデル | 値・式・分母・適用条件 | kc_variable.dimension_role=COEFFICIENT、kc_formula、kc_formula_applicability | 観測値そのものではなく係数の候補/承認を別管理 |
| R:評価結果 | 係数×面積・活動量などを集計した評価 | kc_variable.dimension_role=AGGREGATE、formula_io OUTPUT | output_unit、evaluation_year、適用空間、run、NULL |

`AGGREGATE`は既存スキーマの命名であり、全結果が集計量だという科学上の主張ではない。セル出力/地域集計を別に扱えるかはK2の未決事項。

- EC-01: 地価の観測・価格代理の生成・出力系列`EC01_mean`/`EC01_stock`の単位と集計意味を個別確認。路線価入力による循環的検証に注意。
- PR-01: 2024年木材生産額/森林面積（観測）→ 0.1059322033898305 JPY/m²/year の候補原単位 → 森林面積適用後JPY/year評価。旧2,622行はROW_TRACE_CANDIDATE、ROW_VERIFIED=0。新規34セルRunは別。
- EN-01: 炭素密度t-C/m²などの候補原単位→炭素ストックt-C。G2-04 `NDVI ~ PC2+PC5+PC10` はNDVIを目的とする**別の中間観測モデル**であって炭素式ではない。
- EN-04: エネルギー原単位MJ/m²/year→エネルギー結果と、電力・一次エネルギー・CO₂換算は**目的量と変換Ruleを別々に**特定する。既存36系列の結果単位がUNRESOLVEDの箇所を推測で確定しない。

## 5. 実装・研究のゲート
- Design03 SQL原典7表を再利用し、`kc_formula_io`によるO→C→Rの接続可能性を検証対象にする。別のO/C/R三層DBを新設しない。
- 12指標36系列の元キーを維持。係数原典値と系列別最終出力の`unit/denominator/years/space`を元資料から検証するまでHOLD。
- G2の科学的採用、Design03/T7の正本DB導入、K3関数推定、K4 Viewer改変、本番shadowは本工程に含めない。
- 次の作業：Design03の提案SQLと既存K2 36系列を非破壊クロスウォークし、欠落する「評価結果の尺度・単位・時点」について元A05/A07/A08のスキーマ・マニフェストから段階的に証拠取得。研究責任者の概念採用ゲートで停止。
