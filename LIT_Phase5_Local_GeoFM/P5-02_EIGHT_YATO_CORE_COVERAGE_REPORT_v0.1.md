# P5-02 8谷戸活動コア × Physical13 13バンド実体重合監査 v0.1

Run: P5-01-RUN-20270101-COREMASK01
Date: 2027-01-01
Status: NONDESTRUCTIVE_EIGHT_POLYGON_MASK_PASS / SCIENCE_TRAIN_HOLD

## 着手条件・前回との差分
LIT_Master_Catalog README / MANAGEMENT_POLICY、P5 runbook / selection v0.2、原典索引、最新 DEMLINEAGE02 manifest、Issue #77を参照。研究責任者承認の2006頃/2015時間断面分離、素材一括採用を維持。前工程はDEM生成コードとPhysical13の13物理変数の性質まで検証した。本工程は従前未実行の原谷戸8ポリゴンと原Physical13ラスタの**実際の重合**を実施した。

## 使用した原本と検証
1. Private Library登録済み `LIT-KC-RO-001-E01_E03_REFINEMENT_v0.1_20261230.zip` から、既存RO-E01で原GISから変換・検証した `geometry/yatos_source_utm54_PRIVATE.geojson` の8有効Polygonを読み出した。原GISのNative CRSはEPSG:30169、当該GeoJSONはEPSG:32654。元原形状の所有権・座標情報を公開しない。ZIP実体SHA256 `cfc43f65dde70fb8e3f20c1200e82f312ac52f09db83b259ea637c7bcea41c1a` が既登録値と一致。原shapeの個別バイトは本工程で再ハッシュしていない。
2. 原GeoTIFF `C11_Terrain_Physical13_Final10m.tif` をDrive取得原本からread-only再使用。実体SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`、EPSG:32654、10m、431×402、13 band、nodata=-9999。
3. Rasterioの `rasterize(...,all_touched=False)` は各10m格子**中心包含**で活動コアをラスター化する。元8コアのセル重複最大1（重複セル0）。全13バンドのfiniteかつ非nodataセルを同一条件で計数。
4. 8コアのラスタ対象中心セルの合計32,583、共通有効31,814。従前RO-E01の谷戸01–08合計34,590中心セルとはY08のラスタカバレッジ境界差が大きい。各谷戸セル数はCSVと図に保存。

## 重要な分母の区別
- **ラスタ内条件付き有効率** = 有効13バンドセル / 「Physical13ラスタ範囲内に存在する」谷戸コア中心セル。Y08 1,930/2,419 = **79.79%**。
- **元活動コアに対する有効面積相当率（近似）** = 有効セル × 100m² / 元GISコアpolygon面積。Y08原コア44.243ha、ラスタ内中心セル24.19ha、有効セル19.30ha、ゆえに全コアへの有効面積相当は**約43.62%**。これは面積をセル中心法で近似したものであり厳密な幾何学的交差面積ではない。
- Y01/Y03/Y05など元コア比が100%を僅かに超えるのはセル中心法の離散化誤差。真の面積支持を100%超と扱わない。
- Y08の過去の「2015土地利用＋2017AEなど共通有効率40.94%」とは異なる指標・分母であり、直接の精度改善や悪化とは比較できない。

## 学術解釈
この実体重合はデータの**空間的観測可能性**の検証であり、Local GeoFM自動分類の精度や学習可否を測定したものではない。Y08は原谷戸の約45%がこのPhysical13ラスタの中心セル支持域外にある。Y06とY07ではバンド間の共通欠測が確認される。谷戸6=柳谷の地域同一性は研究責任者承認済み、8ポリゴンは自然流域ではなく活動コア。個別活動位置とコアpolygonの正確な点包含は別問題。

## C1–C7
C1=B：2025-06-20というDEM5A元ファイル名の日付から2015地形を確証しない。2006頃旧原GISポリゴンを2015当時の地表状態とは読み替えない。
C2=B：Physical13はC11の物理地形13バンドで、2017AE/Global GeoFM重み・教師ラベルを直接使わないが、全生成コード/原DEM観測年は未検証。
C3=A：原コアPolygon（既存私的検証済み）と現物13-band GeoTIFFをEPSG:32654・10m中心法で重合、原形状の同一性/H12内外支持は別留保。
C4=A：谷戸ごとの学習候補の共通空間支持を確認。
C5=A：既存私的ZIPと現物GeoTIFF SHA、各コアの実Rasterio算出値および検証スクリプト保存。
C6=U：元DEMと旧谷戸形状の学習許諾/再配布権は別ゲート。
C7=B：Y08のROI外欠測が顕著、空間欠測の偏り管理が必須。
素材一括研究採用は維持、学習へ直接投入する科学的採否はHOLD。学習実行なし。Phase3/4凍結資産・元GIS・DEMには書込みなし。

## 証拠・保全
- 公開可能な集計CSV `P5-02_EIGHT_YATO_PHYSICAL13_CORE_COVERAGE_v0.1.csv`
- 本MD、SVG埋め込み自己完結HTML、編集可能原図SVG
- 読取専用再現スクリプト `agent/p5_t0_core_coverage_check_v0.1.py`（非公開GeoJSONは引数として要求し公開しない）
- GitHub保存後再取得とblob SHA、run Manifest、Master Catalog / Issue #77差分登録。
新規のDrive正式複製、Mac実機GUI検収は未実施。

## 次の工程
原FG-GML-5339-00/01の個別元ZIP/XMLが取得可能ならsourceDate/測量日を選別監査。取得不能の場合はSOURCE_BYTES_UNAVAILABLEとする。Physical13の欠測集中箇所を活動コア・観測期間・ソース版と結びつけて確認する。Y08は全域での独立学習比較へ無条件に入れず、有効支持条件と欠測の選択問題を管理する。直接T0学習、embedding生成は研究責任者科学ゲート。
