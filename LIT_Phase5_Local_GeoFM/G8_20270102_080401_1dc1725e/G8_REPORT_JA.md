# LIT Phase5 G8 実行報告

`G8_20270102_080401_1dc1725e`

2027-01-02 JST / 技術診断・契約試験 PASS / MPS復旧と実データ学習 HOLD

診断 08:05:52–08:06:05 / 契約・smoke 2.182 秒（JST）

## G8-A 実行環境診断

診断 PASS、MPS 復旧 HOLD。Apple M5、arm64、macOS 26.6.2。lit_p5_mps の Python 3.11.11／Torch 2.16.0 は通常・クリーン両子プロセスで SIGABRT（終了コード -6）。MPS可否判定まで到達しなかった。

G7の .ips 3件を現行 libtorch_cpu の UUID と照合。Xbyak の CpuInfoMac::setHwCap、oneDNN のキャッシュ参照、ロード時初期化の順で確認した。クラッシュ位置の分岐と命令参照先を照合し、hw.optional.floatingpoint の照会失敗で Error(11) に到達することを特定した。

同じ実行制約下で当該キーを直接照会すると EPERM。別の実行コンテキストでの再現性は未確認。lit はTorch未導入。既設Anacondaは x86_64／Torch 2.2.2 で CPU の順逆伝播に成功し、MPS available は false。

OS統合ログはサンドボックスで取得不可。キャッシュ内のネイティブwheelは同じ2.16.0のみだった。別環境の新設と既設環境の更新は行っていない。

![G8_RUNTIME_FIGURE](G8_RUNTIME_FIGURE.png)

## G8-B 来歴・権利と採用

9ソース群の来歴、学習利用権、科学的採用を個別記録した。今回の目的に対して明示的に承認されたソースは0。上流利用条件を確認した項目も、保存済み派生物と承認文書の対応が未確認。

Physical13はP5-02の原TIFFで第13バンドの比率式を確認済み。現行DEM5Aの継続判断を継承する。G7のENV版全バンド対応と元DEMの観測日は未確定。S2は元10 mが4、元20 mが6。LSTは2016–17の相対2変数、100 m。

H27とPLATEAUは共通調査系譜の1建物群。13,313組は暫定重複。高さ17,007、階数12,472、用途17,142はG7の確認件数。2025年は製品年。農地筆は形状6,138件、2021公表／2020調製。

TXT 1,748とXLS 1,661は原記録どおり区別。2006-06-30は付与日。Y06の文章は経路・地域支持を維持し、10 mセル教師にしない。原資料・座標・語彙元データは開いていない。

![G8_ADMISSION_FIGURE](G8_ADMISSION_FIGURE.png)

## G8-C 技術試験と G8-D 保存

G7の契約・コード等11点を固定Git blobと照合。G7の4空間fold、32セルpurge、入力マスク指紋を参照した。G4/G5/G7のラスタ・地物検証は再実行していない。

合成契約55件がPASS。予期した拒否46件は、地域を跨ぐ支持、欠損マスク、未承認の教師・評価入力、建物の重複、文章のセル固定など。訓練統計は保留値や欠損値の摂動で変わらないことを確認した。

両方式で初期重みを照合しCPUで順逆伝播を各1回。段階・同時とも最適化更新0回。G7の両手法が無学習基準に負けた結果を継承し、性能比較の再実験は実施していない。

再開判断は、想定するMac実行コンテキストでの最小smoke、用途別の原資料利用権・科学採否、文章エンコーダと支持境界、公開範囲。学習開始と研究公開はHOLD。保存・回読の結果は保存レシートに記録する。

![G8_QA_FIGURE](G8_QA_FIGURE.png)

## 参照資料

- [G8正式指示書](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G8_AGENT_RUNTIME_RECOVERY_AND_ADMISSION_RUNBOOK_20270102.md)
- [G7固定版](https://github.com/wyan60/LIT/tree/fe5d71afab4407130d822cc3dc0fab3fb1d49f55/LIT_Phase5_Local_GeoFM/G7_20270101_233230_51608616)
- [P5-02 Physical13 原TIFF第13バンド照合](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-02_PHYSICAL13_CODE_NUMERIC_REPLAY_v0.1.html)
- [P5-02 現行DEM5A継続判断](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-02_DIRECTOR_DEM5A_DEM5B_TEMPORAL_DECISION_v0.1.md)
- [Physical13 国土地理院 利用規約](https://service.gsi.go.jp/kiban/app/help/)
- [Copernicus Sentinel 利用条件](https://cds.climate.copernicus.eu/licences/ec-sentinel)
- [Cloud Score+ データカタログ](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_CLOUD_SCORE_PLUS_V1_S2_HARMONIZED)
- [USGS Landsat 利用条件](https://www.usgs.gov/faqs/are-there-any-restrictions-use-or-redistribution-landsat-data)
- [藤沢市 3D都市モデル](https://www.city.fujisawa.kanagawa.jp/tosikei/machizukuri/toshi/3dtosimodel.html)
- [国土交通省 PLATEAU FAQ](https://www.mlit.go.jp/plateau/faq/)
- [農林水産省 筆ポリゴン利用規約](https://www.maff.go.jp/j/tokei/porigon/attach/pdf/hudeporidl-1.pdf)
