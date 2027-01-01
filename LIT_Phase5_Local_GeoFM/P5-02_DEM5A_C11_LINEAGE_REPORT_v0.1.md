# P5-01 / P5-02 DEM5A出典・変換履歴の差分監査 v0.1

Run: P5-01-RUN-20270101-DEMLINEAGE01
Date: 2027-01-01
Status: SOURCE_PROVIDER_AND_PROCESSING_LINEAGE_VERIFIED / OBSERVATION_EPOCH_HOLD / TRAIN_HOLD

## 差分・参照
Master Catalog README/Policy、P5 Agent Runbook/Selection v0.2、素材索引、研究責任者の採用・時間分離・DEM出典確認、前回T0CORR02 run、およびIssue #77を再読。wyan60/noteのC11_C12_shared_data/terrain/C11_DEM_build.py（Git blob 14c3f83d89db540500737ec62edd09cfb40820c9）とC11_DEM5A_Buffer1000m_audit.json（blob c8645792449c9cf70826dae05b3776abb9ef7b83）を選択的に直接取得した。
国土地理院公式FAQ（https://www.gsi.go.jp/kiban/faq）でDEM5Aが航空レーザ測量由来の5mメッシュであることを照合。

## 新しく確認した来歴
- C11コードは `FG-GML-*-DEM5A-20250620*.zip` を選択し、内容SHAで重複ZIPを排除、XMLを読み込む。先行実行レポートはユニークZIP 2件、メッシュ200件を記録。
- GML内mesh、lowerCorner、upperCorner、high=[224,149]、startPoint、tupleListの標高値・データなし区分を読み、地理格子を結合したうえでEPSG:6668からUTM 54N EPSG:32654へ再投影し、bilinear補間、5m格子、ROI周囲1,000m buffer、nodata -9999で単バンド標高ラスタを生成。
- 生成物は `C11_Fujisawa_DEM5A_Buffer1000m.tif`。コードのタグ source='GSI DEM5A 2025-06-20' と監査JSONの `source_date='2025-06-20'` は**選択した元ファイル名の作成年月日としての来歴**。対象地点の航空レーザ観測日を示すとは限らない。
- 監査JSONのバッファ0mは有効667,933/669,023セル（99.837%）、1,000mは有効1,446,568/1,449,270セル（99.814%）。これは当時の派生監査値を再読した結果であり、今回の元DEMやその二ZIPのバイト再検証ではない。
- 座標系EPSG:6668は現行EPSGの名称がJGD2024であり、2025年の名称改定以前の資料ではJGD2011の表記が残る。名前の違いだけを座標値変化の証拠にしない（https://epsg.io/6668）。

## 2015年基準への影響
国土地理院公式の製品作成年・配布時点、C11入力名20250620、実際の標高取得年月（UNKNOWN）、2006年頃の歴史記録、2015年の研究基準年、2027年の再監査を別フィールドで扱う。2025というファイル年から2015年の地形が完全不変だったとは証明されない。逆に地形であることのみを理由に採用除外もしない。土地造成等の時間変化が科学的用途へどう影響するかは後工程。
Physical13現物の13バンドと10m・EPSG:32654・SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812` は前工程の検収記録を再利用し、本工程で再取得/再計算していない。C11標高バッファ5mからPhysical13 10mへの**全中間演算のコード・版・原図対応は未完了**、一連の系譜の一部分のみ照合した。

## 追加で実施した原典所在調査
Google Driveで `FG-GML-5339-00-DEM5A` と `FG-GML-5339-01-DEM5A` のフォルダを発見したが、各フォルダの直接フェッチは `files:[]`。これは「直接取得可能な子が返らなかった」ことであり、ZIP原本の不存在、同年版の存在、同一バイトを証明しない。Driveの2024年 `kiban_20240508.log` は5339-03/20231113、2020年 `kiban_20200426.log` は5339-24/20161001に関する記録であり、C11対象の00/01へ混同しない。

## C1–C7
C1 B/HOLD: 2025ファイル日付は判明、標高取得年月はUNKNOWN、2015適用条件は要審査。
C2 B: C11 DEM_build.pyは物理的な標高ラスタ生成、AE/Global GeoFM教師入力ではないが下流Physical13の全コード経路は未検証。
C3 A: 出力CRS、5m格子、1km buffer、nodata、対象ROIを実コードで確認。谷戸01–08活動コアへの正確な被覆率は別件。
C4 A: 地形物理変数として地域研究素材群に採用済み。
C5 B: 変換コードと監査JSONをGitHubから取得しGit blob確認。C11元ZIPと出力DEMの全バイトSHAは今回未検証。
C6 U: 国土地理院と研究派生の学習用途・再配布の許諾条件は未審査。
C7 B: nodataと局所的な標高改変/地域別支持の偏りは未測定。

## 継続工程
1. C11 downstream Physical13 13バンドの生成コードの所在を選択検索し、各数式/近傍スケール/内外境界の入力由来を独立監査。
2. FG-GML-5339-00/01元ZIPの実体と同一性を登録所在から確認し、個別XMLのメタデータ・取得年月を抽出（原資料がアクセス不能ならHOLD）。
3. 8谷戸活動コアの原ポリゴンの権限・CRS・位置精度を検証し、Physical13共通有効支持を本物のコア範囲上で数える。
4. 64D/128D学習は科学的入力採否・権限を越えない。
Phase3/4凍結資産未変更。新規成果は非破壊的別版。
