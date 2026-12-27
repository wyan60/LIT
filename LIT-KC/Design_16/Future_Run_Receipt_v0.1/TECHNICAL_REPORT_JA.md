# LIT Knowledge Core / Computation Core — 新規Runの行単位証拠契約 v0.1

**2026年12月27日｜設計・独立スキーマ試験｜正式運用前・研究責任者ゲート**

## 1. 目的と既存の科学的・技術的状態
旧PR01のA02 Value・Rule保存系譜、A03→A05の数値2,622行対応は確認済み。ただし元A03のRun記録には行別の実行レシートがなく、歴史的 `ROW_VERIFIED=0` を維持する。元係数SQLiteの直接SHA照合も `NOT_ACCESSED`。この新設計は**旧Runを修復・後付け認証しない**。将来の新規Runのみを対象とする。

`LIT_Master_Catalog/DM02_Interface_Contracts_v0.1/INTERFACE_MATRIX_v0.1.csv` の IC05・IC07・IC08・IC09 と `GATE_REGISTER_v0.1.csv` の G01–G10 を拡張実装する薄い契約とする。既存Data／Knowledge／原単位DB／Computation／Viewerを置き換えない。

## 2. 新規Runの三段階証拠

**実行前（封印）**：`run_id`、実行主体参照・開始日時・環境、版付きコードとconfigのSHA256、全入力ID・版・SHA256と入力fingerprint、選択した`value_id/value_version`、`rule_id/rule_version`、`formula_id/formula_version`（関数型の場合）、適用時空間単位・年・分母、候補・承認状態を固定する。

**実行後（採録）**：開始・終了時刻、終了状態、環境とツール、ログ、出力実体SHA、評価行の安定キー、各行のValue/Rule/Run参照・status・NULL reason・単位・分母、検証結果・実行失敗を保存する。後続署名を導入する場合は署名鍵・検証可能性を別契約にする。

**検収後（証拠保存）**：計算エンジンが直接生成した元の行別レシートと結果ファイルの一致を第三者が検査し、Master CatalogのScript/Run/Workflow/Computation/Asset/Location/Auditの関連レコードを更新。保存先から再取得したバイトSHAと、元の実行前指紋を照合する。これがない場合 `ROW_VERIFIED` と呼ばない。

## 3. 最小データ契約

| オブジェクト | 必須キーの例 | 独立検証条件 |
|---|---|---|
| `RunRequest` | run_id, actor_ref, code_sha256, config_sha256, input list/fingerprint, environment_sha256 | 実行前封印・重複禁止 |
| `ValueRuleSelection` | indicator_id, value_id, value_version, rule_id, rule_version, formula_id*, temporal/spatial applicability, unit, denominator, approval | 版・条件・状態を参照先と一致 |
| `RunReceipt` | run_id, timestamps, engine identity, input/output SHA, status, log hashes | 実行後の実体から直接作成 |
| `RowReceipt` | row_key, run_id, value_id, rule_id, output_asset_id, status, value/NULL, null_reason*, unit, denominator, input_refs | キー一意・出力実体一致・適用根拠あり |
| `AcceptanceDecision` | receipt_id, reviewer, timestamp, checks, failure, decision | 科学採否と技術検収を分離 |

`*` は該当する場合に必須。関数型原単位には説明変数の資産ID・式・パラメータ版・適用景観・時点を追加し、G2-04のNDVI中間モデルを他の最終指標式として自動採用しない。ストック・フロー、統計観測単位と評価適用単位、観測年と評価年を必ず区別する。

## 4. 監査状態と停止条件

`BYTE_VERIFIED`（原本の同一性）、`STAGE_VERIFIED`（工程来歴）、`ROW_TRACE_CANDIDATE`（数値・参照候補）、`ROW_VERIFIED`（実行時の真正な行別対応）を別状態とする。`NOT_ACCESSED`、`MISMATCH`、`HOLD`は原因を区別する。結果一致だけで履歴的Run認証へ昇格させない。

工程内のゲート：**G01**入力ID版・環境、**G02**空間・時間、**G03**単位と分母、**G04**Value/Rule/Formula参照、**G05**出力行主キー、**G06**実行前指紋、**G07**実行後の出力SHA、**G08**完全な行別レシート、**G09**再取得/SHA・台帳回読、**G10**候補と承認・本番分離。1件でも必要証拠不足なら `HOLD` または `NO_GO`。

## 5. 今回の検証と限界

`receipt_validator.py` と `test_receipt.py` を実装し、**合成fixture 18/18 PASS**。正常合成Run、必須フィールドの欠落、入力fingerprint不一致、レガシー偽装、Value/Rule/Run欄欠落、NULLゼロ化、重複キー、出力未登録を拒否する。コードは**簡易データ契約のpreflight**であって、実行エンジンからの実レシート発行、成果バイト再読、署名、認証済み実行環境、原単位DB接続、実際のGIS計算、正式shadowは未実装・未検証。数値やIDは全て合成fixture。仕様を満たすだけで `ROW_VERIFIED` にすることは禁止。

## 6. 次の工程の受入計画

1. PR01に限定した**新規の非本番診断Run**で、実際の計算エンジンが `RunRequest` を実行前に保存し `RunReceipt/RowReceipt` を実行時に出力できるかテストする。旧A05の行とは別ID・別保存物。
2. 出力CSV/SQLiteとの2方向全行照合、成果物SHA・入力fingerprint・Value/Rule原本の実体参照、NULL reasonを検査する。
3. 欠落・改ざん・中断・誤版・異年度・不整合CRS/分母の負試験を実行する。
4. GitHubと正式Driveの原本保全・再取得SHA・Master Catalogの該当レコードへの登録・回読を行う。
5. **研究責任者検収で停止**。旧A05には遡及適用せず、全36系列・正式DB・Viewer・shadow modeへの展開は別承認とする。

## 7. 設計上の判定

今回：**契約設計・合成単体試験PASS / 実地Run認証HOLD / 科学正式採用HOLD / shadow NO-GO**。既存A02/A03/A05、原単位DB、Knowledge Core正本、Viewerは無変更。
