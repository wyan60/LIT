# P5-04 G6-D｜C11・C12既存検証の回読とPhase5再利用判定
2027-01-01 · Status: RECORD_REVIEWED / DO_NOT_DUPLICATE_G1_TO_G5_QA / SCIENCE_ADMISSION_SEPARATE

## 方法
Master Catalog README/POLICY、C11/C12原研究計画、Asset台帳、地形・S2・LST・建物/農地筆・形態・制度の原記録、2026-12-12 H27–PLATEAU系譜訂正を直接読んで確認。元データを再演算・再取得せず、先行記録の検証範囲と限界を保持する。

## 先行証拠からの再利用台帳
|domain|source|recorded verified scope|P5 status|limit|
|---|---|---|---|---|
|terrain|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/research/20261209_T4_terrain_dataset_design_and_audit.md)|Physical13 grid+mask validation and local source epoch cautions|REUSE|No replacement/quality scan absent source change|
|spectral|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/spectral/C11_Spectral2017_technical_report.md)|2017 S2 ten L1C reflectance bands, CloudScore+ >=.60, native 10/20m, 15-day support; PC3 derivative|REUSE_CONDITIONAL|Do not include PC3 as independent observation; no year equivalence|
|thermal|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/research/20261209_LST_dataset_technical_report.md)|LST 2016-17 100m 20-band source with Summer_Relative/Winter_Relative basic two; per-day QA|REUSE_CONDITIONAL|100m not 10m measured, use time/support metadata|
|buildings|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C_series_geofm_japan/C03_fujisawa_endo_landscape/01_research_plan.md)|C03 PLATEAU CityGML 25419 original 17142 ROI, roof edge, measuredHeight/floors/usage|REUSE_CONDITIONAL|Source 2025 edition but original survey time unknown; partial area|
|buildings_lineage|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/GH/GH_DataLineage_H27_PLATEAU_Correction_20261212.md)|H27/PLATEAU are NOT independent, 2015 vs 2025 product, common originating baseline, provenance correction|REUSE|Single building group, source overlap as documented not independent validation|
|parcels|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/ae/AE5/AE5a/README.md)|Existing H27 18071 and Fude2021 6138, 2020 preparation; 50/150m morphology already analyzed|REUSE_CONDITIONAL|2021 not 2017 observation, geometry only as director instructed|
|morphology|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/ae/AE6/AE6d/README.md)|Morphology24 original AE5a code, 50/150m, 720 group-variable count checks, max abs mean diff 2.50281e-6|REUSE|Derived from same building/parcel group; avoid double counting or leakage|
|institution|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/ae/AE5/AE5b_I1_final/README.md)|21-band original code, H27 + A29 2011/2019 + A55 2022/23 with dated mismatch|REUSE_EVALUATION|No 2017 as-of assumption, not baseline nature physical data|
|asset_register|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/ASSET_REGISTER.md)|Existing source and GEE asset IDs, original local binaries retained|REUSE|Use exact registered source and manifests|
|research_plan|[existing record](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_experiment_plan.md)|Time, masks, source support, normalization and leakage restrictions already specified|REUSE_WITH_DISTINCTION|C11 trained around AE comparison, Phase5 independent new model has different training goals|

## 研究上の重要な継承事項
1. C11/C12はAEとの比較・解読を目的に過去の独立データを整備した。**既存AEとH27土地利用の分類結果はPhase5の教師・入力に使わない**。再利用するのは独立元データ・検証済み定義・品質・系譜。
2. 2026-12-12にH27とPLATEAUが共通の自治体基盤調査系製品であることを訂正済み。両者の一致を外部独立検証と呼ばず、ひとつの建物地物群に組み込む。C03 2026-11-11の解析記録ではheight_mはCityGML bldg:measuredHeight由来で17,007/17,142有効、地上階数12,472、用途17,142。これは元GML再解析ではなく検証記録の回読である。屋根外周LOD0 RoofEdgeは厳密な地上フットプリントではなく、PLATEAUは藤沢市側部分収録。2025年度は製品版、元調査年は未解決。
3. C11のMorphology24は50/150mでH27建物・農地筆由来。独立の新しい観測ではなく派生表現であり、元ポリゴンと重複入力する場合は意図と役割を別途定義する。
4. 農地筆の2021公開版と2020調製、H27 2015、S2 2017、LST2016/17、PLATEAU2025年度版などを**同一現況の観測**にまとめない。出典と時間・空間支持を必ず保持する。
5. G4/G5 Mac 24-file SHA, 6 raster/92-band, 12 vector/schema PASS and G6B actual 239-row schema have already been completed. **変更がない限り繰り返さない**。G6Bの144ベクトル列はJSONコンテナ項目、原物理属性数ではない。

## Phase5の次の最小差分
既存のG4/G5検収とC11-C12原資料を踏まえた入力契約：物理13/S2観測10/LST主要2は原支持を維持、建物はH27＋PLATEAUの単一群（形状・高さ・階数・用途について元資料に存在するものを候補とし科学的採否は別）、農地は筆形状のみ。ソース範囲に応じた欠損・時点を保持。テキストは地域・路線支持のまま投入条件を別審査。新規学習の科学的承認は現時点でHOLD。
