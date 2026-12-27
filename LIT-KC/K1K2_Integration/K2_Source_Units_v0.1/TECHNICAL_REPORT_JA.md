# LIT K2 36系列：元A05/A07/A08からの単位・分母・時点・空間証拠監査 v0.1

2026-12-27 | Asset `LIT-KC-K2-SOURCE-UNITS-001` | 実データ原本監査、非破壊、科学的採用なし

## 1. 目的と限定
K1/K2初期対応表に残る `result_unit_verified=UNRESOLVED` を、既存A05 SQLite及びA07/A08の原本CSV/設定から独立に調べる。単位の実体記録と**単位が科学的に承認されたこと**を分ける。元35/36の未確定項目を単に推定で補わない。現行ESにはPlace–Program–Peopleを組み込まない（Nexusに持ち越す）。

## 2. 原本と方法
- A05: ES-M02-A05_PRIVATE_integrated_validation_v0.1_2.zip, SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`。`evaluation_PRIVATE.sqlite` の `metrics.key/label/unit/denominator/source/note/aggregation` と `values_long.unit/denominator/scientific_approval` を読取専用で照合。27キーの全行で値が単一で一致。元SQLite総392,877行。ZIP CRC PASS。
- A07: ES-M02-A07_PRIVATE_PR0506_v0.1.zip, SHA256 `073e2267a0c8798ca921bc1a28bd6919dbdf9482941d1a521763746274754fb8`。PR05/06の`conditional_JPY_year`と`eligible_m2`列、`workflow/config.json`を直接確認。ZIP CRC PASS。
- A08: ES-M02-A08_PRIVATE_remaining_candidates_v0.1.zip, SHA256 `7cbc5f26895afd7b32a59861c7e23b0c3955c2ee5ba7738f3816a6941ba7043c`。EN03/EN04の6出力フィールドと`workflow/config.json`を直接確認。PR03_NonfacilityResidualについては最終的な出力列を当該アーカイブ内で確認できずHOLD。ZIP CRC PASS。

## 3. 系列別結果
- 36系列キー一意、12指標、A05 27＋A07/A08 9。原本の出力フィールドからの単位確定（存在証拠）は **35/36**、残り1件は `HOLD_NO_EMITTED_RESULT_COLUMN`。うちA05のEC5系列は**仮定単位の文字列を確認したのみ**で、JPY/m²等の科学的承認ではない。
- 元データの結果単位を確認したことは、観測年・評価年、式版、科学的精度、旧行Runを認証したことではない。旧36系列Value/Rule/Run 108欄はHOLDのまま。
- A05出力単位と分母・集計は**27/27** SQLite `metrics` と `values_long` で整合。A07の2系列は `JPY/year`。A08の6系列は主世帯数・CO2量・延床面積の異なる目的量。PR03 residualは出力列不明HOLD。

| 指標系列 | 元出力単位（原本表記） | 適用分母/条件 | 科学的状態 |
|---|---|---|---|
| EC01_mean | raw 値/m² 仮定 | land_area_m2 | NOT_APPROVED |
| EC01_stock | JPY 仮定 | land_area_m2 | NOT_APPROVED |
| EC02_3/5/7 | JPY/year 仮定 | land_area_m2 | NOT_APPROVED |
| PR01、PR02、PR03、PR04、PR05/06 legacy | JPY/year | eligible_function_area_m2 | NOT_APPROVED |
| EN01 | t-C | forest_paddy_m2 | NOT_APPROVED |
| EN02 | t-CO2/year | forest_m2 | NOT_APPROVED |
| EN03 legacy | t-CO2/year | household | NOT_APPROVED |
| EN04_primary_* | MJ/year | nonpure_res_excluded_GFA_m2 | NOT_APPROVED |
| EN04_electric_* | kWh/year | nonpure_res_excluded_GFA_m2 | NOT_APPROVED |
| EN04_CO2（全NULL） | t-CO2/year | nonpure_res_excluded_GFA_m2 | NOT_APPROVED |
| A07 PR05/PR06 municipal | JPY/year | eligible_m2（面積量） | candidate/not approved |
| A08 EN03_Households2015 | households（面積按分） | 個別係数分母UNRESOLVED | candidate/not approved |
| A08 EN03_Spatial2023Factor | t-CO2/year | 個別係数分母UNRESOLVED | candidate/not approved |
| A08 EN04_SupportedGFA | m²（条件付き延床） | 個別係数分母UNRESOLVED | candidate/not approved |
| A08 EN04_ElectricCO2_Q1/median/Q3 | t-CO2/year（2015年度電力係数） | 個別係数分母UNRESOLVED | candidate/not approved |
| PR03_NonfacilityResidual | **UNRESOLVED** | **UNRESOLVED** | HOLD |

## 4. 時空間・式の解釈境界
1. A05 `values_long.series` にZ03、GH50_polygon、GH75_polygonがあることは実体照合済み。A07/A08にも同系列出力ファイルが保存されている。だが統計の**観測空間単位**と個別Runの**適用空間単位**を、名称のみで同一だとは判断しない。
2. A05 `metrics.label` に2012、2015、2024があるケースは**表示ラベル由来の年次**であって、観測年・土地利用年・原単位年・評価年の正確な区分は別途照合が必要。
3. A08のEN03は2015世帯観測と2023排出係数を組み合わせる。EN04電力CO₂は2015年度の供給者係数シナリオ。これらを現在年の実測と呼ばない。
4. EN01はストック、EN02は年間フロー。G2-04 `NDVI ~ PC2 + PC5 + PC10` は中間的なNDVI説明式であってEN01炭素推定式ではない。
5. K2のO（観測）→C（原単位・モデル）→R（評価結果）について、結果のunit/denominator/aggregationと原単位のunit/denominatorを別契約に維持する。

## 5. K1・K2と次のゲート
既存Design03の `kc_variable` / `kc_formula` / `kc_formula_io` / `kc_formula_applicability` など7表の設計SQLは確認済み。今回は正式DBへの接続なし。次は資料根拠付きで観測年・適用年・式とモデル役割を選択精査する。現行ESにPPPは追加しない。G2科学採否、既存係数・DB・Viewer変更、本番shadowはHOLD。

## 6. 検証成果
`K2_36_SOURCE_EVIDENCE_MATRIX.csv`：全36行・元CSV/SQLiteフィールドとバイトSHA、仮定単位フラグ、未解決理由。`VALIDATION_RESULTS.csv`：15項目PASS。`MODEL_STAGES_EXAMPLES.csv`：EC/PR/ENモデルのO/C/R区別。`audit.py`：読取専用の出力再検証。元原本はZIPに含めない。研究責任者の検収で停止。
