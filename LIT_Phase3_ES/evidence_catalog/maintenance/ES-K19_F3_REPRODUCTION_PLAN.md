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

## F3実行結果（2026-12-21 Macログ）

ユーザーが `99c9995` まで更新したMac環境で読み取り専用プログラムを実行し、`ES_K19F3_PREFLIGHT_COMPLETED` を確認。

| 規則 | 登録値 | 観測値系譜リンク | 一意な観測ID | 入力役割 |
|---|---:|---:|---:|---|
| `RULE-EC-URBAN-L01-MEDIAN-V01` | 16 | 244 | 119 | comparable_point 236 / price_unit_definition 8 |
| `RULE-PR-PADDY-V01` | 12 | 24 | 20 | numerator 12 / denominator 12 |

地価の変数：`l01_price`, `jpy_per_m2_factor`。DB式：`median(L01 JPY/m2, same municipality/use, urbanization, 5km bbox, n>=3)`。入力JSONなし、実装参照あり、検証JSONなし。

水田の変数：`rice_output`, `rice_output_raw`, `paddy_area`。DB式：`P = rice_output_jpy / (paddy_area_ha * 10000)`。入力・検証JSONあり、実装参照なし。

**判定：観測入力の存在と式の確認PASS。独立再計算はNOT_TESTED。** 地価では同じ観測IDが複数の原単位にリンクする可能性がある。比較地点のフィルタと単位定義を抜きに中央値を算出して採用しない。水田の原資料の計上単位と変換は入力仕様に照合して確定する。

元の観測値は非公開のローカル `TOP2_RULE_INPUTS_LOCAL.json` にのみ保管。GitHubへアップロードしない。

## F4：原単位28件のリンク済み入力による算術照合（実行待ち）

[tools/audit_top2_arithmetic.py](../tools/audit_top2_arithmetic.py) を追加した。元SQLiteを読み取り専用で開き、登録済みの `coefficient_lineage` と `source_observations` の観測値を用いて試算する。

- 地価16値：`comparable_point` の `l01_price` の中央値。観測値単位の明示的な換算、最低3点、一価値内での観測ID重複なしをチェック。**5km範囲・用途・市町村条件で観測点を選んだ処理を独立に再実行するものではない**。
- 水田12値：`numerator`（rice_outputまたはrice_output_raw）と`denominator`（paddy_area）が各1件あるときに `JPY/(ha*10000)` を計算。認識できない単位や不明な値は判定保留。
- 結果は `LINKED_ARITHMETIC_MATCH`、`LINKED_ARITHMETIC_MISMATCH`、`BLOCKED_*` の区分で保持。**数値を推測・補完せず、対象に原典の選定妥当性を含めず、科学的再現性PASSとは呼ばない。**
- 値や原典個票はターミナルには表示せず、ローカルCSVには値ID・規則ID・判定のみを記録する。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_top2_arithmetic.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

この結果で単位の未定義や候補点選定の不一致が見つかった場合、元DBを修正せず、原典に従う検証手順を追加する。

## F4実行結果とF5単位診断（2026-12-21）

利用者がMacで`1aa43f4`まで`git pull`し、`audit_top2_arithmetic.py`を実行。

| 計算規則 | 対象 | 算術照合結果 |
|---|---:|---|
| `RULE-EC-URBAN-L01-MEDIAN-V01` | 16 | **LINKED_ARITHMETIC_MATCH: 16/16** |
| `RULE-PR-PADDY-V01` | 12 | **BLOCKED_UNIT_OR_VALUE: 12/12** |

地価の一致は登録済み比較地点観測からの中央値計算の一致。5km bboxや自治体・用途の候補点抽出工程の独立再実行ではない。

水田12件は**算術不一致ではなく計算保留**。原因は観測値の単位や数値形式を現行の算術検査器が解釈できなかったこと（どちらかは未判定）。原単位値と元DBは不変。

次に[diagnose_paddy_units.py](../tools/diagnose_paddy_units.py)をMacで実行する。原典の観測値・地域・資料IDを表示せず、観測の入力役割、変数名、単位表記、数値形式の分類と件数だけを報告する。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/diagnose_paddy_units.py --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
```

判定は`F4地価：リンク算術一致`、`F4水田：BLOCKED（原因究明中）`、`独立した原典取得・空間抽出の完全再現性：NOT_TESTED`として保持。

## F5診断結果・F4算術監査器の単位対応修正（2026-12-21）

利用者Macの`ES_K19F5_UNIT_DIAG_COMPLETED`結果で、24観測リンクは次の3種で全件`FLOAT_FINITE`：

| input_role | variable_name | recorded_unit | 件数 |
|---|---|---|---:|
| denominator | paddy_area | ha | 12 |
| numerator | rice_output | JPY/year | 4 |
| numerator | rice_output_raw | 10million_JPY/year | 8 |

従前F4の`BLOCKED_UNIT_OR_VALUE` 12件は、上記の`/year`表記を監査側の許容単位に含めていなかったことによる**実装上の解釈不足**。原単位の計算値の不一致と誤認しない。

[算術照合器](../tools/audit_top2_arithmetic.py)に明示換算を追加：
- `JPY/year` → `JPY/year`、倍率1
- `10million_JPY/year` → `JPY/year`、倍率10,000,000
- `ha` → `m²`、倍率10,000（既存ロジック）

原単位は `JPY/m²/year`。原DB・台帳・原典データは変更なし。**修正コードをMacで再実行するまで、水田12件は判定保留のまま**。

再実行では過去のローカル出力を残すため、**別の出力ディレクトリ**を指定する：

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_top2_arithmetic.py \
  --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite" \
  --output-dir LIT_Phase3_ES/evidence_catalog/local_build/arithmetic_check_f5
```

この検証はDBに登録済みの観測値からの**リンク算術照合**であり、外部原典の独立再取得・原資料からの転記監査・空間抽出ロジックの独立再実行ではない。

## F4再実行：登録済み観測値からの算術照合28/28一致（2026-12-21）

利用者のMac実行で、GitHub `main` を `7f87323` → `ad135ac` に更新し、単位換算修正後の監査器を**別ディレクトリに**実行した。

```bash
python3 LIT_Phase3_ES/evidence_catalog/tools/audit_top2_arithmetic.py \
  --reference-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite" \
  --output-dir LIT_Phase3_ES/evidence_catalog/local_build/arithmetic_check_f5
```

`ES_K19F4_ARITHMETIC_COMPLETED`

| 規則 | 算術一致 | 保留 | 不一致 |
|---|---:|---:|---:|
| `RULE-EC-URBAN-L01-MEDIAN-V01` | **16** | 0 | 0 |
| `RULE-PR-PADDY-V01` | **12** | 0 | 0 |
| **計** | **28** | **0** | **0** |

**受入判定：リンク済み観測値からの算術整合性 PASS 28/28（45件中62.2%）**。

これまでの `BLOCKED_UNIT_OR_VALUE` 12件は登録単位 `JPY/year` および `10million_JPY/year` の解釈未対応に起因し、監査器の明示換算を追加することで算術一致を確認した。**原単位の登録値、元DB、出典ファイルは変更していない。**

**未実施**：国土数値情報L01の比較地点抽出（自治体・用途・5km bbox・n>=3）、原典農業統計からの数字の独立転記・分母定義、計算式・地域の科学的妥当性、残る17係数の算術照合。ゆえに「28件の完全再現性PASS」とは呼ばない。

今回の出力は `local_build/arithmetic_check_f5/TOP2_ARITHMETIC_AUDIT_LOCAL.csv` に保存され、gitignore対象である。
