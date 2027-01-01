# P5-03 G2 科学的採用判断資料 — 2027-01-01
**Run** P5-03-RUN-20270101-G2SCIENCE01 | **状態** NONLEARNING_REAL_SOURCE_OBJECTIVE_QA_PASS / ACTUAL_TRAINING_NOT_STARTED / RESEARCH_DIRECTOR_GATE_HOLD

実Physical13 TIFF 8,130,922 bytes、SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`再測定一致。EPSG32654/10m/431×402×13、全13-band有効163898セル。

4象限Holdout Fold0+32セル除外：train 109911/test 39884/purged 14103。Train-only deterministic mask 2048セルを学習側入力から除外し、13バンドで**学習しない**定数train-meanと3×3利用可能train-only neighbor平均を比較。標準化masked MSEの13-band中央値 mean baseline **1.069693**, neighbor **0.005527**。13/13バンドで近隣ベースライン優位、これは局所平滑化だけでもMasked-MSEが減ることを示す。**GeoFMの性能や景観意味学習を確認したものではない。**

出典・時点・方法論の科学判断：
1. DEM5A 2025-06-20は元ファイル日付、地表実測日は不明。研究基準2015に対して安定地形を暫定的に利用することと、同時点観測として採用することは別。
2. T0-only 64D Transformer masked physical + relative context を初回実地域の候補（128D感度）。固定ラベル教師を使わず、masked-only/no-contextとの比較と独立空間holdoutが必要。Masked MSEだけで同質景観を科学承認しない。
3. T1 2006年代表日・T2 2015活動報告は学習入力として時点/場所/権利別ゲートHOLD。H27 LU・既存AE/Global GeoFM・2020人口・後年KCは事後評価専用。
4. 以前のフルfold入力遮断・PyTorch masked attention局所テストは技術PASS。ただし全163898-token attention / 実学習時の全漏洩排除を実証したわけではない。

**新規QA: 8/8 PASS**、Transformer重み更新・勾配学習・64D/128D埋め込み・景観分類はNOT_RUN。科学的入力採用、損失関数、一般化指標、正式学習開始は研究責任者の判断ゲートに停止。

[図版入りPDF](https://drive.google.com/file/d/1ai48jjFPqJLXwdCXbfvuWAWiAhYeaBNx/view) · [自己完結HTML](https://drive.google.com/file/d/1CafAcslgELc0MkELnRXCdwZRFAX-N7Zb/view) · [再現コード/13バンド比較CSV/SVG/PNG/Run/QA/SHA ZIP](https://drive.google.com/file/d/131_G8-F8Csz52gAgWOTTsDpLr0mp5Eop/view)

Local ZIP SHA256 `fe4f03f4c1d665b1249c9a07dc64d797be442a896bfe92b755354650b4042363`, CRC PASS, PDF 2頁レンダリング確認。Google Drive保存成功、remote full-byte SHA回読はPENDING。原始GeoTIFFと私的歴史調査は公開パッケージに不含。
