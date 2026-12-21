# ES-K19F3 — 上位2規則・28原単位の再計算準備（2026-12-21）

## F2実行ログから確定した規則別内訳

| 規則ID | 値数 | 実装参照 | 入力JSON | 検証JSON |
|---|---:|---|---|---|
| `RULE-EC-URBAN-L01-MEDIAN-V01` | 16 | YES | EMPTY | EMPTY |
| `RULE-PR-PADDY-V01` | 12 | NO | VALID_JSON | VALID_JSON |

**2規則計28/45（62.2%）。** 残る使用14規則の17値、未使用2規則は保留・保存。実装参照8規則、検証JSON3規則、入力JSON10規則は規則数の別集計であり、重複する。

## 再計算に向けた優先審査

- **地価（16値）**：計算式が意味する中央値の標本集合、空間検索範囲、年度、用途、同一数値の別登録を点検。実装参照があることはコード実体の検証済みではない。
- **水田（12値）**：原典の農業産出額と面積、分母の定義、単位換算、地区・自治体・基準年の組合せを検証。入力・検証JSONが存在してもコードが実装済みとは限らない。

## F3入力抽出（実行待ち）

[inspect_reproduction_inputs.py](../tools/inspect_reproduction_inputs.py) をMacで実行し、2規則の登録計算式、28値の観測値系譜、入力役割、観測変数を照合する。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/inspect_reproduction_inputs.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

- ターミナル：規則ID・各値件数・観測行数・変数名・計算式・入力/実装/検証仕様の登録状態。
- Macローカル詳細：`local_build/reproduction_preflight/TOP2_RULE_INPUTS_LOCAL.json`。**観測値や資料IDなどを含みうるためGitHubに公開・アップロードしない。**
- 式・条件を照合するまでは数式を推測して自動計算しない。
- 完了判定：今回のF3は**再計算の入力確認**であり、再現性PASSは独立計算後にのみ付与。

## 継続する研究基盤原則

式・入力の原典を優先する。非公開原本はMac内のみ。GitHubには公開安全な監査結果と実装・意思決定記録を登録。既存45係数の承認状態、版、原DB、元CSVを変更しない。
