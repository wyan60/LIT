# ES-K19E — 原典ファイル実体・ハッシュ一致監査（2026-12-21）

## 実行環境・基準

利用者がMacでリポジトリ main を `5e67f45` → `b8c93c4` にfast-forward更新し、下記を実行した。

```bash
cd ~/Downloads/LIT_GitHub
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_source_artifact_files.py \
  --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

原DBは読み取り専用。原DBの参照SHA-256は前回照合時 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`。今回のスクリプトはDBのSHAを再出力しておらず、参照DBが前回から不変であることを今回のログ単体では直接証明できない。

## 利用者の実行ログ

- `ES_K19E_COMPLETED`
- `Artifact count: 23 Linked: 18`
- `Physical file statuses: {"HASH_MATCH": 23}`
- `Linked artifact statuses: {"HASH_MATCH": 18}`
- 監査CSV：`local_build/source_file_audit/ARTIFACT_PHYSICAL_AUDIT_LOCAL.csv`
- 監査JSON：`local_build/source_file_audit/ARTIFACT_AUDIT_SUMMARY_LOCAL.json`

## 判定

**原典ファイル実体・登録ハッシュ一致：PASS（23/23）**。
**45件の係数から系譜で到達する原典：PASS（18/18）**。
5件は45係数の系譜では未使用だが、登録ハッシュは一致。削除、重複認定、用途外と断定しない。

これらは元SQLiteの `source_artifacts.file_path` から解決したファイルのSHA-256が `source_artifacts.sha256` と一致したことの証拠。原資料の真正性・最新性・科学的妥当性・計算規則との数値的整合性や独立再計算は対象外。

## 次の受入ゲート — ES-K19F

対象：`calculation_rules` 18件、`source_observations` 221件、`coefficient_values` 45件、`coefficient_lineage` 312件。

1. 規則18件の `formula`、`input_spec_json`、`implementation_ref`、`validation_spec_json` の**記載充足度・実装所在**をまず構造監査する。
2. 再計算対象の選定と計算再現スクリプトの確認を行い、単位・分母・参照地域・適用年を照合する。
3. 非公開の観測値や原資料をGitHubに公開せず、ローカルで再計算し、`value_id` 単位の再現性判定のみ研究台帳に反映。
4. 実行ができない規則は `NOT_REPRODUCED` とする。ハッシュPASSを再現性PASSと読み替えない。

**ES-K19E（原典実体・ハッシュ）合格／ES-K19F（原単位独立再計算）は未着手。**
