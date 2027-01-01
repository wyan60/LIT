# P5-02 Physical13 の独立性・C11下流系譜の追跡 v0.1

Run: P5-01-RUN-20270101-DEMLINEAGE02
Date: 2027-01-01
Evidence base: GSI DEM5A source/processing code plus C11 2026-12-09 terrain dataset design and T4b registration.

## 新しい確認
C11研究設計記録 `20261209_T4_terrain_dataset_design_and_audit.md` の原記述で、Physical13は「90%条件版の32バンドから抽出」と明記される。収録13変数は標高・傾斜・Eastness・Northness、TPI50/150/500、ElevationSD50/150/500、SlopeSD50/150、TR150/500。ユーザー承認済みの独立Local GeoFMはLIT-AEとGlobal GeoFM由来の教師/重み/既存埋め込みを使わない。研究記録上、Physical13は **C11地形32変数からの抽出** であり、H27土地利用ラベルと自然/人工地形区分の組み合わせから生成したT4合成属性とは分離されている。
ただし独立原本のPhysical13を実測した前段確認と、このコードにある変換中間処理がすべて同一版であることの証明は異なる。C11_T4_build.pyの元スクリプトは公開リポジトリからまだ取得できていないため、原ソースのコード読取で13抽出を再実行・検証したとは記載しない。

## 既存証拠
- C11_DEM_build.py：DEM5A-20250620名の二ZIPをGML抽出、UTM54N 5mへbilinear変換、1000m buffer。
- C11 2026-12-09 T4設計記録：90%条件32 bandから物理13を抽出。T4は別に自然地形・人工地形・土地利用構成を加える。T4b登録はPhysical13 10m/100mを13-bandとして登録した。
- 今回の新しい発見として、C11における「地形物理13」と「分類由来・地物由来のT4合成属性」の混同リスクを明確化。
- EPSG:6668の座標系名称は国土地理院の2025年の基準変更後にJGD2024へ改称。以前のJGD2011表示と同じコードの名前が変わっている場合がある。測量年とCRSラベルは別。
- 2025-06-20はDEM5Aの元ZIPファイル日付で、2015年の地表観測事実ではない。

## 判定と次工程
Physical13を研究素材として採用済み、非AE/非GlobalGeoFMのT0候補として保持。独立学習の正式実行採否・時点適合性・地形変化・元DEM測量日・権利はHOLD。H27土地利用分類・自然/人工地形の既存分類・T4合成属性・2017AEは自動T0入力へ流入させない。今後はC11_T4_build.pyの実体所在、元DEM二ZIPの個別metadata/surveyDate、活動コア別の有効マスクを選択監査。Phase3/4不変更。
