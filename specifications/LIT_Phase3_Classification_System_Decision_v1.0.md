# LIT分類体系の用途別区別 — 設計決定 v1.0
2026-12-23｜ユーザー明示判断｜P6-01・P6-03横断

## 決定
**AE景観区分15区分はLIT 1用。土地利用景観区分16区分はLIT-ES用。**
二者は同じ分類体系の旧版・新版ではなく、**目的・定義・実装上の所属が異なる独立分類体系**である。
- **LIT 1 / AE景観区分（15）**：AlphaEarth由来の景観表現を識別・解釈する体系。実Knowledge Coreの`class_dictionary`は大分類5・中分類10・細分類15で、`class_indicator_candidate`1275行は未承認候補。
- **LIT-ES / 土地利用景観区分（16）**：ES評価の機能・対象面積・用途対応のため、景観区分と土地利用/施設情報を参照する別体系。施設農業の区別を含む。ESの分類番号とAEの細分類番号は自動互換とみなさない。
- **共通Data Core**：二者の地物・データを独立した分類体系参照として保持。原資料の年月・空間単位・用途を混同しない。
- **Knowledge Core**：概念と分類関係を別ID空間で保持。表示ラベルだけによる同一判定を禁止。
- **Viewer / ResearchContext**：`classification_system_id`と`classification_version`を分離して扱い、必要に応じ双方を併記。15から16へ自動的に翻訳しない。
- **Crosswalk**：対応が必要なときのみ、根拠、変換条件、空間単位、版、未対応・部分対応・一対多関係、人間の判断を付した独立資産として管理。未検証の写像は`candidate`または`not_established`。
- **EN-03 K1**：2026-12-23 Mac実機検証はLIT 1 AE景観細分類22（大3/中2/細22）に関する辞書検索であり、LIT-ES 16区分へ結合できたことを意味しない。実DB検索PASS・原単位参照PASSを維持するが、分類対応の検証はHOLD。

## 推奨の論理名前空間（新ID採番は実装前に既存登録確認）
- 表示用名称：`LIT 1 — AE景観区分（15区分）`
- 表示用名称：`LIT-ES — 土地利用景観区分（16区分）`
- データ契約：`classification_system_id`、`classification_version`、`class_code`を必須の別属性とする。
- 既存の`Fine15`、`Small10`、`Major5`、`PR03_FieldLegacy`、ESクラスID等を改名・上書きしない。ここでは新しい識別子の実値は確定しない。

## 受入条件
1. Viewer選択がLIT 1 AE15かLIT-ES LU-Landscape16のどちらかを明示する。
2. 体系・版・class_codeの完全キーで検索し、コード数字・名称の一致だけでjoinしない。
3. 未検証Crosswalkを承認済みと扱わない。
4. Mac K1のAE15辞書検索とES16評価結果は、双方の正本を変えず並行利用できる。
5. 既存P6-01 v0.2で「AE2017 10m・16景観型」と一体表記された箇所、およびP6-03 v0.1の「16景観型」は、本決定の体系別区分を優先して解釈する。過去版は改変せず訂正履歴として保存する。

## 変更範囲
本書は仕様上の区別の明文化のみ。GIS、SQLite、係数DB、AE15分類、ES16分類、既存計算・評価・Viewerコードを変更しない。分類間Crosswalkの新規実装・科学的検証は未着手。

## 参照
- `LIT_Master_Catalog/README.md`・`MANAGEMENT_POLICY.md`
- `specifications/LIT_Phase3_P6-01_Common_Contract_v0.2.md`
- `specifications/LIT_Phase3_P6-03_Knowledge_Graph_v0.1/DESIGN_JA.md`
- `specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_REAL_INTEGRATION_ACCEPTANCE_20261223.json`
