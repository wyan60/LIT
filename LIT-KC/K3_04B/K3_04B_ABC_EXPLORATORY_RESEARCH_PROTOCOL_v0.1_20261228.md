# K3-04B ABC代表地区による探索的空間自己相関比較 — 研究責任者採用方針
2026-12-28 | status: **METHOD_APPROVED / EXECUTION_NOT_STARTED / SCIENCE_HOLD**

## 研究責任者判断
2026-12-28、研究責任者は、C11地形研究で**意図的・便宜的に描画した**3代表地区 A（西部台地）、B（北東部台地）、C（南部谷戸）を、K3-04Bの**探索的地域間比較**に再利用する方針を承認した。ABCは地形学的な厳密境界でも、全167245セルの網羅的地域分割でも、統計的な無作為・代表標本でもない。ABC境界が物理的閾値を示すと主張しない。かつての「南・中西・中東・北」の新規4区分案はこの工程では採用しない。

## 既存原本（REUSE、改変禁止）
- [3地域GeoJSON正本](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/terrain/C11_Terrain_RepresentativeRegions.geojson)、blob SHA `26fe35678a7910066ad43b0f8d2955cb192bd0b1`。
- GEE登録記録 `projects/japan-landscape/assets/C11_Terrain_RepresentativeRegions`（ライブアクセスは未確認）。
- C11-T1b/T3研究：A西部台地約196.53ha、B北東部台地約120.99ha、C南部谷戸約139.65ha。多尺度地形構成のShannon HはC>B>Aという既往探索結果。地形差を今回のNDVI/AE-PCAの自己相関差の**独立した先行仮説**とする。
- [C11-T3原研究](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/research/20261209_T3_pilot_terrain_landuse_rhythm.md)。
- K3-01重複除外私有1440セル、K3-04全母集団15景観区分統計と空間自己相関の既存監査を再利用。

## 実行工程と停止ゲート
**B1：探索的ABC比較**：既存GeoJSONをそのまま用い、EPSG:32654、10mグリッドの中心点で個別セルを地区に割り付け、重複・境界接触・除外を記録。1440限定標本の各地区 n・Fine15構成・NDVI/PC2/PC5/PC10平均SD・8近傍Moran's Iと距離帯別半分散を算出。小標本や近接ペア不足の場合はNA/HOLDとし、結果を捏造しない。方向別半分散は十分なペア数が得られる場合のみ。地区外残りは別集合として明示、ABCを全域分割として使わない。

**B2：境界感度**：B1後、原ABC境界の内側へのバッファ（例50/100m）など、元境界を保持した別版派生で推定結果の変化と実サンプル数減少を比較。外側への拡張は他地形への混入の意味があるため、無条件に行わない。基準境界に統計結果を合わせて修正しない。

**B3：客観的地形区分候補**：ABCで差が現れた場合に限らず、科学的必要性を判断してC11のElevationSD/TPI/Relief等の既存地形変数から全域で再現可能な区分を設計し、ABCとは独立に比較。現時点では新規地形区分・係数の採用なし。

## 統計上の注意
地区単位のMoran's Iの違いは、地形や土地利用による因果を直接示さない。近傍定義・地区境界・点密度・サンプル選択・地形異方性の影響を区別。局所非定常性を全域Moran's Iで一括代表させない。元NDVI/PCA空間自己相関と、未推定モデルの残差自己相関は別。B1の統計結果をもって250mブロックや100m bufferの最終科学的採用はしない。

## 成果・系譜
再現コード・使用GeoJSON blob SHA・データ版/SHA・地区別nと不足/欠測・統計表・図版HTML/PDF・監査ログ・SHA ZIPを別資産に保存。非公開点データと個別座標は公開GitHubに置かない。Google Drive既存GeoAI Platform/C_series/LIT開発へ保存し、Master Catalog登録・再取得回読後に研究責任者ゲートで停止。

**禁止**：K3回帰/CV fit、科学的Formula ADOPTED、旧A05行Run遡及、正式原単位DB/Knowledge Core/Viewer改変、shadow稼働。