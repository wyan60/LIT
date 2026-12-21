# ES-K19G — 残る17原単位・14使用規則の入力棚卸し（2026-12-21）

利用者が `git pull --ff-only` で `ad135ac` → `8efee72` に更新し、`tools/inventory_remaining_rule_inputs.py` をMacで実行。`ES_K19G_REMAINING_INPUT_INVENTORY_COMPLETED`、**14規則・17原単位**を確認。出力は`local_build/remaining_rule_inventory/REMAINING_17_RULE_INPUTS_LOCAL.csv`（Git管理対象外）。

## 区分と入力構造

| 機能群 | 規則 | 値数 | 主要入力 |
|---|---|---:|---|
| 施設農業 | `RULE-PR-GH-K15-FOOTPRINT-V01` | 3 | GH-A/Bアーカイブ、Z03配分、3つのシナリオ値（合計15リンク） |
| 炭素ストック | `RULE-EN-STOCK-NIR-V01` | 2 | biomass, carbon_fraction, soil（6リンク） |
| 家庭CO₂ | `RULE-EN-HOUSEHOLD-K14-V01` | 1 | published_total, allocation_basis, census_scope（3リンク） |
| 森林吸収 | `RULE-EN-SINK-NID2026-K14-V01` | 1 | signed_numerator / denominator（2リンク） |
| 森林吸収 | `RULE-EN-SINK-WORKBOOK-V01` | 1 | signed_numerator / denominator（2リンク） |
| 森林吸収 | `RULE-EN-SINK-WORKBOOK-V02` | 1 | signed_numerator / denominator（2リンク） |
| 木材生産 | `RULE-PR-TIMBER-KANAGAWA-V01` | 1 | numerator / denominator（2リンク） |
| 旧経済 | `RULE-LEGACY-EC-RENT-RATE` | 1 | rent（1リンク） |
| 旧生産性 | `RULE-LEGACY-PR-COMMERCE` | 1 | h / k（2リンク） |
| 旧生産性 | `RULE-LEGACY-PR-FIELD` | 1 | b / d（2リンク） |
| 旧生産性 | `RULE-LEGACY-PR-FOREST` | 1 | f / g（2リンク） |
| 旧生産性 | `RULE-LEGACY-PR-GH` | 1 | e（1リンク） |
| 旧生産性 | `RULE-LEGACY-PR-INDUSTRY` | 1 | i / j（2リンク） |
| 旧生産性 | `RULE-LEGACY-PR-PADDY` | 1 | a / c（2リンク） |

## 観測された単位と監査注意事項

- GH：`m2`、`JPY/m2/year`。シナリオ入力と面積の処理を理解せず加算しない。
- 炭素ストック：`t-d.m./ha`、`t-C/t-d.m.`、`t-C/ha`。バイオマスと土壌炭素の足し合わせの単位を確認。
- 家庭CO₂：`household`、`t-CO2/household/year`。地域配分ロジックは入力役割だけでは分からない。
- 森林吸収：`kha` と `kt-CO2/year`、または `10000 ha` と `Gg-CO2/year`。換算係数・符号規約に注意。
- 旧生産性：`10million_JPY/year`、`10000_JPY/year`、`million_JPY/year`、`1000_JPY/1000m2/year`、`ha`等。計算式を確認してから換算を確定。

この入力棚卸しでは**計算式の本文をまだ照合していない**。前工程で28/45原単位の**リンク済み観測値からの算術一致**が成立した一方、残り17値は`NOT_TESTED`。原資料・地理空間処理の完全再現は全45件について別ゲート。

## 次の実施

[tools/inspect_remaining_formulas.py](../tools/inspect_remaining_formulas.py) をMacの元SQLiteに読み取り専用で実行し、残る14規則の登録済み計算式と入力・検証仕様JSONのトップレベル項目名を表示。**観測値、原典内部内容、実装パスは表示しない**。その結果で既存計算式に忠実な算術照合器を設計する。元DB・係数値・登録状態は変更しない。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/inspect_remaining_formulas.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

## G2登録式確認の結果（Mac実行、2026-12-21）

`ES_K19G2_FORMULAS_INSPECTED`：14使用規則・17値。全14規則の`formula`が確認された。旧方式7規則は入力JSONがLISTで、実装参照なし。GH・炭素・家庭・森林吸収・木材の7規則は実装参照あり、入力JSON・検証JSONなし。

既存の登録式による算術照合へ進む。ただし`RULE-PR-GH-K15-FOOTPRINT-V01` の3値はシナリオの選択・Z03配分・建物面積との組合せが登録式の文章だけでは一意に定まらないため、算術一致を捏造せず`BLOCKED_GH_ALLOCATION_AND_SCENARIO_NOT_REEXECUTED` とする。

新設の[tools/audit_remaining_17_arithmetic.py](../tools/audit_remaining_17_arithmetic.py)は14規則のうち、算術式が特定できるものだけ観測値から照合し、一致／不一致／条件不足を分離する。単位は既存DBの記録に従い、未知の単位や曖昧な役割を仮定しない。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_remaining_17_arithmetic.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

**上記算術照合はまだMac未実行。** 元SQLite・原単位・原典ファイルへの書込みは行わず、ローカル`local_build/remaining_arithmetic/REMAINING_17_ARITHMETIC_LOCAL.csv`にIDと判定のみ記録。元原典からの再抽出や実装再実行は別ゲート。
