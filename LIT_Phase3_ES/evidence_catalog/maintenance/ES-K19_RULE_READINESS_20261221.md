# ES-K19F1 計算規則18件の再現性準備監査（2026-12-21）

## 実行根拠

利用者Mac上の `audit_calculation_rule_readiness.py` 実行ログ。GitHubを `b8c93c4` → `93ea676` に更新して実行。

| 対象 | 結果 | 判定 |
|---|---:|---|
| `calculation_rules` | 18件 | 調査対象 |
| `formula` が登録済み | 18/18 | REGISTERED |
| `rule_version` が登録済み | 18/18 | REGISTERED |
| `input_spec_json` 有効なJSON | 10/18 | 8件EMPTY |
| `implementation_ref` が登録済み | 8/18 | 10件NO |
| `validation_spec_json` 有効なJSON | 3/18 | 15件EMPTY |
| 独立再計算実施 | 0/18 | **NOT_TESTED** |

ローカル監査出力は、Git管理から除外された次の2ファイル：
- `local_build/rule_readiness/RULE_18_READINESS_LOCAL.csv`
- `local_build/rule_readiness/RULE_READINESS_SUMMARY_LOCAL.json`

## 解釈

18件に「計算式が文字列として登録されている」ことと、数値を**独立再計算できる**ことは別。実装参照の登録はコードファイルの実在・起動可能性を保証しない。有効なJSONという判定も入力が十分・意味的に整合することを保証しない。

既存のES-K19A–Eで確立した45値の一致、312 DB系譜リンク、および23原典ファイルのSHA一致は保持する。**科学的再現性・再計算PASSには昇格しない。**

## 次の作業

1. 18ルールを `rule_id` で一覧化し、45値の `rule_id` との関係・利用件数を集計する。
2. `implementation_ref` の8件は実ファイルの所在を読取り専用で確認する。登録がない10件は、DBの`formula`と入力観測の意味・計算条件を調査し、再実装可否を判断する。
3. `validation_spec_json` の登録がある3件を先に実装の整合性・検証内容を検査する。優先順位は**対象値数、出典重要性、欠損の程度**で決める。
4. 元DB、非公開DECC原本、既存45数値は上書きしない。GitHubへは公開可能な規則ID・状態・手順・集計の記録のみを反映する。
