# ES-M02-A01 路線価統合：第1回実行報告 v0.1.1

2026-12-22 | 診断実行済／正式採用保留

## 1. 要旨と診断範囲
10m実格子167,245セルについて最近傍道路の診断計算を実行した。旧藤沢行政界内115,833セルに原属性を対応させ、界外51,412セルは原属性欠測。正式価格割当は0。価格単位・利用条件・距離上限・位置精度未承認。EC-01と既存DBへの反映なし。

![図1 10m診断範囲](figures/01_grid_diagnostic.svg)

## 2. 既存資産・Viewer送出座標
Master README・管理規程を起動時に回読。ES-M02設計、藤沢出典台帳、関連演算台帳を取得。Mac実機は接続されていない。Drive「ES-M02」検索結果なし（不存在の証明ではない）。Library既存原本・中間成果・10m入力を取得。v0.1は表示中心、v0.2は元600×320m格子矩形中心を送出。実コードの86格子クリック試験、2表示中心試験、1保存中心試験PASS。Macに実配置されている版・撮影実中心は未確認。

## 3. 画像収集・位置合わせ
41画像の過去manifest 2種のハッシュ多重集合一致、40種・完全重複1組。画像バイトは海老名5枚のみ再検証（5/5 SHA・寸法一致）。海老名5枚は非海老名資料の先頭5枚とstemが一致し、過去contact sheetとのNCCでも5/5が最高対応（0.756–0.812、次点0.091–0.124）。独立追加地点として加算しない。43格子の既存coverageはcovered 28 / partial 13 / uncovered 2、今回地理的再計算ではない。全41格子ID未確定、海老名5枚も未割当。既存モザイクGeoTIFF 5791×6444画素、EPSG:32654、約0.661m/pixel、9対点内部RMSE 0.204m。独立位置精度ではない。モザイク再構築は非海老名原画像不足のため保留。

![図2 検証件数（異なる分母）](figures/04_evidence.svg)

## 4. 色抽出・ベクトル・OCR
既存青赤マスク・骨格・GeoTIFFの格子一致を再検証。青5,498本、赤507本、計6,005本の候補。全候補価格なし。候補線は文字・符号を含む可能性。海老名5画像で3条件（通常、数字限定、探索的色優勢）OCR実行、各候補3、5、0件。価格・道路対応は未検証で不採用。色抽出・骨格化の既存成果を確認したが原モザイクから全面再実行していない。

## 5. 藤沢R8原本・単位とCRS
台帳の原本SHA-256と実バイト一致。別名3コピーも同一SHA。ROSN_LIN 13,882件、ROSEN_K全数値・正、.prjなし。公式ページはTKY平面直角IXと2026-01-01を明記。EPSG:30169を指定しUTM54Nへ変換した。利用可能なPROJ変換の公称精度9m。TKY2JGD高精度補正は未実施。公式用語定義は標準土地1㎡単価だがDBFスケール定義なし。2パイロットの目読値→ROSN_ANN→同ROSEN_NのROSN_LIN照合10/10一致、円/㎡を強く支持。非無作為・重複範囲・sidecar年度の限界あり。公式DBF説明・利用許諾保留、rawのまま。

## 6. 最近傍距離・欠測・道路比較
共通格子431×402、EPSG:32654、10m。Fine15のNoData 6,017セル除外。線を最大20mの計算用部分線に分割しKDTree探索、真の線分距離を計算。20mは検索効率化条件で距離採否閾値ではない。40点全線分総当たり比較で誤差0m（画像候補も40点で0）。等距離公式220セルは決定的FID最小で診断のみ。距離上限なしで計算、原属性は2015年藤沢行政界内だけ保留保存。旧界外は欠測、最新界と照合未実施。旧藤沢内中央値17.222m、P95 68.931m、最大212.143m。候補線まで全ROI距離中央値84.106m、公式線は全ROI中央値28.752m。ただし未収集地・誤抽出を含み精度比較ではない。旧藤沢内画像候補頂点16,684件→公式線距離中央値16.4m、P95 60.379m。道路同定・価格付与は不成立。正式距離閾値・境界・分布検証保留。

![図3 旧藤沢界内距離分布](figures/02_distance_quantiles.svg)

## 7. 二系列並列集計
C11 Fine15原格子とPhase1 Z03格子のshape・地理変換・CRS一致。Z03は全矩形32 IDだが有効セル内は31 ID。Z03別診断集計、Fine15の連結ポリゴン化と属性集計を同じ格子から直接実行。4近傍6,971個、8近傍5,666個。セル数・原属性診断セル数は双方167,245 / 115,833で一致。最終16区分ルールおよび4/8近傍採択は未承認。既存Phase2正式Z03との版一致未確認。二系列を加算しない。

![図4 Fine15連結規則感度](figures/03_connectivity.svg)

## 8. Viewer・成果保存
未承認raw・距離・FID・欠測状態を非公開5バンドGeoTIFFに出力。Z03 CSV、Fine15 4/8近傍GPKGとCSV、非公開4レイヤー独立Viewer試作を生成。クリック属性検査はNode DOMスタブでPASS。MacのLIT本体・実ブラウザ統合は未実施。外部公開せずPrivate Libraryに保全。公開成果はコード・設定・ハッシュ・統計・集計図のみ。

## 9. 実行判断・残課題
v0.1は計算後にNumPy int64 JSON直列化でexit 1。部分結果を保持し、修正版v0.1.1を別ディレクトリに保存・再実行してexit 0。Viewer試作v0.1.1はJS改行リテラル問題でv0.1.2へ修正、Node試験PASS。Chromiumバイナリ欠落でフルブラウザ試験不能。次回は撮影中心・41原画像の所在確認と格子対応、TKY2JGD高精度変換・独立チェック、利用条件と単位の承認、OCR改善と目視道路対応、距離上限・最新行政界・16区分確定、その後本体統合・受入。今回の診断ワークフローは実行確認済みだが正式生産処理未採用。

## 実行証跡
- [v0.1.1実行結果](retry_v011/nearest_summary.json)
- [入力ハッシュ](retry_v011/input_manifest.json)
- [実行ログ](retry_v011/nearest_run.log)
- [初回失敗ログ](nearest_run.log)
- [Viewer監査](viewer/VIEWER_AUDIT_NOTE.md)
- [画像候補監査](raster/audit_result.json)
- [OCR実験v0.2](raster/ocr_experiment_v02.json)
- [単位照合](source/price_unit_evidence_aggregate.json)
- [再利用演算・実行説明](WORKFLOW.md)

## 公式参照
- [藤沢市路線価データ公開](https://www.city.fujisawa.kanagawa.jp/sisanzei/kurashi/zekin/koteshisan/rosenka.html)
- [藤沢市 固定資産税用語](https://www.city.fujisawa.kanagawa.jp/sisanzei/kurashi/zekin/koteshisan/tochi_word_mean.html)
- [国土地理院 TKY2JGD](https://www.gsi.go.jp/sokuchikijun/tky2jgd.html)
- [藤沢市著作権](https://www.city.fujisawa.kanagawa.jp/kouhou/shise/koho/hp/chosakuken.html)
- [全国地価マップ利用留意事項（検索確認、再open失敗）](https://www.chikamap.jp/chikamap/chikamap/Content/pages/notice.html)
- [ZENRIN固定資産税路線価凡例](https://developers.zmaps-api.com/v20/reference/appendix/21_property_tax.html)
