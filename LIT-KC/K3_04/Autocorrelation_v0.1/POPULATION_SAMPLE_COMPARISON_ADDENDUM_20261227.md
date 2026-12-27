# K3-04 母集団15区分と限定標本1,440セルの比較追補
2026-12-27 | user GEE population aggregate CSV readback

## 現物照合
GEE集計CSV 15行×12列（データ列11＋.geo）を読取。母集団valid_cells合計=167245、全15区分。原CSV SHA256 `7862e8b50d3dde45eee569114e4849ad10b2d9cd37e8f9c1e4081442680c0dfa` / 3416 bytes。既存Private重複除外標本CSV1440行と直接比較。標本と母集団の景観別比率・NDVI/PC2/PC5/PC10の平均、標準偏差を区分ごとに計算。

## 全域比較
| variable | population mean | sample mean | delta |
|---|---:|---:|---:|
|NDVI|0.2997718|0.2982293|-0.0015425|
|PC2|-0.0000508|-0.0009039|-0.0008531|
|PC5|0.0000340|0.0049685|+0.0049345|
|PC10|-0.0000005|-0.0028216|-0.0028211|

構成比の総変動距離 `0.0416244`（4.16 percentage points）。主な比率差：Fine15=30母集団7.19%/標本5.76%、50=12.79%/14.24%、80=14.39%/15.56%、91=5.51%/6.74%。各区分サンプル標本数46〜224（母集団5219〜24059）。NDVI/PC全域平均の一致は、地域別・空間的代表性やクラス条件付きの科学的有効性を証明しない。

## 保存（新規ファイル、元CSV不変）
- [GEE母集団原CSV](https://drive.google.com/file/d/1zNp2orNvvGNAddn9Neh035sdrEZSJnDR/view)、Drive metadata SHA256 `7862e8b50d3dde45eee569114e4849ad10b2d9cd37e8f9c1e4081442680c0dfa`。
- [15区分別比較CSV](https://drive.google.com/file/d/1C1MM8_KwURFwD6QsCmVZEAXMnNToZG5N/view)、9149 bytes SHA256 `1cd5ba9cf380d98b956399a20d768e6e7ffbf4d9f90322fa3ed66a1d5c313293`。

## 次ゲート
研究責任者の指摘：南部・中西部・中東部・北部は景観構造が異なり得る。**K3-04Bで事前に地形・景観に基づく地域区分境界を確定**し、地域別標本率とNDVI/PCA自己相関・方向別半分散を検証する。現時点では地域境界未確定、地域別母集団統計未取得、空間CV最適bufferとモデルfit・科学的採用はHOLD。正式KC/原単位DB/Viewer変更なし。