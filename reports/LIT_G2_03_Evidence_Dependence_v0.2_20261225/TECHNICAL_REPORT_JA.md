# G2-03 AE景観区分判断とES炭素原単位の証拠依存性監査 v0.2
2026-12-25 / LIT-G2-PILOT-001 / **科学的妥当性はAE・ESともHOLD**

## 目的と参照資料
G2-02の4例のうち、AE7-1とEN01について、実際の原資料・実コードに戻り、何が検証できて、何が独立科学証拠ではないかを分離。公表可能な方法論を記録し、非公開評価総量はGitHubに転記しない。

### AE7-1（LIT-AE）
2026-12-12 C12 EV1a-5d/5eの実GitHub原資料を直接取得した。5d南部C地区では13,959格子を対象に5条件を比較。5e原24候補CSVの24 IDはすべて一意、`grid_id=grid_row*431+grid_col`が24/24一致。候補は**16安定・4条件依存・4谷底候補外**。
- [5e正式判断](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/EV1a_5e_Forest_Validation_Final_Decision_20261212.md)は、景観意味を考慮してAE7-1の名称・原分類を保持し、**修正0格子**とする研究判断を記録。
- [24格子台帳](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/data/C12_EV1a_5e_AE71_FinalReview_Register_v01.csv)の個別`review_status`は24件とも`not_inspected`。一方、正式判断の本文にはF01の3格子についてViewer画像の確認が記される。この2つは異なる種類の検証記録であり、個別の正誤が確定したと読み替えない。
- H27土地利用は2015年、AE/S2は2017年。谷戸候補は景観区分の独立真値ではなく、今回の判断は「改変の妥当性」の決定であって「全域分類精度の科学的承認」ではない。

### EN01（LIT-ES）
A04の[実計算コード](https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/evaluate_environment.py)と[RUN_MANIFEST](https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/RUN_MANIFEST.json)、Private環境性診断HTMLおよびG3 rc7内の評価メタデータを照合。
- 旧K14と新A04のEN01値の相対差は**約0.0112%**。これは空間割当の内部整合性を示す。
- 実計算コードは旧K14の`EN-01.value_ids`から森林・水田のIDを取得し、同じbaseline値から係数を求めて新空間配分へ使用する。**2つの近接した評価値は独立した原単位検証ではない。**
- 元係数の一次原典、地域への転用条件、実測に基づく外的妥当性は未検証。全国転用候補にとどめる。ストック(t-C)と年間吸収(t-CO₂/年)を混同しない。
- A04 `INPUT_MANIFEST`のbaseline SHA256は記録されているが、**今回その原本実体と一次出典を直接照合していない**。

## G2共通ルールへの含意
|検査|AE7-1|EN01|
|---|---|---|
|R02 内部整合|24候補格子のID/区分は整合|計算式・共有原単位の経路を確認|
|R05 時点|2015 H27対2017 AE/S2の差|原単位の観測時点と適用年は未確定|
|R06 独立証拠|地形・土地利用は独立の景観真値ではない|2評価系列が同じ原単位に依存|
|R07 代替・感度|5条件の分類候補の揺れ|元/新の空間配分の小差、係数感度は未実施|
|R08 用途|既存AE区分維持は合理的な方針判断|EN01は診断・探索用途に限定|

## 判断来歴の学術的要点
**「修正しない」という意思決定も記録対象**であり、科学的精度PASSと区別する。また**「複数の結果の一致」には、入力依存性・原典の独立性の検証が必要**。この2事例はKnowledge CoreのDecision Record設計に利用できる。

## 次の科学的検証（未着手）
- AE：2017前後の独立参照判読・層化標本設計。谷戸候補24格子からだけでは全域誤分類率を推定しない。
- ES：baseline係数CSV実体回収、値IDと一次原典の照合、森林・水田の測定対象・地域転用条件を確認。可能なら外部の同一定義観測と比較。
- 成果への「正確さxx%」等の未校正数値は付けない。AIと人間の工数削減率は未測定。

## 保存と検収状態
原本と詳細集計の判定レコード・6件Manifest検証をPrivate ZIP `LIT-G2-PILOT-001_v0.2_20261225_PRIVATE.zip`として保管。サイズ8,422 bytes、SHA256 `a328d7aa3f0ff22f0edad4f5a634204065de68eb3720aa3c76ae3e5c6dcb444f`。Private Library再取得後、ZIP SHA・CRC・6ファイルManifest照合PASS。
**G2-03研究責任者検収待ちで停止。GIS、Viewer、原単位、Knowledge Coreは未変更。**

![G2-03判断系譜](G2_03_EVIDENCE_PUBLIC.svg)
