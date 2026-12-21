# ES-K19 — 既存45係数の原典・計算規則系譜監査

開始日：2026-12-21。対象は **LIT-ES v1.0-rc1 の原単位45件**。研究用K18u 249件は別系列とし、旧DBを変更しない。

## 目的

統合カタログの45件の値が、正式版の参照SQLiteに含まれる同一の `value_id` に対して、値・単位・状態・規則IDで一致し、出典まで辿れるかを個別判定する。

## 監査ゲート

| ゲート | 判定 | 注意 |
|---|---|---|
| A. 数値同一性 | `value_id` の一意性、value/unit/status/rule_id | ここがPASSでも科学的承認ではない |
| B. 規則存在 | `coefficient_definitions`・`calculation_rules` に参照キーが存在 | 内容や計算式の妥当性は別途 |
| C. 系譜 | `coefficient_lineage` から observation → artifact → source へのリンク | 関連テーブル不在・列違いは未確認 |
| D. 地域条件 | 地域コード・年度・用途等の適用判断 | 自動的に転用可能としない |
| E. 元ファイル | 出典ファイル・実行コード・レポートの実体とSHA | Mac限定の情報をGitHubで無断公開しない |

## 現状

- **A〜Eの原DB照合は未実施**。GitHub上の45件のCSVと元DBのテーブル構造を、利用者のMacで照合する必要がある。
- 監査スクリプト：[`tools/audit_reference_lineage.py`](../tools/audit_reference_lineage.py)。参照DBを **SQLite URI `mode=ro`** で開く。
- 出力：`local_build/lineage_audit/BASELINE_45_LINEAGE_AUDIT_LOCAL.csv`、`AUDIT_SUMMARY_LOCAL.json`。原典個票や原データを出力しない。
- 監査スクリプトはDBの実スキーマと予想スキーマが異なる場合、そのまま修正せず欠落・要審査を報告する。未確認をPASSにしない。

## Macでの実行

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_reference_lineage.py --locate
```

上記で確認した参照DBの**正確なパス**を用いて：

```bash
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_reference_lineage.py --reference-db "/absolute/path/to/lit_coefficient_registry_v02.sqlite"
```

元DBを取得できない場合は、まず基準ZIPの内部名を確認し、非公開のMacローカルでのみ展開する。元データの公開アップロードはしない。

## 受入基準

45件すべての数値同一性を確認し、`rule_id` の存在を検証、出典系譜の未接続数を明示する。原典ファイル実体の所在とSHAまで確認したうえで「再現性PASS」の判断を分ける。

**この文書は開始記録であり、合格報告ではない。**
