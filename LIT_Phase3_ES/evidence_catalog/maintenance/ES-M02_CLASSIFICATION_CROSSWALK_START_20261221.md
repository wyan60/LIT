# ES-M02 第1工程：景観区分と土地利用区分の対応審査を開始

日付：2026-12-21。**区分の対応ルールの採用・16区分の確定ではなく、出典確認とレビュー台帳の初版。**

## 参照した既存成果

- **C11/C12の正式なFine15凡例**：[C12_Landscape_Legend_5_10_15_v01.csv](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/data/C12_Landscape_Legend_5_10_15_v01.csv)。15コードと採用済みC12解釈ラベルを本リポジトリの[対応審査台帳](../catalog/ES_M02_AE15_LU_CROSSWALK_REVIEW.csv)に転記（対象分類コードは30,71,72,40,21,22,50,80,1,2,91,92,60,11,12）。**C12原ラスタは書き換えない**。
- [C12検証総括](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/C12_Validation_Progress_Synthesis_20261212.md)：C11の分類は土地利用の単純な再分類ではない。C12でGeoFM元ラスタは維持し、対応しないからといって自動的に誤分類とは扱わない。
- [C12_FINE15解釈判断](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/data/C12_Fine15_Interpretation_Decisions_v01.csv)：AE1-2、AE5等の名称解釈改訂は元コードやラスタを変更しない。
- [C12市街景観検証](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/EV1a_6ab_BuiltLandscape_Integrated_Record_v01.md)：H27土地利用の参考コード（住宅201–205、工業215/216、農業施設220、道路303/304、水田101、畑102、森林103/104など）。この分類名はC12作業上の使用で、一次H27コード辞書との最終照合が必要。
- GH-A/B **286棟は施設農業の候補**、GH-C **29棟は暫定補完**。**315棟を温室の独立な確定真値と扱わない**。H27 2015、AE 2017、農地筆 2021、PLATEAU 2025年度整備という異時点問題を保持する。

## 対応表の判定方法

基本単位は**共通整合10mセルの原景観コード×H27土地利用コード×施設条件**。15景観×土地利用の直積を最終クラスとはしない。

| 対応状況 | 意味 | 処理 |
|---|---|---|
| MATCH | 用途と景観の解釈が評価目的に整合 | 元景観クラスを参照し、提案する派生クラスを維持するか審査 |
| PARTIAL | 複合景観で土地利用が部分的に整合 | 文脈属性・比率とともに用途別補正の要否を審査 |
| NON_MATCH | 用途・施設情報から追加の評価区分が必要 | 誤分類とは断定せず、独立根拠を確認して派生区分へ |
| UNKNOWN | 異時点、欠測、重複、用途不明 | 自動判定をしない |

**施設農業**は典型的な分離検討対象だが、GH候補であるだけで全セルの「施設農業」真値を確定しない。GH-A/B/C、H27土地利用220、屋根被覆率、面積、用途確認状態、施設ごとのIDを異なる属性として保持する。元AE6/AE9-2/AE1-2等を上書きしない。

現段階の[レビュー台帳](../catalog/ES_M02_AE15_LU_CROSSWALK_REVIEW.csv)は**Fine15の全15クラスを漏れなく列挙した出典目録**。H27コードとの個別ペア、`landuse_landscape_code`、`match_type`、`facility_overlay`は**意図的に空欄**。対応関係が実証されていないのに15行を機械的に16区分へ割り当てない。

## 次工程に必要な入力

1. C11固定10m景観図と、基準グリッドに整列済みH27土地利用図（元の凡例とNoDataを保持）。
2. 同一マスクでのFine15×H27土地利用の**実クロスタブ**、細分類ごとの土地利用比率、未割当セルの確認。C12 EV1aの共通有効格子167,114とC11の167,245格子等を混同しない。
3. GH-A/B/Cの施設位置・被覆・用途確認を含む根拠、および16番目の区分の判断規則（確認・候補・未確定を分離）。
4. 採用する**16区分の正式なコード・表示名・優先ルール**。定義の承認前に土地利用景観区分図を自動生成しない。

## 空間処理設計との接続

区分図確定後は[ES-M02並列評価設計](ES-M02_SPATIAL_EVALUATION_ARCHITECTURE.md)どおり、同じ10m分類から①Z03地域カルテ集計、②同一区分の連結による同質ポリゴン化を**独立に**行う。Z03の境界でポリゴンを切断しない。

原典・ローカルラスタ・非公開の用途データはGitHubに移さない。今回の台帳は派生データを作るための**判定前の目録**である。

## 2026-12-21：C12 Fine15×H27クロス表を展開

[C12 Viewer v02に保存された実カウントの検証・考察](ES-M02_FINE15_H27_QUANTITATIVE_REVIEW_20261221.md)を追加。[全405ペアのセル数・構成比](../catalog/ES_M02_FINE15_H27_CROSSTAB_167114.csv)と[類型別主用途構成](../catalog/ES_M02_FINE15_H27_DOMINANT_PROFILE.csv)を保存。Fine15 15類型×H27 27コード、共通有効167,114セルと一致。これは**元格子からの独立再抽出ではなくC12 Viewer登録値の再展開**。土地利用景観16分類の判定ルールは未確定のまま維持。
