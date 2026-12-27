# Knowledge Core Design_15 v0.1 — 36評価系列の既存計算系譜ゲート

2026-12-27｜読み取り専用の接続確認｜研究責任者の検収待ち

## 対象と結果

基本12指標／A05の27評価変種／A07・A08追加9系列について、既存 `INDICATOR_36_VARIANT_CROSSWALK_20261226.csv` と `LIT-KC/Design_09/PUBLIC_METRIC_CROSSWALK.csv` の `metric_key` を照合。

| 確認対象 | 件数 | 結果 |
|---|---:|---|
| 全登録系列 | 36 | 36件の一意キーを対象 |
| Design_09と一致するA05変種 | 27 | 27/27一致、工程・単位・分母の文書上の系譜を継承 |
| Design_09に未掲載のA07/A08追加系列 | 9 | 原カタログに記録あり。Design_09レベルの系譜監査は未実施 |
| A05の行単位 value_id/rule_id/evaluation_run_id | 27 | 27/27でHOLD（原記録に一意な実行ID欠落） |
| G2-04 NDVI–AE-PCA候補モデル | 36系列の外 | Formula候補として別管理。炭素フローの認証済み直接式ではない |

新規対応表: `PHASE3_36_VARIANT_LINEAGE_GATE_v0.1.csv`。元の公開Design_09クロスウォーク・12/36系列カタログ・A05/係数DBは変更していない。

## 現行の構造と再利用方針

- Phase2景観Knowledge Core（辞書・根拠）、Phase3の原単位DB（定義・値・規則・適用・原典）を既存正本のまま再利用。
- Design_03の`kc_variable/kc_formula/kc_formula_io/kc_formula_applicability/kc_formula_asset_binding/kc_model_dependency/kc_external_key_bridge`の7表は**設計候補**。合成SQLite 7/7 PASSだがMac正本DB改変なし。
- Design_09の`evaluation_run/evaluation_result/lineage_evidence/result_dependency`も独立ストア用の**設計案**。A05の既往結果に`value_id/rule_id/run_id`を後付けで捏造しない。
- Design_12の25/25合成レシート検査は実原単位の科学的妥当性や、A05行実行認証の代替にならない。
- G2-04 `NDVI ~ PC2 + PC5 + PC10` はNDVIを目的変数とする**中間**の検証式。EN-01/EN-02で別の炭素密度/年間フロー式を採用する場合は別の検証・Formula ID・適用条件・Runを要求する。

## 追加9系列の扱い

`PR05_Municipal2015`, `PR06_Municipal2015`, `EN03_Households2015`, `EN03_Spatial2023Factor`, `EN04_SupportedGFA`, `EN04_ElectricCO2_Q1`, `EN04_ElectricCO2_median`, `EN04_ElectricCO2_Q3`, `PR03_NonfacilityResidual`。

この9系列はA07/A08の原カタログから検索可能だが、Design_09はA05の27変種だけを審査した。**未監査**は**不存在**や**行系譜不合格**を意味しない。原資料・Run・NULL・原単位・規則・年次の選択確認を独立に行う。

特に`PR03_NonfacilityResidual`は元からHOLD/NULLであり、K13-4の**確定済み計算法**を用いることと、未検証の数値を埋めることを混同しない。

## ゲート判定

**Design_15/T0 = 対応関係の文書監査 PASS（27/27＋後続9系列を識別）**。

**Design_15/T1 = 実値・依存・Runの現物系譜HOLD**。実行前の個別ゲートが必要:
1. A07/A08原本を直接取得し、SHA/内部manifest/数値・欠測を検査する。
2. A05/元係数DBとの実連結は保留のまま、出典と分母・年次の照合を実施する。
3. G2-04式を候補FormulaとしてID・対象変数・適用条件・根拠により登録する際も、原単位DBの正式承認に自動昇格しない。
4. 既存Viewerは無変更。36系列の基準／感度／旧版／HOLDとNID炭素フローの別系列維持を表示設計へ渡す。

## 完了範囲と制約

GitHubの公開台帳・設計SQL・レビュー記録を回読して新規文書監査を作成。今回A07/A08のPrivate ZIP、実Mac原単位SQLite、A05原本を新たに再取得・実行していない。新規科学的採否・登録係数の変更・Viewer接続なし。研究責任者ゲートで停止。
