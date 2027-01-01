# LIT Phase5 G7 実行報告

Run G7_20270101_233230_51608616 | 2027-01-01 JST | 技術候補・科学採用 HOLD

lit_p5_mps の PyTorch 読込が Xbyak error 11 で異常終了。G7-4 は既設 Anaconda PyTorch 2.2.2 の CPU で実行。G7-2 は既設 lit の Shapely を使用。指定ホーム直下への書込が拒否されたため、隔離ワークスペースの非公開領域に保存。

G7-1 1.64秒 / G7-2 4.05秒 / G7-3 0.73秒 / G7-4 3.36秒

非公開計算原本 14 ファイル・49,410,605 bytes。制限付きの run 内 restricted/ に格納。ローカル manifest の SHA-256 は G7_RUN_MANIFEST.json 参照。

## G7-1 自然系入力

Phase2 の既存 ENV コピーを読み取り専用で使用。G4 の対象9ファイルの記録済み SHA-256 と G5 の検収を継承した。P5-03 の別 TIFF との画素同一性は未検証。

Physical13 13バンド、S2 10バンド、100 m LST 2バンドを保存。全選択バンド有効はそれぞれ 163,898、168,021、1,640 セル。10 m 群は同一アンカー、LST は独立した100 m 格子。

値、GDAL マスク、既存マスク重みを突き合わせ、非有限値と NoData を除外した。正当なゼロを保持し、S2 の PC1–PC3 を除外した。S2 20 m 観測の10 m 出力と LST の100 m 支持を来歴に明記した。

2017年 S2 L1C TOA は C11 の15日以上と Cloud Score+ 条件を継承。季節均衡は先行感度分析。LST 2016–17 の夏冬相対値は観測日偏りを含む。Physical13 は順序照合済みの b1–b13 で保持。各バンドの名前・支持と DEM 観測年は保留。

Physical13 の4象限で 32セルの除外帯を検証。訓練可能だった共通有効セルは各 108,237–109,911。後続の複合入力には、元の支持範囲単位で越境を遮断する別途の検証が必要。

![G7_NATURAL_COUNTS](G7_NATURAL_COUNTS.png)

## G7-2 建物・農地筆

H27 2015 建物 18,071件中18,061件、藤沢部分収録 PLATEAU 17,142件中17,134件、農地筆6,138件中6,138件の有効形状を使用。18件の不正・空形状を除外。

正面積の重複13,313組を暫定記録。うち IoU 0.5以上は11,766組。H27 の元IDに重複分488件があり、行の再追跡には既存の一意な feature_uid を使用。

H27 と PLATEAU の共通調査系譜を継承し、建物グループは H27 基準または PLATEAU 代替の一方を使う。欠落範囲は未観測。未対応 PLATEAU 4,448件を別実体とは判定しない。

PLATEAU 高さ17,007、地上階数12,472、用途コード17,142件を確認。屋根縁は地上輪郭と異なり、2025は製品年度。農地筆は2021公表／2020調製を記録し、特徴は形状のみ。

10 m セルと有効ポリゴンの正面積交差、セル中心から30 m以内の文脈を逆参照可能に保存。接触のみは面積配分から除外。Morphology24 と H27 土地利用ラベルは入力範囲外。

![G7_OBJECT_OVERLAP](G7_OBJECT_OVERLAP.png)

## G7-3 文字資料と G7-4 合成比較

文字資料はメタデータ契約を作成。私的 TXT 1,748行、XLS 1,661行、49語／16系列、Y06 の2イベント・12主張は既存記録の件数。2006-06-30 は付与日。語彙の分母と Y06 の Web 公開日は不明。

点・面・経路・地域・不明の合成試験5件に合格。面・経路・地域のセル固定、時点欠損、非合成入力の否定5件を拒否した。原文、座標、外部言語モデルの入力は0件。

合成64D Transformer は2層・4ヘッド。共通シード42、バッチ16、同一サンプラー、各60更新。96訓練窓・32除外・64保留窓。並べ替え最大差 9.54e-7、保留値摂動の隔離試験を通過。

見える保留窓は段階0.00301／同時0.00463／比較基準0.00200。盲検地域は段階0.60418／同時0.57876／比較基準0.52706。両方式とも両評価で無学習基準を下回った。盲検は学習時と入力可用性が異なる。

先行T0の17モデル・2,720更新では可視窓平均を上回らなかった。G7の実データ学習は0更新。研究上の性能や採否は未判定。実データの科学・権利承認が揃うまで Gate D は HOLD。

![G7_SIMULATED_COMPARISON](G7_SIMULATED_COMPARISON.png)

## 判断待ち

| Gate | Source | Required |
|---|---|---|
| A | Physical13 | Exact 13-band mapping/native support, DEM source epoch and clearance for this training purpose |
| A | S2 2017 | License/admission for stored TOA and 20m support; propagation of seasonal and mask limitations |
| A | LST 2016–17 | License/admission for separate 100m relative LST group, temporal coverage limitations |
| B | H27 2015 + PLATEAU 2025 | Purpose-specific rights; height/floors/usage ablation and survey epoch; common lineage |
| B | Fude2021 | Rights/admission for geometry-only use, 2020 preparation versus 2021 publication |
| C | Survey TXT/XLS | Private text/points, 1748 versus 1661 rows, assigned date, processing and purpose-specific rights |
| C | Lexical register | 49 terms/16 series; confirm denominator, scope/rights, encoder admission |
| C | Y06 | Source and web publication status; route/region scope and event validity, original text rights |
| D | Multimodal pilot | Written per-source rights and scientific admission, approved text encoder, fold support isolation and restricted checkpoint location |
| D | Research release | Separate publication authorization for real sources, data and weights |

## 参照

- [正式指示書](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G7_OVERNIGHT_AGENT_HANDOFF_RUNBOOK_20270101.md)

- [C11/C12 再利用根拠](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md)

- [文字入力の先行記録](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-03_G1_HETEROGENEOUS_TOKEN_INTAKE_20270101.md)

- [空間ブロックの先行記録](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-03_G2_CONTIGUOUS_CV_20270101.md)
