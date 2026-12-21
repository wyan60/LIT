# 地域移転対応・統合原単位SQLiteのMac実行受入（2026-12-21）

## 実行証拠

利用者がMacにて `git pull --ff-only` を実行。ローカル `main` は `e81eebe` → `cec507e` にFast-forward更新。続けて次のコマンドを実行。

```bash
python3 LIT_Phase3_ES/evidence_catalog/tools/build_integrated_registry.py \
  --output LIT_Phase3_ES/evidence_catalog/local_build/lit_es_coefficient_catalog_transfer_v01.sqlite
```

受領した出力（ローカル実行ログ）：
- status: **PASS**
- indicator_count: **12**
- baseline_count: **45**
- research_candidate_count: **249**
- total_numeric_rows: **294**
- transfer_profiles: **12**
- 出力先：`LIT_Phase3_ES/evidence_catalog/local_build/lit_es_coefficient_catalog_transfer_v01.sqlite`

### 入力SHA-256

| 入力 | SHA-256 |
|---|---|
| indicator | `3196e337c26ba41164025cadb1b062bf9009f9b6e63b2ac48d811feb47b8e29b` |
| baseline | `e830b5b8f327fd62bf990e4ed9bf1c19b1c759323de40be869b94cd5ddc95462` |
| candidate | `61de4c235785bb07e15a6c675b46674950480bb847aab7187449370053d425a5` |
| source | `0ae6e23e7a2bf75230692f0611507fa2fd7479a991ec16f4c06e6f3b4927ee2a` |
| transfer | `341cf2cb21ebd239972d87f958177c09d8bc20f890505968048c2fb59c813d69` |

## 受入判定

**BUILD PASS**：GitHub側の入力CSV5種から、地域移転プロファイル付き統合SQLiteを生成できたことをユーザー実行ログで確認した。原単位値45件および研究候補249件は変更なし。旧DBも変更なし。

**適用承認ではない**：A/B/Cは指標レベルの暫定分類であり、`baseline_transfer_review`（45行）と`candidate_transfer_review`（249行）は係数値単位の未審査ビュー。外部地域への転用は未検証であり、科学的妥当性や原典トレーサビリティの検証完了を意味しない。

## 次工程

- 既存v1.0-rc1 DBの45係数値に対する `value_id → rule_id → observation_id → artifact_id → source_id` の行単位照合。
- K18uの249候補に対し、規模・用途・気候・年次・分母・非公開原典の整合を監査。
- 他地域適用用の独立した係数別移転審査表を整備し、地域実証を行う。
- 原単位の計算式・係数・適用範囲が変化しても元の基準版を上書きしない。
