# ES-K19 — 初回45係数読み取り専用照合結果（2026-12-21）

## 出典と実行条件
利用者がMac上で下記を実行し、ターミナル出力を共有した。これは**利用者報告の監査ログ**であり、GitHub上で元SQLiteを直接開いた結果ではない。

```bash
cd ~/Downloads/LIT_GitHub
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_reference_lineage.py \
  --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

- 実行状況：`AUDIT_COMPLETED`
- 参照SQLite：`lit_coefficient_registry_v02.sqlite`（Mac内部、リポジトリには含めない）
- 参照DB SHA-256：`a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`
- 数値・単位・状態・規則ID・係数定義などの一次照合ステータス：`NUMERIC_AND_RULE_ID_PASS` **45件**
- `coefficient_lineage` の紐付け行数：45値に対し**計312件**、値あたり最小1、最大47。45値すべてに1件以上のリンク行が存在。

## リンク行数の分布

| 各値のlineage行数 | 該当値数 |
|---:|---:|
| 1 | 2 |
| 2 | 21 |
| 3 | 5 |
| 4 | 2 |
| 5 | 4 |
| 6 | 1 |
| 10 | 1 |
| 11 | 2 |
| 12 | 1 |
| 15 | 1 |
| 16 | 1 |
| 25 | 1 |
| 26 | 1 |
| 46 | 1 |
| 47 | 1 |
| **計** | **45値／312リンク行** |

## 受入判定

**一次の数値・計算規則ID照合：PASS（45/45）**。

**原典への完全到達性：保留。** lineagesの行数は、観測値・資料・出典への参照がすべて存在し、一意で、原典ファイルが実在することを保証しない。計算式の独立再実行、原典のライセンス、年次・地域条件、および原典ファイルのSHAは未監査。

## 次回の検証

利用者のローカル `AUDIT_SUMMARY_LOCAL.json` の `result_counts` から、次の4フィールドを個票を含めずに確認する：

`observation_links`, `artifact_links`, `source_links`, `rule_exists`。

同時に `schema` の対象テーブルと列を確認し、未連結があれば原因を分類。個別の原典レコード・利用制限付き資料はGitHubに追加しない。

内部監査ファイル：`local_build/lineage_audit/BASELINE_45_LINEAGE_AUDIT_LOCAL.csv`、`AUDIT_SUMMARY_LOCAL.json`。Git管理対象外。

## 追加検証：DB内部の系譜連結（利用者Mac実行ログ）

実行者が `AUDIT_SUMMARY_LOCAL.json` の `result_counts` を表示し、以下を報告（2026-12-21）。

| 照合範囲 | 結果 |
|---|---|
| `rule_exists` | PASS 45/45 |
| `definition_exists` | PASS 45/45 |
| `observation_links` | 312/312 リンクが解決 |
| `artifact_links` | 312/312 リンクが解決 |
| `source_links` | 312/312 リンクが解決 |

リンク数の分布は45件分すべてに対応。監査プログラムによるIDの参照解決・各リンク先の単一行存在確認では欠落が検出されなかった。

**判定：DB内参照整合性 PASS（報告ログに基づく）。** これは元ファイルの実在・内容同一性・ライセンス・公開許諾、計算式の独立再実行、適用年度・地域・分母の妥当性、科学的承認を示すものではない。これらは次の監査ゲートとして保持する。
