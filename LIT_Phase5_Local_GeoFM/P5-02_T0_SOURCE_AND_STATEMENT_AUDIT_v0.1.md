# Phase5 P5-01/P5-02 — statement時間断面とPhysical13 T0入力実体の差分検証 v0.1
Run ID: P5-01-RUN-20270101-STATEMENT-T0-01
Date: 2027-01-01
Status: TECHNICAL_SOURCE_CHECK_PASS / SCIENTIFIC_TRAIN_HOLD

## 継続と採用判断
LIT Master Catalog README・Management Policy、P5 Agent Runbook、Selection v0.2、初期 Source Registry、歴史的10件および2015年公式イベント12件のstatement台帳、研究責任者の採用・時間断面分離決定、前回BATCHINPUT01 Manifest、Issue #77を回読。既存資産の再計算・書換えは行わない。

## 29件のstatement時間分離
既存の初期7件、歴史的主張10件、2015年活動イベント12件を参照IDのみで横断再登録。歴史資料の個別観測日、原文書の日付、主張対象時点は異なる属性であり、2006年ファイルの日付を全調査地点の観測日としない。2008年の歴史・提案混在HC10はMIXED_HISTORY_PROPOSAL、2015イベントは日付を保持しつつ、公式Webページの後年更新を2015年当時の公開証拠とみなさない。12件のイベント記述は本来の観察報告であって分類教師・生物多様性の定量測定ではない。29件は以前の登録候補の参照であり、新規原典29件ではない。
最小参照表 P5-01_STATEMENT_EPOCH_REF_ONLY_v0.1.csv は先行の詳細CSV書込が接続の安全検査で遮断されたため作成し、個人・原文・座標を含まない。詳細CSVの保存はしていない。

## T0候補Physical13実体確認
DATASET_REGISTERの LIT-DATA-TER-001 からGoogle DriveのC11_Terrain_Physical13_Final10m.tif (ID 1SJJS7j7TQnNtAQZiPIW_ip8dY0T894J-)を選択取得。現物8,130,922 bytes、独立SHA256 5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812。Google Drive provider SHAと一致。Rasterio read-onlyでGeoTIFF EPSG:32654、幅431、高402、10m×10m、13バンド、NODATA=-9999を確認。
バンド順は Elevation, Slope, Eastness, Northness, TPI_50, TPI_150, TPI_500, ElevationSD_50, ElevationSD_150, ElevationSD_500, SlopeSD_50, SlopeSD_150, TR_150_500。全域173,262セル、全13バンド共通有効163,898セル=94.60%。バンド別の有効数は相違するため、共通マスクは必要。例：Elevation166728、Slope166361、SlopeSD_50 163898。グリッド範囲（上左）：X=354260,Y=3919300 (UTM54N)、寸法4310m×4020m。指標間に強い相関がある可能性は未検証であり、13次元が13個の独立した現象の測定を意味しない。
バンド数/空間支持/値域をP5-02_T0_PHYSICAL13_BAND_AUDIT_v0.1.csvに記録した。元DEM5Aの観測年、TPIやSDの計算仕様、C11変換来歴・利用許可・元データと活動コアの完全重合は未検証。**独立モデルのT0直接入力採用や64D/128D学習は未承認・未実行。**

## C1–C7
C1=U DEMの原観測年未特定、C2=B ソースは地形派生でありAE/GlobalGeoFM教師に由来する証拠はないが計算系譜の追加監査が必要、C3=A 10m UTM格子・13バンドの空間支持確認（谷戸コアとの結合はHOLD）、C4=A 地形の地域知識として適切な候補、C5=A 現物GeoTIFFのバイトSHAと構造読取PASS、C6=U 元DEM/派生ファイル学習・再配布権利未確認、C7=B 5.40%弱の共通欠測と各バンド欠測パターン差。
2015 H27土地利用の分類ラベル、2017 AE/Global GeoFM、2020人口、2026以降Knowledge CoreはT0-T2の教師・重み・入力にしない。2006歴史資料と2015基準を混合しない。

## 技術検収と次工程
入力候補の実体を検証してもモデル学習資格は承認されたことにならない。次回は同じPhysical13に対して13帯域の相関/重複とNODATA空間偏り、原DEMへの計算系譜、活動コア上の有効支持の検討を非破壊に進める。歴史的個票の日時不明・権利不明は記録して別の可能な工程へ進む。GitHub成果の再取得・Master Catalog／Issue #77登録を区別する。Mac実画面・Drive新規正式保存は未実施。Phase3/4資産不変。
