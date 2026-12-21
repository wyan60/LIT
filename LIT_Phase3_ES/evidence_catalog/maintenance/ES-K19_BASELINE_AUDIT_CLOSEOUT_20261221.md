# ES-K19 — 既存45原単位の系譜・算術整合性監査：区切り報告（2026-12-21）

## 判定と対象

**ES-K19の基礎的な整合性監査を区切りとする。科学的な完全再現性の監査完了を意味しない。**

対象は LIT-ES v1.0-rc1 の登録済み原単位45件。研究候補K18uの249件は対象外。

| 監査範囲 | 利用者Macで確認された結果 | 判定 |
|---|---|---|
| 登録数値・係数定義・規則IDの照合 | 45/45 | PASS |
| 元DB内の系譜リンク解決 | 312/312 | PASS |
| 登録原典ファイル実体・SHA-256 | 23/23（うち45係数の系譜で使う18/18） | PASS |
| 登録計算規則への原単位対応 | 45/45（使用16規則、未使用2規則） | PASS |
| 地価16＋水田12：登録済み観測値によるリンク算術照合 | 28/28 | MATCH |
| その他17値：登録済み観測値によるリンク算術照合 | MATCH 13 / MISMATCH 1 / BLOCKED 3 | CONDITIONAL |
| **合計リンク算術照合** | **MATCH 41 / MISMATCH 1 / BLOCKED 3（全45）** | **41/45 = 91.1% MATCH** |
| 外部原典からの独立再抽出・計算実装の完全再実行 | 未実施 | NOT_TESTED |
| 原単位の科学的妥当性、地域移転・正式承認 | 未実施 | NOT_APPROVED_BY_THIS_AUDIT |

## ES-K19G3 Mac実行ログ（2026-12-21）

利用者は `3552c32` → `5bacef4` にgit pullで更新し、次の読み取り専用プログラムを実行した。

```bash
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_remaining_17_arithmetic.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

`ES_K19G3_ARITHMETIC_COMPLETED` — 17値、14規則：

- `LINKED_ARITHMETIC_MATCH`: 13
- `LINKED_ARITHMETIC_MISMATCH`: 1（`RULE-EN-HOUSEHOLD-K14-V01`）
- `BLOCKED_GH_ALLOCATION_AND_SCENARIO_NOT_REEXECUTED`: 3（`RULE-PR-GH-K15-FOOTPRINT-V01`）
- 結果ローカルCSV：`local_build/remaining_arithmetic/REMAINING_17_ARITHMETIC_LOCAL.csv`

今回のMATCHは**元DBのsource_observationsとcoefficient_lineageに格納された入力をもとにした算術照合**であり、公式原典の再取得や地理空間抽出の独立再実行ではない。数字が一致しても適用条件・原単位の科学的妥当性を自動的に承認しない。

## 明示的に残す4件

1. **家庭CO₂ 1値**（`RULE-EN-HOUSEHOLD-K14-V01`）：現行の算術検査は登録値と不一致。世帯数への地域配分・集計範囲・係数の単位などを再確認し、観測値の扱いと実装方式の相違を見極める。**登録原単位の誤りとは未判定**。
2. **施設農業3値**（`RULE-PR-GH-K15-FOOTPRINT-V01`）：GH-A/B建物面積、Z03配分、シナリオの選択を元実装・出典と照らして独立再実行する必要あり。**未照合であり、算術不一致ではない**。

## ガバナンスと引継ぎ

- 元SQLite、45件の登録値、係数ステータス、原典データ、非公開・制限資料を変更・公開しない。
- 算術一致41件と未解決4件を区別したまま、LIT-ES評価モジュール開発へ戻れる。
- 残件解消は後続の課題として独立管理。解消できない値は`NOT_REPRODUCED`/保留扱いとし、評価への自動採用や地域移転承認を行わない。
- 原典からの独立再現性は45件すべて別ゲート。基礎整合性監査の区切りをもって科学的再現性の完了を宣言しない。

関連資料： [F4 28件算術一致記録](ES-K19_F4_ARITHMETIC_ACCEPTANCE_20261221.md)、[残り17件の棚卸し](ES-K19_REMAINING_17_INVENTORY_20261221.md)。
