# ES-K19F4/F5 — 上位2規則28件のリンク算術照合（2026-12-21）

## Mac実行証拠

利用者が `git pull --ff-only` で `7f87323` → `ad135ac` に更新し、次のコマンドを実行して `ES_K19F4_ARITHMETIC_COMPLETED` を確認。

```bash
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_top2_arithmetic.py \
  --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite" \
  --output-dir LIT_Phase3_ES/evidence_catalog/local_build/arithmetic_check_f5
```

| 計算規則 | 登録原単位数 | 算術照合 |
|---|---:|---|
| `RULE-EC-URBAN-L01-MEDIAN-V01` | 16 | **LINKED_ARITHMETIC_MATCH 16/16** |
| `RULE-PR-PADDY-V01` | 12 | **LINKED_ARITHMETIC_MATCH 12/12** |
| **計** | **28** | **28/28一致** |

監査は元DBの `coefficient_values`・`coefficient_lineage`・`source_observations` を読み取り専用で参照し、地価のリンク済み地点から中央値、水田の分子・分母から `JPY/m²/year` を算出した。

## F5原因究明と修正履歴

初回F4では水田12件すべてが`BLOCKED_UNIT_OR_VALUE`。F5で水田面積`ha`（12入力）、生産額`JPY/year`（4入力）、`10million_JPY/year`（8入力）を確認し、監査器の単位許容表に明示的換算を追加。元DBや原単位の数値は変えていない。

## 受入判定と対象範囲

- **リンク済み観測値からの算術照合：PASS（28/28）**。内訳は地価16、水田12。
- **元原典からの完全独立再計算：NOT_TESTED**。地価の自治体・用途・5km bboxによる候補点の独立選択、および水田の公的統計原票からの抽出・転記・対象年・分母を再実行したわけではない。
- **科学的妥当性・地域移転承認：NOT_TESTED**。元DBの原典選択、推計の妥当性、サンプルの代表性は別の審査。
- ES-K19A–Eの45/45数値一致、312/312リンク、23/23原典ファイルSHA一致は既存記録に保持。
- 45件のうち残る**17件（14種類の使用規則）**はリンク算術照合未実施。未使用の2規則は歴史的レコードとして保留。

ローカル出力 `local_build/arithmetic_check_f5/TOP2_ARITHMETIC_AUDIT_LOCAL.csv` はGit管理対象外。非公開原典・観測値は公開しない。

## 次の工程

ES-K19F6：残り17値の規則別入力・単位・演算構造を分類した後、再現可能なものから順次算術照合する。式を推測して自動承認せず、未実装/未検証を明示する。続いてES-K19Gで原典選択・元計算コードの独立再実行による科学的再現性を検証する。
