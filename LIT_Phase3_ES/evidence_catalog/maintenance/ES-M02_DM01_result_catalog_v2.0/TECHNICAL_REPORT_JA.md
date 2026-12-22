# ES-M02 DM01 計算結果カタログ v2.0
2026-12-22｜A01〜A08｜非破壊棚卸し

既存成果から結果を検索できるカタログ。上流計算は実行していない。計算成果21ファイル（旧17＋追加4）、管理成果2ファイル、ZIPメンバー418件を登録SHA・既回読コピー・CRCと照合した。12指標、36指標・シナリオ行、A05旧81系列行、35参照先。2指標行はNULL。科学的承認と計算実行を区別する。

## 参照方針
A01〜A06を保存し、PR05/06はA07の市町2015代理、EN03はA08の細分配分、EN04はA08の電力由来条件付きCO₂を検索上の最新候補とする。A05 Viewer/A06は旧版として保持。PR03非施設残差とEN04全燃料CO₂はHOLD。5%は仮説であり正式率ではない。ストックとフローを合算せず、Nexusは別工程。

## 利用方法
METRIC_CATALOG.csv の metric_key から、アーカイブ名・メンバー・抽出条件を引く。SERIES_LOCATOR.csv はGIS・集計・原単位の参照先。非公開SQLiteの current_diagnostic ビューは現在の候補とHOLDを返す。数値は原文の十進文字列、欠測はSQL NULL。GISや個々の数値はLibraryの元ZIPを参照し、再配布しない。

## 検証
登録SHA一致、ZIP CRC、全参照メンバー存在、SQLite integrity_check、入力SHA不変、NULL 2行。旧Libraryファイルの今回新規回読は未実施（既回読コピー照合）。正式価格・原単位・科学的妥当性は未承認。HTML静的表示構造と図版・内部リンクは検査、ブラウザ実表示は別途確認。

