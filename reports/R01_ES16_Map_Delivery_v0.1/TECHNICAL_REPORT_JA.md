# R01 LIT-ES 土地利用景観16区分・MapLibre地図データ契約 v0.1
2026-12-23｜R00研究責任者検収後のR01実施｜**STATIC_DATA_PASS / BROWSER_HOLD / SCIENTIFIC_APPROVAL_HOLD**

## 1. 目的・決定事項
LIT-ESは独立したMapLibre Viewerで、基底地図は**土地利用景観16区分**。LIT-AE（旧LIT 1）のAE景観15区分とは別体系。LIT-AEの既存Viewer・Release・Data Coreを変更しない。旧A02のGH50/GH75を科学的に未承認な代替シナリオとして保持し、どちらも正式採用しない。

## 2. 使用した原本・実バイト照合
- ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip（SHA256 `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9`）、GIS_and_report/candidate_landscape16_GH50_GH75_PRIVATE.tifとclass_legend_DIAGNOSTIC.csvと候補Polygon GPKG。既存RUN_MANIFESTのinput/approvalと一致。
- ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip（SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`）。viewer_payload_PRIVATE.jsonのZ03 gridを元10m格子で回収。
- LIT-AE 07f1 MapLibre generator v1.1の表示分離原則（EPSG:32654 10mの属性を直接選択、表示PNGのみEPSG:3857 5m間隔に再サンプリング）を確認して同じ方法を採用。
**元GIS/JSON、GH割当、価額推定の再演算はしていない**。元Zipは不変。

## 3. 出力：非公開MapLibre表示データパッケージ
ファイル：`LIT_ES_R01_ES16_diagnostic_map_v0.1.2_PRIVATE.zip`
- サイズ 336,994 byte
- SHA256 `f7818fc14f429540cdf021c5b59d0bfe5c9d0e3b4f34d028ecc6d9bb84eb2009`
- 同一入力の再現用 `build_r01_v0.1.2.py`、`PACKAGE_MANIFEST.json`、説明ファイルを同梱。パッケージはこの調査時の非公開セッション出力であり、**GitHubへ原GIS/地図PNGを公開転記していない**。

| 出力 | 内容 |
|---|---|
| `landscape16_GH50_mercator.png`、`landscape16_GH75_mercator.png` | MapLibre用RGBA表示PNG 1073×1007。透明ピクセル=無効/外側。描画の色は暫定。 |
| `class16_GH50_utm54_u16.bin`、`class16_GH75_utm54_u16.bin` | 元の10m格子の分類番号。431×402、little endian uint16、NoData=65535、row-major。クリック時の属性正本。 |
| `z03_utm54_u16.bin` | A05からのZ03地域コード、同じ10m格子、little endian uint16。 |
| `class_legend_DIAGNOSTIC.csv` | 16型の原辞書を保持、暫定表示色のみ追加。すべて`UNAPPROVED_16_CLASS`。 |
| `class_counts_DIAGNOSTIC.csv` | 両シナリオの16区分ごとの面積・セル数、保存照合用。 |
| `map_contract.json` | 分類体系ID/版、EPSG:32654グリッド、EPSG:3857表示PNG範囲/サイズ/四隅座標、パレット注意、入力SHA。 |
| `sample_cells_108.json` | 108固定サンプルの行・列と両分類/Z03値。ブラウザでの点検参照。 |
| `PACKAGE_MANIFEST.json` | 出力11ファイルのSHA-256、サイズ、STATIC検証記録。 |

## 4. 実測数値と検査
| 項目 | GH50 | GH75 |
|---|---:|---:|
| 原格子 | 431×402、10m | 同左 |
| CRS | EPSG:32654 | 同左 |
| 有効セル | 167245 | 167245 |
| 型数 | 16 | 16 |
| 施設農業候補（code 160） | 2,121セル / 21.21ha | 1,502セル / 15.02ha |
| 列挙した型別セル面積の総和 | 16,724,500m² | 16,724,500m² |
| 同質景観候補Polygon（既存A02 GPKG） | 7,255 | 7,264 |
| PNG表示画素 | 1073×1007 | 同左 |

2案の異なる元格子セルは**619**（6.19ha）で、GH50の160からGH75で別の既存型に戻るセルである。元A02の扱いどおり、これはGH閾値の科学的採否を決める根拠ではない。

静的検査：原本ZIP SHA/CRC、両band CRS/transform/有効マスク、16型の完全対応、NoData、面積保存、code160の件数、A05 Z03の非ゼロ域と有効域の一致、PNG alpha/保存後読み戻し、11ファイルのSHA/サイズ全一致、ZIP CRC**PASS**。表示色は**PROVISIONAL_DISPLAY_COLORS**であり分類公式色ではない。

## 5. LIT-ES MapLibre接続契約
- 元格子：EPSG:32654、transform `[10,0,354260,0,-10,3919300]`。セル原点、row/colはMapLibreからクリック点WGS84→Proj4で逆変換して算出。選択値は**PNGのRGBから逆算しない**。
- 表示：EPSG:3857、ピクセル中心で元10mセル最近傍サンプリング、5投影m/pixel、mercator bounds `[15517375,4214305,15522740,4219340]`。MapLibre Image SourceにWGS84 TL/TR/BR/BL四隅（`map_contract.json`）を渡す。PNGと元格子の投影差に注意。
- 観察単位：ES16セル、Z03、同質ポリゴンは別ID。候補ポリゴン原本は既存A02 GPKGにあるため今回の軽量配布物へ重複同梱しない。必要なときに既存資産から取得。
- LIT-AEは独立アプリ。AE15からのコード値コピー/暗黙Crosswalkは禁止。
- 初期Inspector：クリック地点、元セルrow/colと中心座標、Z03、GH50/GH75分類番号・型名、分類候補ステータスを必須にする。

## 6. 受入ゲートと保留
- **R01-STATIC-PASS**：公開不可な原本を変更せず、MapLibreへ供給する表示PNG/10m分類bin/Z03/辞書/manifestを生成・検証した。
- **R01-BROWSER-HOLD**：実MapLibre上のPNG四隅、地図表示、クリック位置と元分類一致、凡例、切替、無効域表示、スマートフォンの動作は**未試験**。これらはR02でテストし、実試験PASSまで機能の完了とは呼ばない。
- **R01-SCIENTIFIC-HOLD**：GH50/75の採用、施設農業の機能分母、分類精度、原単位・価額評価の科学的承認は未実施。
- 研究責任者によるR01静的成果の検収まで**R02へ自動進行しない**。

## 7. 保存・履歴
v0.1試作、v0.1.1静的検査改善、v0.1.2実装コード同梱の別版。中間成果を歴史から消さない。正本はR01 v0.1.2の非公開ZIP、公開可能な仕様・技術報告（本書、図版HTML、SVG）およびMaster Catalogの所在索引。正式Mac/Drive移管の検証は別工程。

## 8. 根拠
`wyan60/LIT/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json`、`ES-M02-A05_integrated_validation_v0.1/RUN_MANIFEST.json`、`wyan60/note/LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh`、`specifications/LIT_Cross_Phase_Specification_v0.8.md`、R00 v0.2受入。


## 9. 正式保管・回読（2026-12-23）
非公開成果をChatGPT Personal Libraryの `/LIT_R01_Private/LIT_ES_R01_ES16_diagnostic_map_v0.1.2_PRIVATE.zip` にアップロード。保存した原バイトをLibraryから再取得し、336,994 bytes、SHA-256 `f7818fc14f429540cdf021c5b59d0bfe5c9d0e3b4f34d028ecc6d9bb84eb2009`が元ZIPとバイト一致（`cmp` exit 0）。ZIP内11ファイルはmanifest SHA・サイズ全件一致。原入力データは不変。
資産ID `LIT-P3-ES-R01-MAP-001` によりASSET/LOCATION/DATASET_REGISTERへ正式索引登録（非公開原画像・GIS原本をGitHubへコピーしない）。工程台帳R01＝`STATIC_DATA_PASS__LIBRARY_READBACK_PASS__DIRECTOR_GATE`。**R02は未着手、R01の研究責任者検収待ち。**
