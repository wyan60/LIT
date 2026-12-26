# LIT-VALID G2-04 S08：NDVI–炭素密度・AE特徴量の文献スクリーニング
2026-12-26｜文献初期検討｜既存EN01・AE15/ES16・原単位DBを変更しない

## 研究問題
M0（従前H27土地利用別一律NID係数）は新規モデル候補から棄却し、歴史的比較値として保持。M1はNDVIに基づく植生指標・炭素原単位候補。M2aは既存G2-04 S06のAE-PC2/5/10によるNDVI説明モデル、**炭素推計式ではない**。M2bはNDVI＋景観別AE特徴量で炭素密度を予測する将来候補であり独立した炭素参照標本を必要とする。

## 文献と適用判定
|文献|研究上の根拠|LITでの状態|
|---|---|---|
|[Lee et al. (2024), urban settlement carbon, LiDAR + Sentinel-2](https://doi.org/10.1016/j.ufug.2024.128239)|Urban tree carbon calibration using structural and spectral predictors; reference field/allometry|METHOD_RELEVANT_COEFFICIENT_TRANSFER_HOLD|
|[Developing General Equations for Urban Tree Biomass Estimation with High-Resolution Satellite Imagery (2019)](https://www.mdpi.com/2071-1050/11/16/4347)|NDVI-biomass relationships depend on vegetation traits and analysis support (crown vs site)|METHOD_RELEVANT_NEEDS_STUDY_SPECIFIC_COEFFICIENT_AUDIT|
|[Spectral saturation in the remote sensing of high-density vegetation traits (2023)](https://doi.org/10.1016/j.isprsjprs.2023.03.010)|NDVI saturation and high biomass limitation|CONCEPTUAL_RELEVANT_NO_LOCAL_SATURATION_PROOF|
|[Li & Moran (2014), survey of forest AGB estimation](https://doi.org/10.1080/17538947.2014.990526)|Reference samples, remote sensing variables, algorithms, uncertainty, saturation|METHOD_RELEVANT|
|[Urban carbon storage of tropical trees by terrestrial LiDAR (2019)](https://doi.org/10.1016/j.ufug.2019.126387)|Urban-tree specific allometry; avoid universal transfer of forest models|METHOD_RELEVANT_DIFFERENT_BIOME|
|[IPCC 2006 AFOLU Vol 4 Chap 5 Cropland](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/4_Volume4/V4_05_Ch5_Cropland.pdf)|Annual harvest versus perennial woody crop biomass carbon; soil pool distinct|SCOPE_REFERENCE_NOT_LOCAL_COEFFICIENT|

## 主要判断
1. 植生の分光特性（NDVI）は木本の幹・枝炭素量・草本の収穫動態を直接測定しない。NDVIからバイオマスへの写像は対象植物群、季節、樹冠単位・地表面積単位、較正標本に依存。
2. 都市住宅地の植木・屋敷林は、森林統計の適用外でも炭素を保持し得る。Lee et al.(2024)は森林インベントリを基準に都市樹木の分光・構造情報で補正する研究。ただしLiDARを用いるためAE-PCAによる同等精度は未検証。
3. NDVI飽和は既知の機構だが、藤沢のS03/S06で飽和が起きたことの確証はない。
4. **現段階で他地域の回帰係数をLIT原単位DBへ採用しない。** 植生タイプ、炭素プール、面積単位、対象年・空間解像度、参照値取得法、精度、地域外移転可能性を評価した後で候補化する。
5. 施設農業は収穫される作物の地上部バイオマスを土地の持続的ストックとして算入せず、土壌ストックを独立に維持。多年性木本植生を一般的にゼロ扱いすることはしない。

## 候補モデルの科学的定義
- M1: `C_vegetation = area × f(NDVI, vegetation_type, carbon_pool, reference_model)`。NDVIだけで種・木本/草本が確定するわけではないため分離条件が必要。
- M2a: `NDVI = f_i(PC2,PC5,PC10)`（既存S06）。観測NDVIそのものは変えず、説明性を追加。炭素密度に対する独立した予測改善は主張しない。
- M2b: `C_density = g_i(NDVI,PCs)`。炭素参照値と空間分離検証を揃えて初めてM1対M2の精度改善を検証できる。

## 次ゲート
（A）森林（AE3/7-1）と住宅内樹木（AE0-1/0-2/9-1/9-2）の炭素プール・分母・既往原単位定義を対照。
（B）利用できる既存炭素参照データの所在とライセンスを選択探索。
（C）係数移植の可否を判定。**本工程は原単位採用ではなく文献証拠整理**。
