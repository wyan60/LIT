# LIT Knowledge Core Design_10 v0.1 — 診断評価Runと結果系譜の同時生成契約

2026-12-26｜資産ID `LIT-KC-DESIGN-10-001`｜**合成19/19 PASS・実A05／正式評価HOLD**

## 1. 研究上の対象範囲
評価体系は **12指標、27評価変種**。27は独立指標の数ではなく、年次・シナリオ・計算対象の異なる評価変種の数。Design_09の実A05 27変種の構成表を回読したが、今回の27レコードは別の架空合成データであり、実A05の392,877行・原単位を計算し直していない。

## 2. 目的と既存資産の再利用
Design_09でA05の `series/unit_id/metric_key` から `value_id/rule_id/set_id/evaluation_run_id` が直接得られないことを確認した。既存Phase3原単位DBの17表・45係数・18計算規則・出典系譜は温存し、`update_runs`（候補取込履歴）を評価Runとして誤用しない。Design_06/07の版付きID存在参照とDesign_09の結果系譜契約を接続する**診断専用**の独立Runnerを試作した。

## 3. スキーマ・動作
- `evaluation_run`：Run ID、コード／設定／入力manifestのSHA、診断状態、`NOT_APPROVED`。正式採用のSQL経路を用意しない。
- `evaluation_result`：Run/series/unit_id/metric_keyの一意性、結果ID、値、単位、欠測状態。
- `lineage_evidence`：行の実行時証拠・そのSHA・所在。
- `result_dependency`：結果に対する入力・係数・規則・セット・実行の多対多関係。`ROW_VERIFIED` の証拠のみ受理。

入力データの版・SHA、実行時の証拠を**Runと同時トランザクション**で記録する。依存欠落や重複時にロールバックし、旧A05に値・IDを推測追加しない。

## 4. テスト結果
合成27件に54依存（各件に入力・実行証拠）を登録。**19/19 PASS**。新規SQLiteのみを作成し、既存の原単位DB・Viewer・A05は開かない。NULL≠0、重複Run・結果の拒否、行証拠不足の拒否、認証されない依存拒否、孤児・整合性、出力の読み戻し不変を確認した。最初の実行時に `evaluation_run` INSERTのplaceholder個数に誤りがあり、修正の上、全件を再実行してPASS（失敗と修正を残す）。

## 5. 制約と次ゲート
**これは証拠構造の試作であり、科学的に証明された原単位使用を意味しない。** 現状の合成`ROW_VERIFIED`は合成fixtureが与えたもので、外部の実証的証拠検査・署名・権限認証・モデル選択・単位変換・計算DAG・空間差分は実装していない。入力・原典SHAについて値の形式は検証するが、原典バイト列との照合はしていない。将来の本番採用には独立の証拠リゾルバと研究責任者判断が必要。現在の本番コードに接続していない。

**判定：Design_10診断系譜の同時生成契約は合成PASS。次工程で実原本を用いた読み取り専用証拠解決を別途検証し、研究責任者ゲートで停止。**

## 参照
- `LIT_Master_Catalog/README.md`, `MANAGEMENT_POLICY.md`
- `LIT-KC/Design_09/EVALUATION_LINEAGE_CONTRACT.sql`, `PUBLIC_METRIC_CROSSWALK.csv`
- `LIT-KC/Design_08/TECHNICAL_REPORT.md`