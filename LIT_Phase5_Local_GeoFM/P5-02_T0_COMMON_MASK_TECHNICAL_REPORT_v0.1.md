# P5-02 T0 Physical13 共通マスクのバンド別現物再検証 v0.1

Run: P5-01-RUN-20270101-T0MASK02
Date: 2027-01-01
Status: ORIGINAL_PIXEL_MASK_IDENTITY_PASS / SCIENTIFIC_TRAIN_HOLD

## 前回からの差分
P5-01-RUN-20270101-PHYS13CODE01のT1b/T4コード来歴と第13バンドの実数再計算に続き、13バンドそれぞれの有効マスクを、原本GeoTIFF上で直接評価した。個票・私的原ポリゴンの座標は出力しない。
入力：C11_Terrain_Physical13_Final10m.tif、実体SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`、13バンド/431×402/EPSG:32654/10m/NoData -9999。

## 計算
実際の13バンド値に対して finiteかつ非NODATAを計算、全13バンドのANDと第11バンド `SlopeSD_50` の有効マスクを各ピクセル単位で照合。
結果、**ラスタ全173,262セルについて両マスクが完全一致（相違0セル）**。前回確認した8谷戸の原活動コアラスター中心セル32,583においても相違0。全ラスタ共通有効は163,898、8コア内は31,814。コア内の対象セルに対して全13無効は769。
13変数ごとの8コア内有効数はElevation32,059、Slope/ Eastness/Northness32,031、TPI_50/ ElevationSD_50=31,961、TPI_150/500・ElevationSD_150/500・TR_150_500=32,059、SlopeSD_50=31,814、SlopeSD_150=32,031。

## 意味と限界
この生成物については、共通マスク計算を第11バンド（SlopeSD_50）で代表できることを実数で示した。一方、これは当該原本の**データ内容の事実**であり、異なる版や時期のPhysical13にも成立するという仕様保証ではない。学習入力の科学的採否、DEM観測年月、利用権限、欠測が無作為かどうかは別問題。
本検証は元の2006頃／2015年の時間断面を変えない。土地利用クラス・AE/Global GeoFM教師、T4合成カテゴリを入力しない。T0ニューラル学習・埋め込み生成は実施しない。Phase3/4凍結資産は無変更。

## 出力
13行のBandwise CSV、図版入り自己完結HTML、原SVG、本MD、Run Manifest、GitHub回読とIssue #77・Master Catalog差分記録。原GISを公開しない。
次：元GSI二ZIPのXML測量時点情報と正式配布版、独立13バンドTIFFの最終exportに関する原スクリプトの所在を継続探索。ただしアクセス不能の調査を繰り返さず、学習入力のMissingness/Scope policy定式化へ差分再開。
