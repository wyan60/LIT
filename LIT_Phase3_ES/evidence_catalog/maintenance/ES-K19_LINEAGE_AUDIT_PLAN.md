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

## ES-K19D：原典実体監査の準備

2026-12-21、利用者のMac実行で45/45件の数値・計算規則ID、および312/312件のDB内観測値→資料→原典リンクが確認された。記録は [ES-K19_NUMERIC_AUDIT_20261221.md](ES-K19_NUMERIC_AUDIT_20261221.md) を参照。

次の実体監査に先立って、元SQLite内の原典管理テーブルがどの列でファイル実体・ハッシュを管理しているかを確認する。列構造が未確定のまま、ファイル名の推測照合や形式的なPASS判定を行わない。

準備プログラム：[`tools/probe_source_artifact_schema.py`](../tools/probe_source_artifact_schema.py) 。参照専用SQLiteから**テーブル名・列名・件数だけ**を表示し、原典名・パス・観測データは表示しない。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/probe_source_artifact_schema.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

この出力で確定したスキーマを根拠に、ファイル実体・版・SHAの検証プログラムを構築する。物理ファイルが未確認の場合は`NOT_CHECKED`または`NOT_FOUND`で管理し、参照URLだけで原典実在PASSとしない。

## 現状

- **A〜CのDB内照合は完了**。45件の数値・規則・定義が一致し、312件の観測値→資料→出典のDB内リンクが解決。**D・Eの地域条件と原典実体・再現性は未完了**。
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

**この文書は段階監査の計画・進捗記録。DB内部のリンク整合性PASSは原典実体の再現性PASSを意味しない。**

## ES-K19D実行結果：元SQLiteスキーマ確定（2026-12-21）

利用者Mac実行結果により、元SQLiteを読み取り専用で調査し、下記を確認した。

| 元DBテーブル | 行数 | 実体・系譜に関わるカラム |
|---|---:|---|
| `coefficient_lineage` | 312 | lineage_id, value_id, observation_id, parent_value_id, input_role |
| `source_observations` | 221 | observation_id, artifact_id, variable_name, value, unit, reference_year, region_code, region_name, locator, definition, status |
| `source_artifacts` | 23 | artifact_id, source_id, **file_path**, source_url, **sha256**, publication_date, retrieved_at, notes |
| `data_sources` | 16 | source_id, title, publisher, url, retrieval_method, update_frequency, notes |
| `calculation_rules` | 18 | rule_id, coefficient_id, rule_version, formula, input_spec_json, implementation_ref, validation_spec_json, status |

**判定：SCHEMA_OBSERVED。** `file_path` および `sha256` の列があることは確認したが、内容の充足・実在・ハッシュ一致は未確認。検査対象はまず23件の`source_artifacts`とする。

## ES-K19E：原典23件の実ファイル・SHA-256検査（実行待ち）

**読み取り専用プログラム**：[tools/audit_source_artifact_files.py](../tools/audit_source_artifact_files.py)（2026-12-21 GitHub登録）。

対象は`source_artifacts`の全23件。相対`file_path`は元DBディレクトリ、`~/LIT/LIT_Phase3_ES`、`~/LIT`、`~/Downloads`から**パスそのものを使って**解決する。ファイル名のみの曖昧な推測マッチはしない。URLだけの記録は現物確認とみなさない。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_source_artifact_files.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

ローカルレポート：
- `local_build/source_file_audit/ARTIFACT_PHYSICAL_AUDIT_LOCAL.csv`：23件のartifact_idと検査状態（パスは記載しない）
- `local_build/source_file_audit/ARTIFACT_AUDIT_SUMMARY_LOCAL.json`：全体・45係数に連結する資料の件数別状態

区別する状態：`HASH_MATCH`、`HASH_MISMATCH`、`FILE_FOUND_HASH_NOT_REGISTERED`、`FILE_NOT_FOUND`、`NO_FILE_PATH`、`REMOTE_OR_UNSUPPORTED_PATH`、`MULTIPLE_CANDIDATES`、`FILE_TOO_LARGE_NOT_HASHED`、`FILE_UNREADABLE`等。

**重要**：`HASH_MATCH`は登録済みSHAとローカルファイルのバイト一致だけを示す。原資料の真正性、計算式への適用妥当性、独立再計算結果は未判定。非公開ファイルはGitHubにアップロードしない。処理結果はユーザーMacで実行するまで`NOT_CHECKED`。

## ES-K19E 実行受入・ES-K19F1 着手（2026-12-21）

