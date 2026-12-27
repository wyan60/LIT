# LIT K2 A04上流Formulaの原本直接照合とA05評価系列の再検証 — v0.1

2026-12-27 | `LIT-KC-K2-A04-UPSTREAM-001` | 読取専用 | 研究責任者ゲート

## 1. 研究目的と位置付け
前工程 `LIT-KC-K2-FORMULA-OCR-001` はA05によるA04環境性成果の取込コードのみを確認し、A04上流のEN01/EN02/EN04演算がHOLDであった。本監査は**正式に保存されていた元A04 Private ZIPを直接読み、計算式、原単位、画像ラスタ結果、A05保存値、NULL境界を再検証**する。元実行自体を認証し直すのではない。

## 2. 原本とバイト同一性
- A04 `ES-M02-A04_PRIVATE_environment_v0.1.zip` 5,730,880 bytes, SHA256 `ba6e5dba33ed738dac4b3df0470d5c83e26aad32d71c021c04d3592aeca03e65`、39メンバー、CRC PASS。
- A05 `ES-M02-A05_PRIVATE_integrated_validation_v0.1_2.zip` 16,727,397 bytes, SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`、CRC PASS。
- A02 `ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip` SHA256 `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9`、CRC PASS。A04 `code` と `config` の内蔵INPUT_MANIFEST SHA一致。元A02 baseline CSVのバイトSHAもA04 INPUT_MANIFESTと一致。
- 元A04コード `workflow/evaluate_environment.py` （13,624 bytes、SHA `788548bde72cf1d271680e19e9219b3b06227fb6ee329081b745fca7572afb4c`）、設定 `workflow/config.json`（SHA `9f8b833708af841ccbe125fc5c06bff8391f21624e6dde80127c26cd13dfd5d4`）。A04のラスタ `GIS_and_report/EN_cell_diagnostic_PRIVATE.tif` はEPSG:32654、10m、14バンド、対象167,245セル。

## 3. 上流で確認した数式と対象
**EN01（炭素ストック、t-C）**：A04スクリプトL28–30でA02 baselineの `value_id` を引き、L58–87でH27森林2コードと水田2コードについて個別ポリゴンの10mセル交差を計算し、重複正面積を両方から除去。L87：`stock = forest × sf + paddy × sp`。原単位は森林 0.01463 t-C/m²（baseline2012参照）、水田 0.007138 t-C/m²（年役割不明）である。既存K14値29,085.99 t-Cは再計算しない。新規診断の合計は **29,089.255507 t-C**。

**EN02（年間CO₂吸収、t-CO₂/year）**：L87：森林面積 × 2012教材候補 -0.000311064077 t-CO₂/m²/year、または2024 NID参照候補 -0.000228448978 t-CO₂/m²/year。新規診断の総量はそれぞれ **-495.964442** / **-364.241898 t-CO₂/year**。負値は吸収。2012/2024は係数参照の違いで、地域がその期間に変化したと解釈しない。

**EN03（住宅CO₂）**：L16–33でK14既存Z03結果をそのまま再利用。A04新規のGHポリゴン按分はなし。K19連結原典の不一致は未解決。建物数を世帯数へ変換しない。今回の新規監査の対象系列にEN03/K14を混ぜない。

**EN04（建物エネルギー）**：L89–124。建物ITEM011の延床面積を取得ROIの建物ジオメトリ面積でセル按分し、用途・延床規模を条件付きでK18u候補辞書と照合。候補用途であっても複合110・郵便62・原単位Q1/median/Q3不揃いは除外。一次エネルギー原単位 `MJ/m²/year` と電力原単位 `kWh/m²/year` は別計算で、全燃料CO₂は**未算定NULL**。K18u元原単位ZIPそのものは今回独立のバイト実査をしていないので、正式な原単位適用性の科学判断はHOLD。条件付き算定延床面積は **214,174.175 m²**／全用途配分延床 **2,911,521.449 m²**。中央値一次エネルギー **326,899,470.536 MJ/year**、電力 **22,703,050.621 kWh/year**。部分推計を地域全体の実量に読み替えない。

**空間条件と欠測**：L135–156で14バンドをZ03・GH50・GH75等6集計経路へ算出。ENERGY有効面積のないポリゴン/区域はEN04を空文字出力し、A05側でNULLに維持（0へ置換しない）。Z03ではA04新規診断が31行なのに対してA05に空1地区が追加される。

## 4. 独立の保存結果照合
- A04元14バンドラスタ全セルで**EN01・EN02旧・EN02 NIDの各式**をA02の現物候補値から再演算し、全セル数値一致を確認。
- A04ラスタの全14バンド集計と元A04 `SUMMARY_PRIVATE.json` が一致。
- A04出力CSV（Z03 31、GH50 7,255、GH75 7,264行）とA05正式保存SQLiteの対応する10系列×（32＋7,255＋7,264）を全行結合。**145,510/145,510 比較PASS、不一致0**。系列ごとのA05空Z03 1地区はNULLのまま。EN04_CO2は全14,551行NULLのまま。**これらは保存系列同士の整合性で、旧行のRun/Row署名の検証ではない。**
- 炭素の旧K14と新A04の差は、共通係数下の空間計算結果の差であり、独立絶対精度ではない。科学的用途別判断は既存G2 Decision Recordを保持。

## 5. A04からA05への10系列対応

| A05 metric_key | A04値列/意味 | A05行数 | 数値行 | NULL行 | 不一致 |
|---|---|---:|---:|---:|---:|
| EN01 | EN01_t_C | 14,551 | 4,312 | 10,239 | 0 |
| EN02_NID | EN02_NID2024_t_CO2_year | 14,551 | 3,717 | 10,834 | 0 |
| EN02_legacy | EN02_legacy_t_CO2_year | 14,551 | 3,717 | 10,834 | 0 |
| EN04_primary_Q1 | EN04_primary_Q1_MJ_year | 14,551 | 919 | 13,632 | 0 |
| EN04_primary_median | EN04_primary_median_MJ_year | 14,551 | 919 | 13,632 | 0 |
| EN04_primary_Q3 | EN04_primary_Q3_MJ_year | 14,551 | 919 | 13,632 | 0 |
| EN04_electric_Q1 | EN04_electric_Q1_kWh_year | 14,551 | 919 | 13,632 | 0 |
| EN04_electric_median | EN04_electric_median_kWh_year | 14,551 | 919 | 13,632 | 0 |
| EN04_electric_Q3 | EN04_electric_Q3_kWh_year | 14,551 | 919 | 13,632 | 0 |
| EN04_CO2 | NO_BAND | 14,551 | 0 | 14,551 | 0 |

## 6. リスク・保留・研究責任者検収
1. **TECHNICAL SOURCE/ROW VALUE CONSISTENCY PASS**：元A04スクリプト・設定・係数参照・結果ラスタ・A05輸入が数値整合。検査20項目PASS。
2. **SCIENTIFIC APPROVAL HOLD**：EN01県・全国の炭素原単位の地域適合性、EN02年次変化の実測性、EN04条件付きDECC用途・規模別適用性と建物分母近似は科学的正式採用ではない。
3. **HISTORICAL EXECUTION RECEIPT HOLD**：旧A05 2,622 PR01の先行判断同様、A04→A05行への新Run ID後付けなし。各旧行 `ROW_VERIFIED` 昇格なし。
4. **K18u SOURCE BYTE ACCESS HOLD**：元A04が参照した独立K18u ZIP・正式係数DBの実体再読はこの工程で未実施。ただし元A04スクリプト内の参照方式、既存各A04結果値は直接検査した。
5. **UNCHANGED**：正式SQLite、旧A05/旧A04、原単位DB、Viewer、景観原本の全て読取専用。K3モデル推定／K4統合は開始しない。現行ESにはPPPを導入しない。

## 7. 再現手順・管理
本書のコードメンバー、原本SHA・系列数値は対応表CSV、テスト結果、JSONに収録。今後、原本3 ZIPを保管先から再取得し、`A04_A05_TEN_SERIES_RECONCILIATION.csv`の系列/NULL/数値を再照合できる。原本ZIPは公開成果ZIPには含めない。研究責任者による科学的・意味論的採用ゲートで停止する。