## 指標・シナリオ一覧
| indicator | metric_key | selection | origin_stage | unit | notes |
| --- | --- | --- | --- | --- | --- |
| EC-01 | EC01_mean | CURRENT_DIAGNOSTIC | A01/A02 | raw 値/m² 仮定 | Raw price unit assumption; no official valuation adoption. |
| EC-01 | EC01_stock | CURRENT_DIAGNOSTIC | A01/A02 | JPY 仮定 | Raw price × area assumption; stock proxy only; price unit HOLD. |
| EC-02 | EC02_3 | SENSITIVITY | A01/A02 | JPY/year 仮定 | 3% hypothetical rate; not actual income. |
| EC-02 | EC02_5 | CURRENT_DIAGNOSTIC | A01/A02 | JPY/year 仮定 | User-agreed 5% hypothesis; not an approved market rate or actual income. |
| EC-02 | EC02_7 | SENSITIVITY | A01/A02 | JPY/year 仮定 | 7% hypothetical rate; not actual income. |
| PR-01 | PR01_Forest2024 | CURRENT_DIAGNOSTIC | A03 | JPY/year | Forest proxy, separate from stock. |
| PR-02 | PR02_Paddy2015 | CURRENT_DIAGNOSTIC | A03 | JPY/year | 2015 scenario baseline. |
| PR-02 | PR02_Paddy2024 | SENSITIVITY | A03 | JPY/year | 2024 inter-year comparison scenario; not additive. |
| PR-03 | PR03_FieldLegacy | REFERENCE_NONADDITIVE | A03-correction | JPY/year | A03 correction, Fujisawa legacy conditional only; nonfacility residual not verified; never add to PR04. |
| PR-04 | PR04_GH_low | SENSITIVITY | A03 | JPY/year | GH A/B supported area scenario; not additive. |
| PR-04 | PR04_GH_standard | CURRENT_DIAGNOSTIC | A03 | JPY/year | GH A/B conditional standard; not PR03 overlap proof. |
| PR-04 | PR04_GH_high | SENSITIVITY | A03 | JPY/year | GH A/B supported area scenario; not additive. |
| PR-05 | PR05_CommerceLegacy | SUPERSEDED_LEGACY | A03 | JPY/year | Historical partial proxy; A07 candidate supersedes for lookup. |
| PR-06 | PR06_IndustryLegacy | SUPERSEDED_LEGACY | A03 | JPY/year | Historical partial proxy; A07 candidate supersedes for lookup. |
| EN-01 | EN01 | CURRENT_DIAGNOSTIC | A04 | t-C | A04 NID environmental stock proxy. |
| EN-02 | EN02_NID | CURRENT_DIAGNOSTIC | A04 | t-CO2/year | NID signed net annual flux; keep original sign. |
| EN-02 | EN02_legacy | SENSITIVITY | A04 | t-CO2/year | Legacy alternative signed flux; do not sum. |
| EN-01 | EN01_K14 | REFERENCE | A04 | t-C | Prior K14 reference, not additive. |
| EN-02 | EN02_K14 | REFERENCE | A04 | t-CO2/year | Prior K14 reference, not additive. |
| EN-03 | EN03 | SUPERSEDED_LEGACY | A04 | t-CO2/year | K14 Z03 legacy households-based emissions; A08 expands unit-level allocation. |
| EN-04 | EN04_primary_Q1 | SENSITIVITY | A04 | MJ/year | DECC conditional supported GFA only; Q1/median/Q3 alternatives. |
| EN-04 | EN04_electric_Q1 | SENSITIVITY | A04 | kWh/year | DECC conditional supported GFA only; Q1/median/Q3 alternatives. |
| EN-04 | EN04_primary_median | CURRENT_DIAGNOSTIC | A04 | MJ/year | DECC conditional supported GFA only; Q1/median/Q3 alternatives. |
| EN-04 | EN04_electric_median | CURRENT_DIAGNOSTIC | A04 | kWh/year | DECC conditional supported GFA only; Q1/median/Q3 alternatives. |
| EN-04 | EN04_primary_Q3 | SENSITIVITY | A04 | MJ/year | DECC conditional supported GFA only; Q1/median/Q3 alternatives. |
| EN-04 | EN04_electric_Q3 | SENSITIVITY | A04 | kWh/year | DECC conditional supported GFA only; Q1/median/Q3 alternatives. |
| EN-04 | EN04_CO2 | HOLD | A04 | t-CO2/year | All-fuel CO2 HOLD; electricity alone cannot substitute. |
| PR-05 | PR05_Municipal2015 | CURRENT_DIAGNOSTIC | A07 | JPY/year | Complete eligible-area coefficient support, not independent accuracy or individual output. |
| PR-06 | PR06_Municipal2015 | CURRENT_DIAGNOSTIC | A07 | JPY/year | Complete eligible-area coefficient support, not independent accuracy or individual output. |
| EN-03 | EN03_Households2015 | AUXILIARY | A08 | households | 2015 census area-weighted allocated households, not household enumeration. |
| EN-03 | EN03_Spatial2023Factor | CURRENT_DIAGNOSTIC | A08 | t-CO2/year | 2015 household allocation × 2023 factor; matched archived K14, not actual local emissions. |
| EN-04 | EN04_SupportedGFA | AUXILIARY | A08 | m² | Conditional DECC supported non-pure-residential GFA, not all buildings. |
| EN-04 | EN04_ElectricCO2_Q1 | SENSITIVITY | A08 | t-CO2/year | Electricity-only supplier FY2015 scenario; not total fuel CO2. |
| EN-04 | EN04_ElectricCO2_median | CURRENT_DIAGNOSTIC | A08 | t-CO2/year | Electricity-only supplier FY2015 scenario; not total fuel CO2. |
| EN-04 | EN04_ElectricCO2_Q3 | SENSITIVITY | A08 | t-CO2/year | Electricity-only supplier FY2015 scenario; not total fuel CO2. |
| PR-03 | PR03_NonfacilityResidual | HOLD | A08 | JPY/year | NULL; gross output/ceiling is nonadditive audit evidence, not a PR03 amount. |

## 図版
![catalog_flow.svg](catalog_flow.svg)

