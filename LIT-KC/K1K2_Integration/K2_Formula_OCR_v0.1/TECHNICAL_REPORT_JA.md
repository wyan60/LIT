# LIT-KC K2：観測量・原単位/Formula・評価結果の原本コード経路監査

2026-12-27 | Asset 2 LIT-KC-K2-FORMULA-OCR-001 | version v0.1 | 対象: ES専用12指標・36系列 | 科学的採否・旧Run認証・DB変更なし

## 研究目的
既存のK2 36系列出力単位および時空間証拠と、実際に保存された評価スクリプトを読取で結び付ける。3段階O（元観測/参照）→C（原単位/Formula）→R（結果）は**データ契約上の段階**であり、Design03の7表が本番SQLiteに実装済みとはしない。

## 出典
- A02: `ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip` SHA256 `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9` ZIP CRC PASS
- A03: `ES-M02-A03_PRIVATE_productivity_v0.1.zip` SHA256 `9bd84d53cdfe3933786039c64d23716878029594df2106abfd9b98250aaf3f4f` ZIP CRC PASS
- PR03: `ES-M02-A03_PRIVATE_PR03_correction_v0.1.1.zip` SHA256 `486097d4a9d51dda9602d255df95d906941ebc6d2a21c2e9297daef8589d23af` ZIP CRC PASS
- A05: `ES-M02-A05_PRIVATE_integrated_validation_v0.1_2.zip` SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f` ZIP CRC PASS
- A07: `ES-M02-A07_PRIVATE_PR0506_v0.1.zip` SHA256 `073e2267a0c8798ca921bc1a28bd6919dbdf9482941d1a521763746274754fb8` ZIP CRC PASS
- A08: `ES-M02-A08_PRIVATE_remaining_candidates_v0.1.zip` SHA256 `7cbc5f26895afd7b32a59861c7e23b0c3955c2ee5ba7738f3816a6941ba7043c` ZIP CRC PASS
- Design03 Google Drive の `PROPOSED_FORMULA_SCHEMA.sql` SHA256 `e3366c839a04a656a9314460b8dfcb1e121db20e49a26b308609e0785d6604ed`：7提案テーブルをメモリ内SQLiteへ適用し検証。正式DBへの書込なし。
- 前工程 `K2_36_SOURCE_EVIDENCE_MATRIX.csv` に登録された**36既存キー**を結合。`ROW_VERIFIED` に変更なし。

## 主要結果
**36/36系列について、少なくとも上流データ参照、原本コード側の導入経路、出力への連結箇所を明示**した。ただし原本上流の最終式が検証済みという意味ではない。正確な証拠区分は次の通り。

- A02_AND_A05_CODE_CONFIRMED: **5系列**
- A03_AND_A05_CODE_CONFIRMED: **8系列**
- A05_IMPORT_PATH_ONLY_A04_UPSTREAM_NOT_VERIFIED: **10系列**
- A05_IMPORT_PATH_ONLY_K14_SOURCE_NOT_VERIFIED: **3系列**
- A07_EXECUTION_CODE_CONFIRMED: **2系列**
- A08_AGGREGATION_CODE_CONFIRMED_A04_INPUT_NOT_INSPECTED: **1系列**
- A08_EXECUTION_CODE_CONFIRMED: **2系列**
- A08_EXECUTION_CODE_CONFIRMED_A04_INPUT_NOT_INSPECTED: **3系列**
- NO_EMITTED_RESULT_HOLD: **1系列**
- PR03_REPLACEMENT_AND_A05_CODE_CONFIRMED: **1系列**

## 代表4経路（評価式と確度）
| 系列 | O:観測/参照 | C:Formula | R:結果・単位 | 証拠境界 |
|---|---|---|---|---|
| EC01_mean | A02 raw roadside price proxy; area | weighted mean | raw 値/m² 仮定 | A02/A05 lines; unapproved |
| PR01_Forest2024 | 2024 Kanagawa timber output and H27 forest area | eligible_area × candidate_coef | JPY/year | A03 + A05; old Run HOLD |
| EN01 | A04 carbon-density candidates | A04 upstream formula not directly inspected; A05 imports EN01_t_C | t-C | A05 import only |
| EN04_ElectricCO2_Q1 | A04 electricity kWh and supplier FY2015 | electric kWh × 0.500 kg/kWh / 1000 | t-CO2/year | A08 actual downstream code; A04 upstream HOLD |

### 数式と条件
1. ECのA02価格代理は取得原本の値を起点とし、`EC01_mean`は加重平均、`EC01_stock`はraw値×面積の**円換算仮定**、`EC02_3/5/7`はこの仮定ストック×3/5/7%の**期待地代シナリオ**。実測地代や正式な土地価格認定ではない。
2. PRはA03元コード `workflow/evaluate_productivity.py` L57–97で `eligible_m2 × coefficient_JPY_m2_year` を実装。PR02は市町別、PR01/PR04は一律候補、PR03訂正は別の正本を使用。各地域への外挿・科学的精度は認められていない。
3. EN01/EN02のA05側は `workflow/integrate.py` L123–126によりA04**保存結果を読み込む**。A04原本コードを今回読めていないため、森林/水田の上流Formula自体を検証済みと誤記しない。
4. EN04のA05 `primary` はMJ/year、`electric`はkWh/year、`EN04_CO2`はNULL。A08電力由来CO₂は 1 `electric_kWh × 0.500 kgCO₂/kWh /1000` を実コードL109–133で確認。ただしA04電力の上流係数推定は直接未検査。FY2015電力係数の候補用途だけ。
5. EN03は2015国勢調査世帯→空間按分→2023世帯排出係数の年次異なるチェーン。元観測区域と適用領域を同一視しない。
6. PR03_NonfacilityResidualはA08監査列を最終結果へ昇格させない。`NO_FINAL_RESULT_EMITTED`を維持。

## Design03との最小限の関係
`kc_variable`がO/C/Rの変数と役割を保持し、`kc_formula`で式版・目的変数を記録、`kc_formula_io`が入出力依存を、`kc_formula_applicability`が景観・地域・年・分母・承認状態を区別する。`kc_formula_asset_binding`は実ソースのID/版/SHA、`kc_model_dependency`は段階依存、`kc_external_key_bridge`は既存キー照合。すべて**独立の設計候補**であり、改めて新しいO/C/Rデータベースを作らない。

## 検証・限界
- 36キー全件、12指標、元ZIP SHA/CRC、スクリプト実体SHA、Design03合成DDL 7表、NULL/科学的採用/旧行昇格防止など **16/16 構造検査PASS**。
- 元A04のEN01/EN02/EN04上流Formula、ECの価格単位、PR03 residual最終値、個別36系列の旧Value/Rule/Run、観測空間・年次の完全な正式認定はHOLD。
- G2-04の `NDVI ~ PC2+PC5+PC10` はNDVI中間目的変数であり、炭素密度の直接式ではない。説明変数は指標別に異なる。
- 現行ESにPlace–Program–Peopleを導入しない。将来Nexus段階で別途検討する。
- **正式Knowledge Core SQLite・原単位DB・旧A05・Viewerは未変更。** K3関数推定/K4画面改変/Shadow deployment未着手。

## 研究責任者ゲート
本成果は歴史的Runの新たな認証でも科学的係数採用でもない。次にA04実原本Formulaを限定再確認し、36系列の段階別意味契約を研究責任者が審査する。今回完了は**源コード経路と提案Schema対応**まで。
