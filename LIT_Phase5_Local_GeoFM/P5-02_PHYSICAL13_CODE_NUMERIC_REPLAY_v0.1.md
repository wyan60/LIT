# P5-02 Physical13 最終生成コードと数値再現監査 v0.1
Run: P5-01-RUN-20270101-PHYS13CODE01
Date: 2027-01-01
Status: SOURCE_TEXT_READ + TIFF_13TH_BAND_NUMERIC_IDENTITY_PASS / SCIENCE_TRAIN_HOLD

## 実際の新規作業
LIT Master Catalog README/Policy、P5 Agent runbook、Selection v0.2、最新COREMASK01 manifest、Issue #77から再開。Google DriveのC11_T4_build.py名称検索では技術報告のみヒットしたため、登録済みChatGPT Libraryを検索してC11_T4_build.pyとC11_Terrain_T1b.pyの原ソーステキストを直接読んだ。個人情報や私的形状は公開していない。

## 原コードの処理内容
- C11_DEM_build.py：GSI DEM5A ZIPから5m UTM54N/1km bufferの標高ラスタへ変換（前工程で確認）。
- C11_Terrain_T1b.py：5m DEMを用い標高、中央差分からの傾斜・東西/南北成分、25/50/100/150/200/300/500m近傍に基づくTPI、標高SD、傾斜SD、起伏などを計算し、T1bの32バンド・90%/95%支持条件版を生成するコードを確認した。T1b自体は既存AE/Global GeoFMの重み・埋め込みを参照しない。
- C11_T4_build.py：T1b90%の32地形バンドから12変数（Elevation, Slope, Eastness, Northness, TPI_50/150/500, ElevationSD_50/150/500, SlopeSD_50/150）を選び、13番目のTR_150_500をElevationSD_150 / ElevationSD_500（分母>=0.1）で計算する。自然・人工地形カテゴリは**別の後続T4合成処理**に渡る。
- ただし、このT4_build.pyは63バンドのT4 TIFFを保存し、独立13バンドのPhysical13 TIFFの書き出しを明示するものではない。元の13バンド出力の完全リビルドPASSとはしない。

## 現物TIFFへの数値照合
Physical13原本を再度read-only開封し、ファイルSHA256 5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812を既登録値と一致確認。13バンドのうち第9がElevationSD_150、第10がElevationSD_500、第13がTR_150_500。分母>=0.1かつ双方有効な**166,728セル**すべてで第9/第10が第13に厳密一致（最大絶対誤差0、相違0）。対象外セルにTR有効値が入る例も0。
実数値が生成式に一致することを証明するが、残り12 bandの全中間演算を原DEMから再実行したものではない。

## 検証範囲・独立性
C11_T4_build.pyの元コードSHAは既存SHA256SUMS.txtに c08398bb2ea40e1db3f8857a89c39f1e92290c1988b6d03c59b451a01da8ab00 と登録、C11_Terrain_T1b.pyは 5a16943ba07ee679b40610d6229d771135713606d34b3e6b103513e460b748f4。ただしLibraryにあるソースは本文閲覧のみでrawバイトの取得が制限されたため、これらのSHAを**本実行で独立再計算していない**。

C1=U（DEM実測時点）、C2=B（物理バンド生成経路を閲覧・非AE/非Global構造は確認）、C3=A（原TIFF CRS/10mは前run実測）、C4=A（地形基礎素材）、C5=A（現物TIFF SHA・第13bandを実数照合）、C6=U（権利）、C7=B（共通欠測/地理支持は前run登録）。
研究素材として承認済みだが、T0モデルへの特定直接入力科学採否・64D/128D学習は未承認/未実行。

## 次工程
元GSI 2025-06-20 ZIP/XMLのsurvey metadata・取得時点は、Driveのフォルダ名のみ見つかったが実ZIPへのアクセスがまだ確立していない。SOURCE_BYTES_UNAVAILABLEを不存在と混同せず、適切な元原本が見つかるまで別課題に進む。最終Physical13単独出力コードの検索、複数モダリティの年代・権利・欠測と公平性の検証を続行する。
既存Phase3/4は無変更。GitHubにCSV、図版入り自己完結HTML、原SVG、MD、Manifestと台帳記録を保存し回読する。Google Drive新規正式保存とMacブラウザ実機検収は別ゲート。