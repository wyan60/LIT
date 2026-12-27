# LIT Tier 1 — A05 PR01旧行の来歴監査 R0–R6（実体検証報告）

2026年12月27日｜検証対象：既存 `ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`｜**旧行認証HOLD、shadow NO-GO**

## 1. 目的・検証範囲
Tier 0でA05外部入力27/27 SHA一致を確認済み。今回は旧A05 `PR01_Forest2024` の結果行について、歴史的Value・Rule・Evaluation Runの証拠を調査した。監査は原本を変更しない読取専用で行い、A05過去実行を再現したと主張しない。旧A05総行数392,877とPR01の2,622数値行を独立に照合した。

## 2. R0 原本の実体認証 — PASS
- ZIP実体：**16,727,397 bytes**、SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`（従前台帳の期待値と一致）。
- ZIP CRC：全メンバー **39件PASS**。SQLite格納サイズ **63,029,248 bytes**、SHA256 `d5064cdf555a15f7e74b31efb7d7e4520cd947d8135ff2c37807d55fcfd09231`。
- `PRAGMA integrity_check=ok`、`foreign_key_check`違反 **0**。`workflow/integrate.py` と `workflow/config.json` は `INPUT_MANIFEST.json` の宣言SHAに一致。
- これは保管されている原本の一致であり、過去の実行環境に対する新規認証ではない。

## 3. R1 実データ行構造 — PASS
SQLite `values_long` に既存の複合主キー `(series, unit_id, metric_key)` を確認。PR01は重複 **0**、総数 **14,551**、数値 **2,622**、NULL **11,929**。全指標合計は **392,877** 行（数値 **103,352**、NULL **289,525**）で既往監査と一致。

| 空間系列 | 数値 DIAGNOSTIC | NULL NOT_APPLICABLE | NULL NO_CELLS | 合計 |
|---|---:|---:|---:|---:|
| Z03 | 21 | 10 | 1 | 32 |
| GH50_polygon | 1,303 | 5,952 | 0 | 7,255 |
| GH75_polygon | 1,298 | 5,966 | 0 | 7,264 |
| **合計** | **2,622** | **11,928** | **1** | **14,551** |

元 `scientific_approval` は全PR01行で `NOT_APPROVED`、数値行の `status` は `DIAGNOSTIC`。元NULLを0に置換せず保持。

## 4. R2–R4 Value・Rule・Run歴史的認証 — HOLD
旧SQLiteの `values_long` には `value_id`、`rule_id`、`evaluation_run_id` 列がない。`workflow/integrate.py` はA03の既存PR系列値を取り込み、元の結果欄・statusを統合するロジックを含むが、これは保存済みの統合工程を説明するだけで、PR01各行が過去に用いたValue/Rule/Runを一意に確定する署名済みレシートではない。`INPUT_MANIFEST.json`、`config.json`、`integrate.log` は段階的来歴の証拠であり、個々の旧行への原単位版・式版・実行識別の認証ではない。**0/14,551行 ROW_VERIFIED、14,551行HOLD**（数値2,622行を含む）。監査CSVのID欄は空欄であり、後付けしない。別のT4新規1地域診断Runを流用しない。

## 5. R5 NULL解釈 — 原本statusまで確認、原因の独立認証HOLD
元のNULL **11,928行**は `NOT_APPLICABLE`、**1行**は `NO_CELLS`。特に `Z03` のunit_id=3が `NO_CELLS` である。これらは**A05原本に格納済みの分類**であり、地理的適用条件などの科学的正しさを外部独立資料で再証明したものではない。原本の情報を越えて「欠測」「真のゼロ」「機能不存在」と断定しない。

## 6. 結論と研究責任者への判断依頼
R0・R1はPASS、R2・R3・R4はHOLD、R5は原本statusの範囲でPARTIAL。**技術的に既存成果の構造・保存整合を実証できたが、歴史的行単位実行認証は成立していない。** 既存の研究資産・計算系譜の連結自体を否定しない。今後はA03 `PR01_Forest2024` 原本係数版・計算証拠とA05の関係について、根拠を限定して探索することが可能。ただし、研究責任者承認前にその検証工程へ進まない。

## 7. 再現手順と限界
読取専用でZIP SHA/CRC → 内部SQLite SHA → `sqlite3.connect('file:…?mode=ro&immutable=1')` → `PRAGMA integrity_check` → `values_long` の主キーとPR01集計 → 原本コード・設定・ログ対照。検証コード `audit_tier1_pr01.py` を保存。行別CSVは非公開保管とし公開GitHubへ持ち込まない。元のA05・原単位DB・Viewerを変更せず、科学的採用・本番shadowはNO-GO。
