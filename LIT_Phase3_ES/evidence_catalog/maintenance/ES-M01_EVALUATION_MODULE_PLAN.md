# ES-M01 — Zone×土地利用景観×原単位の評価プレビュー（Phase3-1）

開始：2026-12-21。**計算エンジンの最初の実装を追加した。LIT本体のViewer接続・Z03実データ接続・正式運用受入は未完了。**

## 入力と計算の単位

[tools/evaluate_zone_landscape.py](../tools/evaluate_zone_landscape.py) は、既存の生成済み統合SQLiteの`indicators`（12件）、`baseline_values`（45件）、`indicator_transfer_profiles`（12件）を**読み取り専用**で使う。

1行は「Zone×土地利用景観区分×指標」への入力。CSVの必須列：
`zone_id,landscape_class,item_id,value_id,basis,quantity,quantity_unit,accept_provisional`

- `zone_id`: 既存Z03のゾーンID（実データ使用時。未割当0をそのまま評価対象にしない）。
- `landscape_class`: LIT-ES正式16区分のコード（**ここでは推測によるコードの自動生成や14/15区分の流用をしない**）。
- `item_id`: EC-01等の評価指標。
- `value_id`: 適用する45件のbaseline値から**明示的に指定**。プログラムは候補を自動選択しない。
- `basis`: 指標カタログの`denominator`と完全一致させる。面積の種類を区別（例：`paddy_area`, `greenhouse_area`, `land_area`, `gross_floor_area`, `household`）。
- `quantity`: そのZone×景観区分に該当する測定量。負値・非有限値は禁止。
- `quantity_unit`: `m2`または`household`。登録係数の単位とも一致が必須。
- `accept_provisional`: `yes`の場合だけ数値計算を許可する。ただし、**これは研究用の暫定計算実行への明示的同意であって科学的承認ではない**。

計算は`result = quantity × coefficient.value`。単位整合した量だけ計算し、系統別・期間別の集約はまだしない（炭素ストックとCO₂フロー、経済価値と生産額を誤合算しない）。

利用可能な単位：
`JPY/m2`, `JPY/m2/year`, `t-C/m2`, `t-CO2/m2/year`, `t-CO2/household/year`, `MJ/m2/year`。
`1/year`など、別の分母や乗数を要する原単位は`BLOCKED`とし、無理な換算を行わない。

## 適用ゲートと監査の継承

- `coefficient_id` と `item_id` が一致すること。
- `basis` がその指標の分母と一致すること。
- 係数に`region_code`が登録されている場合、`--region-code`で**一致する同一地域コード**を指定すること。他地域への転用を自動許可しない。
- `accept_provisional=yes`が必要。候補やlegacyを正式承認したことにはしない。
- transfer profileの`Not_assessed`を維持し、地域移転を承認しない。
- ES-K19で**リンク済み算術一致41/45、家庭CO₂不一致1、GH条件保留3**。この監査状態をもって係数の科学的承認はしない。とくに家庭CO₂とGHの未解決4値は、現行M01で **登録済み `rule_id` に基づく暫定ブロック**（`ES_K19_UNRESOLVED_VALUE_BLOCKED`）を実装し、`accept_provisional=yes`でも計算しない。現行M01は値別監査台帳そのものは自動ロードしていないため、M02で値レベルの品質ゲートを統合する。

## 実行例

最初に既存の原単位統合SQLiteを準備する（既存DBを置換しない）。既存ファイルがある場合は、同名の生成を繰り返さない。

```bash
cd ~/Downloads/LIT_GitHub
git pull --ff-only
python3 LIT_Phase3_ES/evidence_catalog/tools/build_integrated_registry.py \
  --output LIT_Phase3_ES/evidence_catalog/local_build/lit_es_coefficient_catalog_es_m01.sqlite
```

事前に、**正式Z03×景観16区分の数量表と人手で確認した係数IDを入力CSVに準備**する。データがまだ整っていなければ、実データの評価は実行せず、合成テストを先に使う。以下の`--input`は利用者が実測データから作るCSVであり、リポジトリに存在すると仮定しない。

```bash
python3 LIT_Phase3_ES/evidence_catalog/tools/evaluate_zone_landscape.py \
  --catalog-db LIT_Phase3_ES/evidence_catalog/local_build/lit_es_coefficient_catalog_es_m01.sqlite \
  --input /path/to/local_zone_landscape_inputs.csv \
  --region-code 14205 \
  --output-dir LIT_Phase3_ES/evidence_catalog/local_build/es_m01_preview_run01
```

`--region-code 14205`は**藤沢市のみを明示する例**。評価対象と登録値の地域コードが異なる場合、該当行は`SOURCE_REGION_MISMATCH_OR_UNSPECIFIED`。同じZoneに他自治体の係数を一括適用するものではない。

- ローカル結果：`ZONE_CLASS_INDICATOR_PREVIEW.csv`、`PREVIEW_SUMMARY.json`。
- 正常な暫定計算結果は`PROVISIONAL_CALCULATED`、条件不一致は`BLOCKED`。
- 出力フォルダが存在すれば上書き拒否。元DBには一切書き込まない。
- 原典個票・制限付きファイル・ローカル値別レビューはGitHubへ公開しない。

## 合成テスト

```bash
cd ~/Downloads/LIT_GitHub/LIT_Phase3_ES/evidence_catalog/tools
python3 -m unittest -v test_evaluate_zone_landscape.py
```

このテストは架空データのみを使い、乗算・暫定利用拒否・分母不整合・面積単位不整合を確認する。**実データに対するMacでの受入は未実施**。

## 次の具体工程：ES-M02の二系列並列構造（設計確定）

**2026-12-21 設計更新：** [ES-M02空間評価アーキテクチャ](ES-M02_SPATIAL_EVALUATION_ARCHITECTURE.md)を正式方針とする。共通の10m土地利用景観区分図を確定後、①Z03地域カルテ（Z03格子IDで直接集計）と②同質土地利用景観ポリゴン（連結する同一区分セルをZ03境界で分割せずポリゴン化）を**並列に生成**する。結果は目的が異なるため相互加算しない。

現在のES-M01実装は`zone_id`前提の暫定計算器であり、二系列に対応済みではない。ES-M02では`unit_type`・`unit_id`によって評価単位を一般化し、計算ゲートを共有する。係数IDの用途別選定規約、ES-K19値別検証ゲート（規則IDによる一時遮断から値ID管理へ移行）、Viewer読み込みを後続で実装する。

**実装前提：** GeoFM景観区分と土地利用区分の対応・不一致補正、GH等の施設情報による独立区分、16区分コード表・10m区分図を確定する。Z03×同質ポリゴンの空間交差は標準処理に入れない。
