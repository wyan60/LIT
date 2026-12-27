# LIT Tier 1 — PR01のValue・Rule原単位レコード追跡と歴史的Run判定
2026年12月27日｜v0.1｜読取専用監査｜**VALUE RECORD PASS・RULE REFERENCE PASS・HISTORICAL RUN HOLD**

## 1. 目的と検査範囲
前工程で確認した旧A05 PR01の数値2,622行（A03原本との値・対象面積・適用面積一致）に対し、A03の設定が参照する**唯一のValue ID**をA02原本のbaseline snapshotから特定する。保存済み原本のSHAと値・ルール参照を実証する一方、当時の行別実行認証は独立に判定する。既存のA02/A03/A05や正式原単位DBへの書込みは行わない。

## 2. 取得原本とSHA
- A02原本ZIP：`ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip`、SHA256 `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9`、ZIP CRC PASS。
- A03原本ZIP：`ES-M02-A03_PRIVATE_productivity_v0.1.zip`、SHA256 `9bd84d53cdfe3933786039c64d23716878029594df2106abfd9b98250aaf3f4f`、ZIP CRC PASS、`RUN_MANIFEST`内部32/32件のSHA・サイズ一致。
- A02内部 `workflow/inputs/baseline_snapshot.csv`：13,996 bytes、SHA256 `e830b5b8f327fd62bf990e4ed9bf1c19b1c759323de40be869b94cd5ddc95462`。A03 `INPUT_MANIFEST`が宣言する当該SHAおよびA02 ZIP SHAとも一致。
- A03 config/code SHA：設定 `f17c0ed35ff483ed3cc70e6348b27c4daac52286fc452badd5307b3a64d4b081`、評価コード `50e8bf16188b4fa1eeabdaaf0908cb6edc2d73e0a4bef108d894b5b99b72bd7e` が宣言値と一致。

## 3. 元Value・Ruleレコード（A02 baseline snapshotの保存値）
| 属性 | 元レコード |
|---|---|
| Value ID | `VAL-11808141b5e4b03e3991803205efee8cf9da0b230a29bcdd652c4a4107ad1843` |
| coefficient_id | `PR-FOREST` |
| rule_id（参照） | `RULE-PR-TIMBER-KANAGAWA-V01` |
| value | `0.1059322033898305` |
| unit | `JPY/m2/year` |
| reference_year | `2024` |
| region_code / region_name | `14 / 神奈川県` |
| applicability | `forest` |
| status | `candidate` |

元レコードの適用限界：Prefectural all-forest average applied only to Kanagawa H27 forest classes. Includes nonproductive forest in denominator; spatial screening proxy. Does not represent local observed wood production.

**判定**：A02の登録値とRule IDへの参照は実体確認済み。ただし、Rule定義の独立した版と当時の行別実行レシートを確認したことにはならない。原単位の科学的正式承認ではない。

## 4. A03の実装・設定との関係
A03 `workflow/config.json`はPR01の指標PR-01、年2024、対象機能コード10300・10400、Value IDを1件、statusを`regional_candidate`として記録する。評価コード`evaluate_productivity.py`はbaseline CSVからIDをキーに登録値を取得し、PR-01でその係数を適用、対象面積（H27機能マスク－GH ABC被覆）×係数を集計している。A03実行前INPUT_MANIFESTのコード・設定・基礎データSHAも保存されている。

A03保存 `scenario_summary_PRIVATE.csv` のPR01：粗対象面積1,599,200.000000m²、適用対象面積1,598,879.877789m²、GH ABC除外320.122211m²、評価額169,372.868410JPY/年。`covered_m2 × 保存係数 = 169,372.868410 JPY/年`で保存総額と一致。

この面積・金額の内部一致は計算・原単位参照の技術的証拠であり、現実の森林木材生産額の独立実測値ではない。

## 5. 歴史的Runの認証限界
A03 RUN_MANIFESTには`prepare_manifest.py`、`evaluate_productivity.py`、`make_report.py`などの実行結果とログが残る。これは**Stage provenance**の証拠である。一方、実行日時・実行主体・環境・当時の個別出力行が一意のRun IDに署名等で結合したレシートは、本工程で調べた保存資料からは特定できない。Rule IDの参照は保存されているが、Rule実体の版付き適用と行単位Run真正性を混同しない。

したがって **A02_VALUE_RECORD_VERIFIED=PASS、RULE_ID_REFERENCE_VERIFIED=PASS、ROW_TRACE_CANDIDATE=2,622、ROW_VERIFIED=0、HISTORICAL_RUN=HOLD** とする。旧NULL11,929行の独立原因証明、原単位の地域適合・真値、本番shadowは引き続きHOLD/NO-GO。

## 6. 保存・再現と研究責任者ゲート
既存A02/A03 ZIPを読み取り専用でSHA/CRC照合→A02 baseline CSVとA03 manifestの一致→Value ID単一照合→A03 config・コード参照→保存シナリオの係数×対象面積確認→検収表作成。行キーや非公開ファイルは公開版に含めない。技術報告MD・図版HTML/PDF、監査JSON・証拠一覧・検証コード・SHA一覧を新規版として保存する。**次の候補はRule定義の原本とA03実行記録の追加探索。研究責任者ゲートで停止。**
