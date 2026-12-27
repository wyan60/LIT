# LIT Tier1 PR01 — 原係数SQLite・歴史的Runの接続先探索と受入境界

2026-12-27 | Read-only Evidence Audit | 研究責任者ゲート

## 1. 目的
ES-K12で確認済みの `RULE-PR-TIMBER-KANAGAWA-V01`（版1・候補）に対し、元係数SQLiteの現物を取得できるか、A03の歴史的評価Runを旧A05行に結び付ける証拠があるかを限定的に検査する。既存の計算系譜は既に連結しており、欠落を推測で補わない。

## 2. 原係数SQLiteの真正所在
ES-K12原本ZIP `DATABASE_CHECKSUMS.json` に元ファイルの正確な保存先が記録されている。

- 元保存先：`[Mac非公開所在]/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite`
- 当時の監査SHA256：`a0dc51193d8f7eef765ca186dd25304c9d323a7882ed0f2120e56bfcea291db5`
- 当時のSQLite integrity：`ok`、変更前後SHA同一（K12の保存監査結果）
- 今回の現物SHA：**NOT_ACCESSED**。記録されたハッシュは現物検査ではない。

## 3. 接続先の限定探索
| 対象 | 結果 | 解釈 |
|---|---|---|
| Mac local / exact registered location | `LOCATION_RECORDED_ONLY` | Mac filesystem cannot be read through current connectors |
| Private Library / root filename listing | `NOT_FOUND_IN_SEARCH_SCOPE` | Does not prove absence inside all historical ZIP archives |
| Private Library / targeted content search | `NO_DIRECT_SQLITE_RESULT` | Reports and audit summaries found; source DB not surfaced |
| Google Drive / exact and metadata searches | `NO_MATCHING_DB` | Other unrelated sqlite folder found; no registered original |
| GitHub / project search | `NO_MATCHING_SOURCE` | Private DB must not be uploaded publicly |
| ES-K12 original ZIP | `SNAPSHOT_PASS` | Old DB SHA and integrity are historical audit records, not direct byte verification |
| A03 original ZIP / RUN_MANIFEST | `STAGE_VERIFIED` | No run_id, actor, start/end timestamps or row-level receipt |

Google Driveの「sqlite」という別フォルダには2009年頃の無関係なサンプルがあり、該当原本ではない。Private Libraryのルート1,530件をページングして同名ファイルは未発見。ただし未知のZIP内部に存在しないとは断定しない。

## 4. A03の歴史的Run記録
A03原本ZIPの`RUN_MANIFEST.json`には4件のスクリプトと終了状態・ログ名がある。いずれにもrun_id・actor・start/end時刻・行別証拠を示すフィールドはない。元のA03→A05数値2,622行一致を維持しても、過去Runの認証が成立したことにはならない。

## 5. 受入判定と次の合理的判断
- `RULE_SNAPSHOT_VERIFIED=PASS`、Value/Rule参照来歴とA03/A05数値照合は既往PASS。
- `ORIGINAL_SQLITE_BYTE_VERIFIED=NOT_ACCESSED`、`HISTORICAL_ROW_RUN=HOLD`。
- 2,622数値行は `ROW_TRACE_CANDIDATE`、`ROW_VERIFIED=0`。T4の新規Runを旧行に遡及割当てしない。
- `scientific_approval=candidate`、shadow mode `NO_GO`、既存DB/Viewer/原単位DB無変更。

**提案（未承認）**：旧Runの行別署名・時刻等が当初保存されなかった場合、無期限の回収要求は避ける。過去の2,622行は『保存成果と原単位・Rule参照まで追跡できるが、歴史的行別Run未認証』として固定し、今後の計算から新規Run ID・入力/コード/設定SHA・行別linkを必須にする。元Mac SQLiteの直接確認は実機アクセスが有効になった場合に限定して実施する。これらの扱いは研究責任者判断待ち。

## 6. 出典・再現性
入力：ES-K12 ZIP（機械可読監査）、A03 ZIP（RUN_MANIFEST）、Master Catalog README/Policy/関係台帳。検索記録`SEARCH_LEDGER.csv`、結果`AUDIT_RESULT.json`を保存。元ファイルは変更していない。
