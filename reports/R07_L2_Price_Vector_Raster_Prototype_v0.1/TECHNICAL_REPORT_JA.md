# R07-L2 v0.6｜道路線価ベクトル・10m地価代理面の非公開表示試作
2026-12-24｜**PRIVATE_SOURCE_READBACK_PASS / VECTOR_RASTER_STATIC_PASS / MAC_BROWSER_HOLD / SCIENTIFIC_APPROVAL_HOLD**

## 目的
研究責任者のR07次工程実行指示に基づき、LIT-ESのR07-L1 v0.5成功表示試作へ**既存A01 v0.8.0の道路セグメントと10m地価代理面を新規計算せず表示用派生物として接続**。原本のベクトルはベクトルのまま、既存10mラスタはラスタのまま扱う。AE v0.7系・正式Phase2 Releaseは不変更。

## 入力と選択回収
- `ES-M02-A01_PRIVATE_landprice_surface_v0.8.0.zip`：既存Library原本を取得し、SHA256 `2b75ef8fce624408651db9bbc41dad5c346b7df0d77c43eaf7b620cf3a202fdd`一致。内部`GIS_and_report/integrated_road_segments_v080_DIAGNOSTIC_PRIVATE.gpkg`、`landprice_surface_10m_v080_DIAGNOSTIC_PRIVATE.tif`を読取専用回収。
- `ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip`：SHA `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9`、同質景観候補ポリゴンの`gh50`=7,255、`gh75`=7,264を確認（**今回は表示レイヤ未追加**）。
- 派生の起点 `LIT-P6-MAP-LAYERS-001_v0.5_20261224_PRIVATE.zip`：地図共通パネルと現行AE/ES。元データ不変を検査。

## 元GISの直接検証
| データ | 構造・元CRS | 検査結果 |
|---|---|---|
| 道路価格統合セグメント | EPSG:32654、MultiLineString、14,417件、`seg_idx`／`raw_val`／`source`／`status`等 | 元GeoPackage読取PASS |
| 今回の表示用道路 | 上記のうちROI表示矩形＋200mと交差する**2,413件**を全線形状を保持したままEPSG:4326へ座標変換 | 元`seg_idx`をFeature.idとプロパティに保持しユニーク性、geometryタイプ検証PASS |
| 10m地価代理面 | EPSG:32654、431×402、5バンド、NoData=-9999 | raw代理値・参照道路距離・道路ID・由来コード・行政コード。source band1の有効167,245セル |
| 表示専用地価面 | EPSG:3857、1073×1007 RGBA（既存ES MapLibre画像範囲と完全一致） | 最近傍再投影、透明NoData、表示有効1,009,108画素、内部画像検査PASS |

元の価格データには公式R8由来と画像認識由来が混在する。**raw値は単位が未承認**であり、ここでは円/㎡や市場価格として正式表示しない。地価面は道路価格からの近傍代理であり、公示地価・取引価格・正規の固定資産評価額ではない。

## UI差分（ESのみ）
- `地図レイヤ`→`地価・道路（研究用診断レイヤ）`に、道路セグメント（**ベクトル線**）・最近傍地価代理面（**画像ラスタ**）の独立チェックボックスと地価面独立opacityを追加。既定は双方OFF。
- 地価道路クリックで元セグメントID・raw値・データ由来を読み取り、警告とともに表示。既存セルクリック・A05評価処理は残す。
- MapLibreの既存landscape/z03line/chosen-lineのレイヤ間に派生レイヤを挿入。Z03チェック、GH50/75・A05の計算状態と混同しない。
- AEディレクトリは派生元v0.5から変更せず、追加レイヤのないAEの既存検収状態を保持。
- オフライン/MapLibre起動失敗時の追加地価表示はHOLD（存在しない背景を偽装しない）。

## 静的・非破壊試験
- 元A01/A02 ZIP SHA照合PASS、元GPKG・GeoTIFFデータ形式・バンド名・CRS検査PASS。
- GeoJSON 2,413のID重複0、原線形状の型を保持、プロパティ確認、地価画像1073×1007・alpha/NoDataのpixel検査PASS。
- `app.mjs`、新`price_layers.mjs` のNode構文検査PASS。
- 既存ES Node試験4件 PASS（座標fixture、108セル、GH50 2,121/GH75 1,502、A05 27変種/81集計、R05 read-only）。
- 既存ESのA05 payload、GH50/GH75グリッド、Z03、景観画像のSHAは変更前後一致。
- `PACKAGE_MANIFEST.json`99ファイルのSHA/サイズ照合PASS、100エントリZIP CRC PASS。試作は**Macブラウザ・道路クリック・GPU描画未検証**。

## アーカイブと再現性
Private ZIP `LIT-P6-MAP-LAYERS-001_v0.6_20261224_PRIVATE.zip`：**6,359,991 bytes**、SHA256 **`92d0fba0f141c80a3745bf25aef7d7bba3d6bb9e7c2193381749994b130cec47`**。ChatGPT Private Library `/LIT_R07_Private/Prototypes/`へ保存、元ZIPと再取得の完全バイト一致・CRC PASS。
- 派生ビルドのスクリプト`LIT-P6-MAP-LAYERS-001_v0.6_build.py`（SHA `a8e250703125ebe2f783360cac5c4e301a7e5a095573543c8824521a961f22ec`）、検証スクリプト`LIT-P6-MAP-LAYERS-001_v0.6_verify.py`（SHA `aa9823bfab7b1ebc71a273a98f3eaefa07384180b369dd1e9694cc7398d4ed0b`）も同Libraryへ別保存・再取得バイト一致。元GISアーカイブが必要なビルド工程は既存正本から選択取得。スクリプトは私用の再現性資産であり公開GitHubに非公開価格GISを再配布しない。
- このGitHub報告には**元価格の個別座標・価格値・GeoJSON・Rasterの実バイトを含めない**。

## Mac検収手順
コード付き派生ZIPを新フォルダへ展開して最上位フォルダで：
```bash
python3 -m http.server 8787 --bind 127.0.0.1
```
`http://127.0.0.1:8787/lit-es-viewer/`をChromeで開く。地図レイヤ→地価・道路（研究用診断）で道路ON・地価面ON・opacity・独立OFF、Z03、道路クリックID・値・由来、通常セルクリックでA05評価継続、GH50/75切替を確認。次に入口からAEを開き、v0.5の機能が維持されるか確認。地価面の出典・単位が**未承認**という画面警告も必須。

**R07-L2 v0.6は静的検証PASS・Mac実ブラウザHOLD、科学的正式採用・公開配信許可とは別。R07-L2の土地利用/DEM/LST/全道路線価の移植は未完了。**
