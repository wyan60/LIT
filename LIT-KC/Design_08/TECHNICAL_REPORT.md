# LIT Knowledge Core — A05原本の行単位系譜監査 v1.0

2026-12-26｜LIT-KC-A05-LINEAGE-001｜**資料実体照合PASS／A05→原単位値・評価Run直接系譜HOLD**

## 1. 検証方法
Master Catalogと既存A05 `RUN_MANIFEST.json` を確認し、Private Libraryの**同一名称の原本ZIPを実体取得**した。ZIP全体のSHA256、全38メンバーの登録SHA256・サイズ、ZIP CRCを独立検査。内部 `evaluation_PRIVATE.sqlite` を原本とは別の作業場所に展開し、SQLite read-only・immutable・query_onlyで検査した。原本ZIPと既存DB・Viewerは不変更。今回Mac側のPhase3原単位SQLiteは直接取得・照合していない。

## 2. 原本照合結果
- A05 ZIP：`79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`（16,727,397 bytes）。既存 `RUN_MANIFEST.json` と一致。全38メンバーSHA256・サイズ一致、ZIP CRC PASS。
- A05評価SQLite：`d5064cdf555a15f7e74b31efb7d7e4520cd947d8135ff2c37807d55fcfd09231`（63,029,248 bytes）、`integrity_check=ok`、外部キー違反0。
- テーブル：`units` 14,551件、`metrics` 27件、`values_long` 392,877件、`parallel_totals` 81件、`review_samples` 20件。
- 評価系列：Z03 864行、GH50 195,885行、GH75 196,128行。行数は14,551×27に一致。
- 評価行の自然キー `series / unit_id / metric_key` の重複0件。

## 3. 系譜の到達点と未解決点
`values_long` が持つ列：`series, unit_id, indicator, metric_key, value, unit, eligible_quantity, covered_quantity, coverage_ratio, denominator, status, scientific_approval, source`。

**存在しない列：`value_id`, `rule_id`, `run_id`, `set_id`。** A05統合スクリプト `workflow/integrate.py` にも各名称の直接出現0件。

A05 `source` には `A02` 72,755行、`A03` 116,408行、`A04` 145,510行、`K14 archive` 43,653行、`PR03 v0.1.1` 14,551行があり、**上流工程の参照**として利用できる。ただしPhase3原単位DBの`data_sources.source_id`そのものではない。

27変種の `metrics` には`source`と`denominator`が存在し、研究用途の解釈に有用。これだけでは行単位の `value_id/rule_id/run_id/set_id`を確定できない。

## 4. 欠測と科学的承認の扱い
- 数値あり：103,352行、`value IS NULL`：289,525行。NULLを0に読み替えない。
- `scientific_approval=NOT_APPROVED`：**392,877 / 392,877 行**。
- ステータス分布：NOT_APPLICABLE=202,578, DIAGNOSTIC=90,674, HOLD_MISSING=86,920, HOLD_NUMERIC=9,465, PARTIAL_DIAGNOSTIC=3,072, HOLD_NUMERIC_PARTIAL=94, HISTORICAL_DIAGNOSTIC=47, NO_CELLS=27。
- 27変種の比較には分母・単位・対象年・系列が必要。異なる系列を加算しない。

## 5. 技術的結論
**原本の証跡保存・評価値の研究工程レベルの由来は確認できた。Phase3原単位DBの特定値・規則とA05評価行の間の連結は、A05原本だけでは未確定である。** 不足IDを憶測で埋めず、A05の結果を維持する。

次段階は「27 `metric_key` × 上流の正式係数・規則・採用セット・計算実行の候補クロスウォーク」を、既存A02/A03/A04/K14/PR03原資料と原単位DBを使って**別の補助台帳**に研究候補として形成すること。候補の一意性・年次・分母・権限が独立証明されるまで行単位へ適用せずHOLD。`update_runs`を評価Runへ流用しない。

## 6. 研究責任者ゲート
技術的原本検証PASS。A05最終行の係数・規則・評価Run系譜、科学的承認、正式再計算、Viewer置換はHOLD。次工程への進行には別承認を要する。
