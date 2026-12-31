# P4-G3 v0.4 — A03/A05原本による施設農業の地域別shadow感度再現

2026-12-31 / NON-DESTRUCTIVE TECHNICAL CROSS-ARCHIVE PASS / SCIENCE HOLD

## 回収・実行
ChatGPT Private Libraryから以下の原ZIPを実体回収し、内部PR04 CSVを展開して直接照合した。
- `ES-M02-A03_PRIVATE_productivity_v0.1.zip`（既存GIS生産性診断、Z03・class16・Z03_class16・GH50/75ポリゴン別のPR04低中高を収録）
- `ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`（`parallel_totals_PRIVATE.csv` を独立の保存物として参照）
両ZIPのSHA256・サイズは成果の `PARENT_ARCHIVE_REGISTER.csv` に収録。元GeoTIFF・栽培面積は再計算していない。

## 結果
施設農業GH-A/B屋根・建物投影代理面積は元精度で **198,824.28131445945m² = 19.882428ha**。既往v0.3の19.8824haは丸めた表示。
- PR04_GH_low : **387,707,348.56319624円/年**（3.87707349億円）
- PR04_GH_standard : **610,390,543.6353905円/年**（6.10390544億円）
- PR04_GH_high : **874,826,837.7836215円/年**（8.74826838億円）
- 高低差 **487,119,489.22042525円/年**（4.87119489億円）。仮説的係数の幅であり実損益の変動幅でも統計的予測区間でもない。
- Z03: 評価対象11/32ゾーン。中位上位は Z03-7=1.7211億円、Z03-8=1.4889億円、Z03-13=0.8090億円、Z03-9=0.7450億円、Z03-6=0.7088億円。
- GH50の正値対象664/7,255ポリゴン、GH75は685/7,264ポリゴン。16景観型別の対象はPR04の「施設農業」相当1景観クラスに集約（分布の主な地域差はGH-A/B代理面積による）。
- A03のZ03・GH50・GH75の各3系列集計総額と、別保存A05の `parallel_totals_PRIVATE.csv` は **9件すべて許容差0.001円以内**で一致。
- Z03×class16、16景観別集計もA03中の保存原値を再計算・記録。五つの空間集計系列の面積・係数比など **17件の否定/整合試験PASS**。
※ PR04の低・中・高係数1,950/3,070/4,400円/m²/年は既往仮説に基づく診断候補であり科学的採用済みではない。

## 成果の実体
`LIT-P4-G3_ROI_Spatial_Sensitivity_v0.4_20261231_PRIVATE.zip`（122,356 bytes）、SHA256 `468026ca299c43029e1fa9470a7a8c95e5ef83ce41085f5978bc0260de2b9e20`。
内容：A03を参照した`PR04_SPATIAL_DISTRIBUTION.csv`、集計レジストリ、17試験、親ZIP SHA、再現コード、自己完結型図版HTML（SVG図埋込）、図版原本SVG、Markdown、PDF（ローカル描画確認）、SHA256 manifest。
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/` / file ID `1yfp98NVZ9NdI7CREVzC534NL7YcQRz1d`。保存→実ファイル再取得→SHA256/実バイト一致PASS。ZIP CRCと内部manifest照合PASS。

## 未解決・明示的HOLD
(1) GH屋根代理と実際の作付/栽培/稼働面積の差。(2) 係数の作物構成、適用地域、年次、承認状況。(3) 原本のRaster・ポリゴン基礎GIS再処理を今回行っていないこと。(4) 独立した生産実績との科学的精度検証。(5) 正式LIT-ES PR04評価・原単位DB・Frozen RC8への反映。これらは **NOT APPROVED**、自動補完しない。

## 次工程
P4-G3で用意したPAQT証拠登録と、今回確認したZ03/景観別候補面積を継承し、時点別・施設能力別の証拠が追加可能なら登録する。新しい科学的推計を作らない場合も、現在の登録系譜を用いた指標の説明責任・空間分布の意味づけを評価する。