ユーザーのMac実行ログで原典23件すべてが `HASH_MATCH`、うち45係数に直接紐づく18件も全件一致。詳細は [ES-K19_PHYSICAL_AUDIT_20261221.md](ES-K19_PHYSICAL_AUDIT_20261221.md)。ただしハッシュ一致は元の計算値の再現性を証明しない。

次の監査で `calculation_rules` 18件の計算式、入力JSON仕様、実装参照、検証JSON仕様の登録充足を点検する。準備ツール：[tools/audit_calculation_rule_readiness.py](../tools/audit_calculation_rule_readiness.py)（読み取り専用／計算式や原典を出力せず集計のみ表示）。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_calculation_rule_readiness.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

原単位の独立再計算は **NOT_TESTED**。充足確認後に、実装コードと規則仕様の整合、単位・分母・適用年、入力観測値の結合と再実行を監査する。

## ES-K19F1実行受入・F2の実施（2026-12-21）

実行ログ：18/18に計算式・版、10/18に入力仕様JSON、8/18に実装参照、3/18に検証JSON。再計算は0/18。詳細：[ES-K19_RULE_READINESS_20261221.md](ES-K19_RULE_READINESS_20261221.md)。

次に、**どの規則が45件のどの係数群を支えているか**を数量化する。安全な集計スクリプト：[tools/audit_rule_coverage.py](../tools/audit_rule_coverage.py)。式の本文、実装ファイルパス、観測値は出力しない。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_rule_coverage.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

出力は`local_build/rule_coverage/`に保存。規則18件・数値45件、未参照規則、実装参照・入力仕様・検証仕様を備えた規則に割り当てられる数値の件数を表示。**これは独立再計算ではなく、優先順位を決めるメタ情報監査**。

## ES-K19F2 実行受入（2026-12-21）

使用規則16/18、原単位45/45が既知規則に対応。実装参照を持つ規則に紐づく原単位26/45、検証JSON登録規則12/45、入力JSON登録規則19/45。詳細：[ES-K19_RULE_COVERAGE_20261221.md](ES-K19_RULE_COVERAGE_20261221.md)。これらの件数は重複しうる。**実際の独立再計算は未実施。**

次は規則ID別に優先順位と、実装ファイル存在を確認する。原データやローカルパスを公開せず、まず下記のローカルCSVの規則IDと件数だけを表示して対象を決める。

## ES-K19F3 着手（2026-12-21）

規則別集計から、地価中央値16件と水田12件の2規則で45件中28件を占めることが確定。次工程は独立再計算の前に、既存SQLiteの計算式・入力観測の役割・分母・年度・地域条件を対象2規則で把握する。

[F3再計算準備計画](ES-K19_F3_REPRODUCTION_PLAN.md) ／ [読み取り専用入力確認プログラム](../tools/inspect_reproduction_inputs.py)。ローカル詳細JSONに観測値を含むため、GitHubへはアップロードしない。**再計算：未実施。**

## ES-K19F4/F5完了・ES-K19F6開始（2026-12-21）

ユーザーのMac再実行により地価16/16・水田12/12、計28/28値で**リンク済み観測値からの算術一致**を確認。正式記録：[ES-K19_F4_ARITHMETIC_ACCEPTANCE_20261221.md](ES-K19_F4_ARITHMETIC_ACCEPTANCE_20261221.md)。元原典からの独立抽出・科学的再現性はNOT_TESTED。

次は残る17係数・14使用規則の入力メタ情報を[inspect_remaining_rules.py](../tools/inspect_remaining_rules.py)で確認する（非公開観測値・ファイルパスは表示しない）。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/inspect_remaining_rules.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

## ES-K19F4算術照合完了・G工程開始（2026-12-21）

Macからの実行結果で、地価16件と水田12件の**リンク済み観測値からの算術照合28/28一致**。詳細：[ES-K19_F3_REPRODUCTION_PLAN.md](ES-K19_F3_REPRODUCTION_PLAN.md)。原典独立取得や地理空間抽出の完全再現ではない。

次に残る17値を支える使用規則14件について、式を推定する前に観測値の入力役割・単位・変数を棚卸しする。[tools/inventory_remaining_rule_inputs.py](../tools/inventory_remaining_rule_inputs.py)。元DBの閲覧だけを行い、数値やローカルパスを表示しない。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/inventory_remaining_rule_inputs.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

**独立再計算の進捗**：45値中28値でDB観測値からの算術一致。17値は`NOT_TESTED`。ルールの計算内容・資料の意味・年次・分母を確認してから順次検証する。
