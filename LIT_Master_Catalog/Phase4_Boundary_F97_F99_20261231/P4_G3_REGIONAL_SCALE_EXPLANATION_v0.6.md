# P4-G3 v0.6 — 地域集計の説明可能性・尺度限定検証

2026-12-31 / **TECHNICAL_TEST_PASS** / SCIENTIFIC_HOLD / FACILITY_LEVEL_OUT_OF_SCOPE

## 目的と範囲
研究責任者が明示した境界に従い、施設単位の実栽培面積、稼働、収量、売上の調査・評価を完全に除外。既存のA03/A05から再現済みv0.4 `PR04_SPATIAL_DISTRIBUTION.csv` とv0.5 `PAQT_SPATIAL_EVIDENCE.csv` を使い、**Z03地域集計レベルだけ**でPR04代理面積の分布と現行式が説明できる範囲を検証。

## 実データに基づく診断
11 Z03の正値GH-A/B建物投影代理面積の合計 **198,824.28131445945 m²**（19.882428 ha）。上位3ゾーンの構成比 **65.84358%**。HHI **0.18828499**（有効ゾーン数1/HHI = **5.3111**）、Gini **0.55223350**。これらは対象ROIの候補面積の分布指標であり生産性指標ではない。
固定係数1,950/3,070/4,400 JPY/m²/yearを各ゾーンに同じように適用すると、各ゾーンの評価額比率と順位は代理面積比率と順位に一致（数学的恒等関係）。候補値を変えても地域集中度は変化しない。GH50/GH75は代替空間集計単位で、加算対象ではない。
地域別生産性の違い、道路/土地制度が分布を因果的に決定したか、実生産量、個別施設単位の評価は**計算からは導けない**。最後の個別施設評価は追加研究対象ではなく、LITの**範囲外**。

## 作成物・検収
- `Z03_REGIONAL_EXPLANATION.csv`：11 Z03ごとの代理面積と比率。
- `SCENARIO_INVARIANCE.csv`：11 Z03 × 3仮説候補、地域シェアが一致することを記録。
- `KNOWLEDGE_CLAIMS_WITH_BOUNDARIES.csv`：技術的な事実、恒等式、仮説、範囲外の区別7件。
- Python再現コード、入力SHA、16件の規則・否定試験、元SVG図2枚、単体で閲覧できるSVG埋込HTML、MD、PDF。
- PDFはローカル描画し日本語を目視確認。HTMLはSVG2枚を内部に直接含み画像外部参照なし。ZIP内部SHA256とCRC PASS。
- 科学的正式係数採用・原単位DB更新・新規GIS処理・既存RC8改変 **0件**。

## 公式保存と回読
`LIT-P4-G3_Regional_Scale_Explanation_v0.6_20261231_PRIVATE.zip`、**19,699 bytes**、SHA256 **b03599409e556089db311a16724fa81cae2c2ca11ebd7c757a5810f5d569a95a**。
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`、file id `14vrVOdb1UDm96FsHSGlzz-CySDdU0sRN`。アップロード→再取得→SHA256一致と `cmp` 実バイト一致PASS。

## 残るG3課題
実行可能な範囲で、地域集計・景観構造・土地利用の説明関係を既存登録IDと出典で横断すること。根拠がない道路アクセス・制度因果は仮説のまま維持する。科学的妥当性を承認すること、個別の施設実績を調査することは、この技術工程に含めない。G4 GUI統合は別工程。

[Parent P4-G3 Issue #74](https://github.com/wyan60/LIT/issues/74)
