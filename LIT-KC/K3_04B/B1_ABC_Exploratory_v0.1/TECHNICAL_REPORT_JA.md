# K3-04B B1 — C11 ABC代表地区の探索的空間自己相関（2026-12-28）

**判定**：EXPLORATORY_SAMPLE_QA_PASS / REGIONAL_SCIENCE_HOLD / MODEL_NOT_FIT

## 原本と条件
C11の既存3代表地区ポリゴン（A西部台地、B北東部台地、C南部谷戸）を再利用。原典: [GitHub GeoJSON](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/terrain/C11_Terrain_RepresentativeRegions.geojson)、原典Git blob SHA `26fe35678a7910066ad43b0f8d2955cb192bd0b1`。今回の解析環境に座標を再構成したGeoJSONのバイト内容は原典Git blobと同一ではないため、**原本バイトSHA検証とは記さない**。元頂点座標を保持し新しい地域境界を推定・描画していない。元C11のABCは著者が便宜的に選んだ代表地区であり、厳密な地域区分でも全域分割でもない。

2017年K3-01 GEE限定標本の重複除外1440固有10mセル（Private Drive原本）をEPSG:32654の中心座標でポリゴンに割り付け。各地区外はOUTSIDEとして別管理。

| 地区 | 有効標本セル | Fine15種数 |
|---|---:|---:|
| A 西部台地 | 187 | 13 |
| B 北東部台地 | 111 | 13 |
| C 南部谷戸 | 112 | 14 |
| ABC外 | 1030 | 15 |

## 空間自己相関（8最近傍・均等重み、499回置換）
| 地区 | NDVI | PC2 | PC5 | PC10 |
|---|---:|---:|---:|---:|
| A | .131828 | .378329 | .175442 | .105194 |
| B | .217191 | .441455 | .053037 | .043733 |
| C | .201672 | .357043 | .531427 | .077320 |

A PC10 p=.006、B PC5 p=.244、B PC10 p=.338、C PC10 p=.064。その他の掲載値の置換p=.002（499回置換での分解能下限）。**地区間の近傍実距離と点密度が異なるため、Iの数値差は地形の因果効果や地区間差の正式検定ではない。** 今回のPC5についてCの強い局所類似性とBの弱い相関は研究仮説候補とする。

## 境界感度・半分散
元ABCの内側50/100mの標本数：A=158/134、B=87/69、C=95/77（基準はA187/B111/C112）。地区境界を結果に合わせて修正していない。距離帯別・東西/南北方向別半分散は30ペア未満をHOLDとしてPrivate集計CSVに記載。これらは限定抽出セルでの探索的統計であり、全167245セルの地形区分・空間自己相関ではない。

## 保存
- [Drive PDF（2ページ）](https://drive.google.com/file/d/1oG1ANVTGoyu4SmwEmtiZrTHLdfTKR0lJ/view)
- [Drive図版埋込HTML](https://drive.google.com/file/d/1fSZTayVQUv-x9ZqkjnTAYSyIR-MeUOjB/view)
- [Drive集計CSV](https://drive.google.com/file/d/1OmcnoErZvufi1bn-QYYP9DFk9-GABa52/view)
- [Private成果ZIP](https://drive.google.com/file/d/1UVgKRaRMnRWbm0GZEzFqpon8hILyLQxQ/view) 272249 bytes, SHA256 `c8a52771760aba3deeccfa47b1fc32a685287e0048a895e4a51e7afa9abdda43`、ZIP CRC PASS、Drive metadata SHA/size一致。ZIP内に元頂点再構成GeoJSON、個別集計CSV・検証コード・MD・図版HTML/PDF・SHA256SUMSを保存。限定標本そのものは別Private原本を参照（ZIPに含めない）。

## HOLDと次ゲート
地域別**母集団167245セルのn/NDVI/PC分布未取得**、ABCが恣意的な代表地区であること、地区ごとの8近傍の物理距離と密度の差、半分散ペア不足、境界感度での統計値再計算、地形因果、K3回帰/CV推定・科学的Formula正式採用はHOLD。次工程はB2で地域境界感度（内側50/100m）のMoran/半分散の再推定、または全域で客観的地形区分を定義するB3への進行判断。元GEE Asset・旧A05・正式原単位DB/Viewer・shadowを変更しない。
