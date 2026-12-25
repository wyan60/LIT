# G2 科学的検証・用途限定判断 2事例の研究責任者確定記録 v1.0
2026-12-25｜Decision IDs: G2-DR-AE71-001 / G2-DR-EN01-001
**判定者：研究責任者（ユーザーが「この２点、２事例、このように結論をつけましょう」と明示）**
**判断対象：現行LIT-ES概略評価への利用適合性。技術的整合、独立科学精度、NID正式土地カテゴリー認定は区別。**
過去のG2-02/03証拠棚卸し・HOLD記録は上書きせず、この判断を追補する。

## 共通原則 — 目的依存・AE→ES評価連鎖
開発はAE→ES。検証は先にESの目的・結果・要求水準を定め、AE区分の曖昧さがその結果に与える影響を調べる。真値が不明だから全検証をHOLDとせず、検証できた部分は明示的にPASS。影響が小さいと研究者が判断した課題は、その根拠・再検証契機を記録して用途限定で受容。すべてのAE景観区分を独立の正解率で承認したわけではない。

## Decision AE71 — 現行分類維持とES用途での曖昧さの許容
- 対象：AE7-1「斜面樹林優勢型」と谷底草地・林縁に関する景観境界。C12南部C地区の分析。
- 根拠：C12 5d 13,959格子、AE71 1,598格子。畑との重複106格子（6.63%）。谷底候補24格子＝5条件安定16、条件依存4、非該当4。2026-12-12の研究責任者正式判断で景観区分の維持、格子修正0、検証方法と候補台帳の保全が承認された。
- 判断：**現行LIT-ESの概略評価にはAE71境界の曖昧さを受容して利用してよい**。理由：現行指標は斜面林固有の生態的意義・機能・価値を直接評価していない。局所の境界調整に追加投入しても今回の評価目的に対する改善見込みは限定的である、という研究者の判断。
- 注意：分類全域の独立精度や森林面積由来EN01への影響を定量保証したわけではない。24格子は地域の全林縁ではなく条件付き検証候補数。C12の元分類をそのまま保持する。
- 再検証契機：斜面林固有の生物多様性・谷戸水循環・斜面保全などを評価する場合、森林炭素の面積影響が重要な場合、より高い正確性が必要な用途に転換する場合。
- 事例判定：**FIT_FOR_PURPOSE_ACCEPTED / CLASSIFICATION_ABSOLUTE_ACCURACY_NOT_ESTABLISHED**。

## Decision EN01 — NID森林原単位の現行用途への限定採用
- 対象：郊外残存樹林を含む森林・水田の炭素ストック（EN01、t-C）。郊外残存樹林は街路樹・剪定管理された公園樹木より森林型の樹林構造に近く、林班区分や林齢・材積等の個別森林簿データはない。
- K14既存推定29,085.99 t-C、新規A04診断29,089.26 t-C、差3.27 t-C＝旧値比約0.01124%。A04計算コードはK14の森林・水田のvalue_idに対応した同じbaseline原単位を用いている。
- 検証の結論：**計算・空間配分・集計の整合性PASS**（この極小差は有用な検証証拠）。ただし0.01124%は**二計算系列の相対差**であって真値誤差でも異なるNID年版間差でもない。
- 用途判断：研究責任者は**現行の地域全体炭素ストックの概略評価に、NIDの森林系原単位を用途限定で採用することを許容**。林班のない市街化調整区域の残存樹林であることを適用条件に記録し、他の用途の無条件精度認定を行わない。
- 残存不確実性：原単位の年版・樹種/林齢/材積等、森林分布のデータ年次、管理・地域差、地下部/土壌など炭素プールの定義、独立した現地観測の不足。個別林分の精密な炭素認定やクレジットへの適用は別水準の検証を要する。
- **重要な区別**：K14対A04のEN01ストック比較と、EN02の2012NID系対2024NID系の年間吸収原単位版差は異なる話題。K14は計算系/既往環境評価の内部参照名であり、K14＝2012NID、A05全体＝2024NIDと無条件に同定しない。
- 事例判定：**COMPUTATION_SPATIAL_REPRODUCIBILITY_PASS / NID_FOREST_COEFFICIENT_FIT_FOR_PURPOSE_ACCEPTED / EXTERNAL_ABSOLUTE_ACCURACY_NOT_ESTABLISHED**。
- 原単位レコードの承認属性自体は変更しない。今回の採用は個別用途についての研究責任者判断であり、原単位の全面的科学承認ではない。

## 判断の性質・Knowledge Core連携
この2事例を、Evidence→Alternatives→Risk/Impact→Intended Use→Human Decision→Review Triggers のDecision Recordとして登録する。既存C12研究判断、A04コード/Run、G2-03技術検査、K14/A04差の補遺とのリンクを保存。実物ZIP/原典はマスター所在を参照し複製せず、原本GIS・係数・Viewerは変更しない。

### 参照資料
- C12 5e正式判断：<https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/EV1a_5e_Forest_Validation_Final_Decision_20261212.md>
- C12 5d定量結果：<https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/EV1a_5d_YatoBoundary_Results_v01.md>
- A04実装：<https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/evaluate_environment.py>
- G2-03判定補遺：<https://github.com/wyan60/LIT/blob/main/reports/LIT_G2_03_EN01_Purpose_Scoped_Decision_v0.1_20261225/DECISION_ADDENDUM_JA.md>
- G2プロトコル：<https://github.com/wyan60/LIT/blob/main/reports/LIT_G2_Scientific_Validation_Protocol_v0.2_20261225/G2_VALIDATION_PROTOCOL_JA_v0.2.md>

![用途依存型2事例の判定構造](DECISION_OVERVIEW.svg)
