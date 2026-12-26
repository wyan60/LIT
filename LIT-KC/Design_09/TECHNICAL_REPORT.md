# LIT-KC Design_09 v0.1 — Evaluation Result Lineage Contract

2026-12-26 | A05 × 上流原本4系列の検証・非破壊設計 | **科学的採用HOLD**

## 要旨
A05原本392,877行・27変種と、A02/A03/PR03訂正版/A04の実ZIPをマニフェストSHAで照合した。**27/27変種で工程由来と分母・単位を原本から回読**した。上流A03等の設定に原単位`value_id`が現れるケースを確認したが、A05の各評価行がどの値・式・Runを選択したかは原本に直接IDがないため、**行単位の関係はすべてHOLD**。この区別を保持したまま、将来評価Runの必須系譜契約を設計した。

## 1. 実原本検証
- A05 16,727,397 bytes、SHA `79c3ff76…0199f`。A02/A03/PR03/A04原本ZIPのSHAはA05 `workflow/INPUT_MANIFEST.json` と全件一致。
- 原本SQLiteの`metrics`27、`values_long`392,877、単位14,551。各変種で14,551行。数値あり103,352行、欠測289,525行。NULL≠0。
- `series + unit_id + metric_key` は旧A05の自然キーだが、変数定義の版・A05原本SHAが別途必要。
- 上流工程別: A02: 5, A03: 8, PR03 v0.1.1: 1, A04: 10, K14 archive: 3。`source`はDBの`data_sources.source_id`とは違う。

## 2. 27変種の実証の階層

| Level | 確認できる内容 | 正式系譜状態 |
|---|---|---|
| STAGE | A05各変種の上流工程、分母、単位 | DOCUMENTED |
| CONFIG-ID | A03 scenario、PR03訂正版、A02のレート参照等の設定に現れた値ID | CANDIDATE／候補 |
| ROW | A05評価行が特定value_id / rule_id / set_idを採用 | **HOLD** |
| RUN | A05評価Runと上流係数選択の再現可能な一意連結 | **HOLD** |

A02の3%・5%・7%はシナリオパラメータであって5%固定登録値の別value_idではない。EC01は路線価由来の凍結相対価格面を再利用し、地価回帰を追加しない。A04 EN01・EN02はK14経由の候補と新しい地理処理、EN04はK18u候補群であり、すべて同一の固定係数選択方式とみなさない。

## 3. 新規系譜契約（独立ストア案）
- `evaluation_run`: **評価Run専用の名前空間**、入力manifest SHA、code/config/output SHA、状態、承認。
- `evaluation_result`: **Run版 + series + unit_id + metric_key** を一意化。result_idを付与。
- `lineage_evidence`: 値ID・数式・データの引用・証拠レベル。
- `result_dependency`: 1結果に複数の原単位値・モデル・入力データが関与できる多対多形式。候補、文書化、行検証済みを分離。

元A05原本に列を追加せず、既存DBに手を加えない。旧`update_runs`（係数候補取込）を `evaluation_run` に流用しない。今後の実行は事前にRun IDを確保し、結果と依存情報を同時に記録。候補IDのまま正式値表示は禁止。

## 4. 合成契約検査
メモリSQLiteで 11/11 PASS。キー重複・孤児・違うRun namespace・未承認の遮断、多依存の保持など。**実A05 392,877行を系譜付きに移行した試験ではない。**

## 5. 次の研究責任者ゲート
1. 旧A05の系譜補助台帳を研究候補として保持すること。
2. 将来計算には `evaluation_run/result/dependency/evidence` の契約を必須とする設計に同意すること。
3. A05既存実数値やcoeff DB・Viewerは**不変更**。27変種からの行ID付与は、新規診断版の差分設計を別ゲートに置くこと。
4. `value_id / rule_id / set_id / evaluation_run_id` を既存行へ推測で割り当てないこと。

### 参照
GitHub LIT Master Catalog / Design_08 / A05 RUN_MANIFEST / A02 A03 PR03 A04 の非公開正本。非公開value_id候補一覧は別管理 `PRIVATE_METRIC_CROSSWALK.json` に隔離。