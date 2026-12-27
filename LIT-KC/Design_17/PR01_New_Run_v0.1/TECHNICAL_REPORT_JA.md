# LIT Knowledge Core / Computation Core — PR01新規診断Runの実証検収

2026年12月27日 | Asset: `LIT-KC-PR01-REAL-RUN-001` v0.1 | Run: `RUN-NEW-PR01-GH50-16-20261227-01` | **非本番・新規実行**

## 1. 目的・位置付け
Future Run Receipt v0.1（合成18/18）の次工程として、A02原本GH50ポリゴンIDラスタ、A03原本のPR01適用面積ラスタ、A02原単位レコードを実際に処理し、**旧A05とは完全に独立した新規診断Run**を実行した。過去のA03計算結果CSVは計算入力に使わず、独立比較にだけ使った。

この工程は、既存A03の全GIS計算を再実行したものではない。既存原本に保存された10m PR01適用面積ラスタ（A03の派生成果）から限定領域を抽出し、登録係数を掛けて新しい結果と行別レシートを作成する**実データ利用の下流限定計算**である。

## 2. 原資料・演算条件
- GH50ポリゴンIDラスタ：A02 `GIS_and_report/candidate_polygon_ids_GH50_GH75_PRIVATE.tif`、EPSG:32654、10m。
- PR01対象面積ラスタ：A03 `GIS_and_report/PR_denominator_and_proxy_PRIVATE.tif` の第1バンド。実体バイトSHAは `RUN_REQUEST_BEFORE.json` に封印。
- 原単位：A02 `workflow/inputs/baseline_snapshot.csv` の `VAL-11808141b5e4b03e3991803205efee8cf9da0b230a29bcdd652c4a4107ad1843`。係数 **0.1059322033898305 JPY/m²/year**、Rule `RULE-PR-TIMBER-KANAGAWA-V01` 版1、候補・未承認。
- 地理範囲：GH50 polygon ID **16**（first audited test polygon with eligible area > 1,000m² を選定、34 raster cells）。土地利用参照年2015、原単位年2024、評価年2024を区別。
- 計算：`eligible_m2 × candidate_coefficient`。適用対象0セルは NULL + `NOT_APPLICABLE_ZERO_ELIGIBLE_AREA` を記録。ゼロ値への置換は禁止。
- 入力ZIPはPrivate Libraryの登録済み原本を再使用（A02 ZIP / A03 ZIP）。原本と正式DB・Viewerに書き込みなし。

## 3. 実データ計算結果

| 項目 | 数値 |
|---|---:|
| 対象GH50ポリゴンID | 16 |
| 対象10mセル | **34** |
| 数値を持つセル | **15** |
| NULLセル | **19** |
| 係数適用面積 | **1,500.0 m²** |
| PR01森林生産代理評価額 | **158.898305084746 JPY/year** |
| A03原本保存済GH50 ID=16のeligible_m2 | 1,500.0 m² |
| A03原本保存済の同評価額 | 158.898305084746 JPY/year |

A03の同じポリゴンについて、保存済み値との独立照合が一致した。これは数値整合性であり、元A03歴史的Runの再認証ではない。

## 4. 新規Runと証拠採録
1. **実行前**に `engine_pr01.py`・`CONFIG.json`・`ENVIRONMENT.json` と3入力ファイルのバイトSHAを確定。`RUN_REQUEST_BEFORE.json` および `PRE_RUN_SEAL.sha256` を計算前に実書込。
2. **実行時**に実ラスタから対象34セルを抽出し、15値・19NULLの新規結果CSVを作成。各セルにrun_id / row_key / Value ID / Rule ID / 版 / source refs / status / NULL reasonを付与した `ROW_RECEIPTS_PRIVATE.jsonl` を同時発行。
3. **実行後**に `RUN_RECEIPT.json` で元入力指紋・出力CSV SHA・行別レシートSHA・集計SHAを関連付けた。Runは `RUN-NEW-*` で、旧A05の履歴IDとは無関係。
4. **別コードの検査** `verify_real_run.py` は元A02/A03 ZIPのラスタとbaselineを再読し、出力CSV・34行レシートの双方向完全一致、値・NULL・版・CRS・年度・分母を検証した。**34/34照合PASS**。
5. 16負試験（入力指紋・出力改ざん・行欠落・レシート欠落・重複・違う年／CRS／分母／Rule・NULLの0置換等）は**16/16 PASS**。テストでは改変した別コピーを使い正本は変更していない。

## 5. 認証・科学的判断の境界
- **NEW_RUN_ROW_LINK_CHECK_PASS**：今回のローカル非本番Runが出力した34行の完全性と証拠リンク、元ラスタからの演算再計算は検証された。
- **ACTOR_CRYPTOGRAPHIC_ATTESTATION HOLD**：実行環境外の署名/第三者証明や不変タイムスタンプは実装していない。これを認証済み本番Runの証拠とはしない。
- **SCIENTIFIC_APPROVAL HOLD**：PR01の森林生産原単位は県域候補代理値であり、実地の真値や他地域精度を保証しない。
- **HISTORICAL_A05_ROW_VERIFIED=0**：旧A05数値2,622行は引き続きROW_TRACE_CANDIDATE。過去の行へ新Run IDを付与しない。
- **SHADOW_MODE NO-GO**：本番システム、正式原単位DB、既存Knowledge Core、Viewer、旧SQLiteの変更なし。

## 6. 保存検収・ゲート
`RUN_REQUEST_BEFORE.json`、封印SHA、コード・環境・設定・出力、元行別レシート、検証スクリプトと負試験、報告図版HTML/PDF、manifestとZIPを別資産 `LIT-KC-PR01-REAL-RUN-001` として新規登録。GitHubは公開可能な技術報告とコードのみ。Private行別データはDriveに保存。ZIP再取得SHA/CRC、Master Catalog登録・回読を保存完了条件とする。工程終了後、研究責任者ゲートで停止。

## 7. 方法上の限界と次段階
このRunはA03派生ラスタを利用した実データの下流計算であり、元の土地利用・GH重複除去アルゴリズムの全工程は再実行していない。独立計算環境での署名・真正な時刻・元Mac係数SQLite直接照合は対象外。適用範囲を1 GH50ポリゴンに限定。全36系列、本番shadow、Viewer統合は別承認とする。
