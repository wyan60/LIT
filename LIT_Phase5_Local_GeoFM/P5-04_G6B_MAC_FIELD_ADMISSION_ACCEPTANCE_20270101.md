# P5-04 G6-B Mac実機属性別候補抽出結果（2027-01-01）

Issue: https://github.com/wyan60/LIT/issues/80

## 研究責任者提出の実行証跡

環境：MacBookPro14 / lit_p5_mps. 実行：`python3 p5_g6b_field_admission.py`.

```json
{
 "run": "P5-04-G6B-MAC-FIELD-ADMISSION-01",
 "time_utc": "2027-01-01T13:42:46.762327+00:00",
 "g5_source_run_time_utc": "2027-01-01T13:16:28.997532+00:00",
 "source_G5_folder": "/Users/w.yan16/LIT_P5_04_G5_INPUT_SCHEMA_AUDIT",
 "raster_bands": 92,
 "vector_assets": 12,
 "candidate_rows": 239,
 "science_status_counts": {
  "CONDITIONAL": 23,
  "EXCLUDE": 52,
  "HOLD": 164
 },
 "approved_rows": 0,
 "problems": [],
 "decision": "FIELD_LEVEL_CANDIDATES_PREPARED_NO_SOURCE_RIGHTS_OR_SCIENCE_ADMISSION_NO_LEARNING"
}
```

候補合計 23+52+164=239。**Mac実行自体の結果は正常（problems=[]）**。G5の最新版 2027-01-01T13:16:28.997532Z を参照。学習承認ゼロ。**239件は元CSVの個別レコードを本セッションで直接回読して確認したわけではなく、ユーザー提出のツール実行概要。**

## この結果の判定

- `CONDITIONAL=23`: 技術的・原理的に独立学習候補になりうるが、観測年・適用域・利用権利などの確認は別。
- `EXCLUDE=52`: 既存のAE、H27分類などの学習禁止項目や派生PCなどを投入候補から除外する規則。内訳は属性別CSVの回読前には断定しない。
- `HOLD=164`: 元資料の時点、派生変数の独立性、社会・制度値の観測意味、文字資料の空間支持・権利等の検証待ち。異常や欠損164件という意味ではない。
- 科学的採用0、モデル学習更新0。実データへの本学習はまだ未開始。
- G4 24/24 Mac SHA、G5 6/6 raster + 12/12 vector SHA/schemaは既にPASSしており無駄な再検査をしない。

## 次の実務処理（G6-C）

1. Mac生成済み `~/LIT_P5_04_G6B_FIELD_ADMISSION/G6B_FIELD_ADMISSION_CANDIDATES.csv` の**集計・判定列を確認**し、23 CONDITIONALを元データ名とバンド名ごとにリスト化。現時点では23件の中身を想像しない。
2. HOLD164をソース・未解決理由・時点の観点で集約し、特に独立複合系の建物形状と2021筆地への制約を切り分ける。
3. EXCLUDE52は学習入力に含めず、用途別に事後評価と破棄ではなく別管理。
4. 条件付き候補の科学・権利・時点審査後、自然→複合→文字の入力契約を確定。承認のない実マルチモーダル学習をしない。

注意：現物CSVおよび`SUMMARY.json`の取得・独立SHA再検証はこの会話では未実施。Mac実行と外部自律Agentの起動を混同しない。Phase3/4凍結資産は無変更。
