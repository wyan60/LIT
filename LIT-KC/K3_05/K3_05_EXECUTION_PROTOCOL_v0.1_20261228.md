# K3-05 実行準備：NDVI × AE-PCA × C11地形変数 多尺度相関
2026-12-28｜status **SOURCE_REUSE_PASS / JS_SYNTAX_PASS / GEE_RUN_NOT_EXECUTED / SCIENCE_HOLD**

## 既存データ再利用
- C11 `projects/japan-landscape/assets/C11_Terrain32_T1b_90_10m`。地形32変数の既存演算結果を使い、標高b1・傾斜b2、TPI50/150/500=b9/b17/b29、Relief50/150/500=b10/b18/b30、ElevationSD50/150/500=b11/b19/b31。
- AE: `LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01` Fine15 / `C10_Fujisawa_AE2017_PCA15_LocalFit` PC2,5,10。
- S2: `C10_Fujisawa_S2_2017_L1C_Median10B` のB8/B4からNDVI。
- EPSG:32654、10mのS06 ROI・gridをK3-P0と同一条件に固定。

## v0.2設計
4変数(NDVI/PC2/PC5/PC10)と地形11変数のPearson 44組、4変数間6組を計算。全域・NDVI 0.4–0.6の2条件、計100行の集計CSVを出力。異なるマスクによる比較母集団変化を防ぐため、全15変数の共通有効セル集合を利用し各subsetのnを記録。元の167245有効AE/S2セルから地形の欠損分を除くので最終nは一致しなくてもよい。個別セル表・RasterはExportしない。

[優先実行コード v0.2](K3_05_GEE_NDVI_AEPCA_TERRAIN_CORR_v0.2.js)／[Google Drive上のv0.2](https://drive.google.com/file/d/1qdT337NEUHNUXBhuTuytVrjEI3NZ2avV/view) （JS SHA256 `6edeb12769345816178b0daac7e1e27134812ece924c1b848127939485a17c08`、Node構文PASS）。v0.1はNDVI–PCA間6組を含まず、**実行はv0.2**を使用。

## 実行と検収
GEE Code Editorでv0.2をRunし、Console 2条件のnと100行FeatureCollectionを確認後、Tasksの `LIT_K3_05_NDVI_AEPCA_TERRAIN_CORR_100_v02` をExport（集計のみ）。結果CSVを取得し、PC2/PC5の相関の強弱・符号とNDVI同水準内の地形条件差を確認する。通常の独立標本p値は空間自己相関で過信できないため省略。Spearman/偏相関、空間CV/回帰、地形の因果解釈は別工程。

**実施状況**：GitHub/Driveにスクリプトを保存、JavaScript構文PASS。**GEE Assetへの実アクセス・reduceRegionの実行・Pearson rの実測は未実施。** 実際の科学結果を捏造しない。G2-04景観別式採用、原単位DB、正式KC、Viewer、shadowの変更はNO-GO。報告PDF/HTMLは相関実測表が得られた時点で図版とともに生成する。
