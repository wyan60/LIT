# P5-03 G2 実Transformer Tensor遮断検査 2027-01-01
Run ID: **P5-03-RUN-20270101-G2TENSOR01**
Status: **REAL_T0_TENSOR_ISOLATION_QA_PASS / REAL_MODEL_TRAINING_NOT_STARTED / SCIENTIFIC_INPUT_APPROVAL_HOLD**

## 実行
Physical13 実GeoTIFF 8,130,922 bytes, SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812` (今回再実測一致); 431×402×13, 10m, EPSG:32654, common-valid 163898.
実際の全バンド有効16×16セルの実ピクセル256件を取り出し、左128セルのみで13チャネル正規化。右128セルを+4～+9正規化単位摂動。
PyTorch 2層MultiheadAttention、4 heads、64D/128D、乱数種11/23/37、Local 4×4 / Shifted Window / Dense / Dense+global-mean context、それぞれ遮断あり・なしの48 Forward比較。**実Forwardで遮断あり全24比較は学習側出力差0**。遮断なし最大差: local 0 (aligned window陰性対照), shifted 1.217743, dense 4.642187, dense+shared 5.465818。入力勾配6条件、遮断ありの評価側入力勾配0。
初回実装は評価側Queryで全Key遮断が原因のNaNを発生。学習側からの評価側到達を許さず、評価側Queryに自己参照を許すmask仕様で修正。欠陥・原因・修正を技術報告へ残す。**14/14 QA PASS**。
これは局所パッチの実Tensor情報遮断であり、正式4-fold CV・multi-scale/coarse context・データローダ・T1/T2文字情報・学習時の全リークが排除された証明ではない。
モデル重み更新/Optimizer/実地域64D/128D embedding・景観分類は未実施。公開成果に実ピクセル値・私的座標・原資料を含めない。

## 成果
- [実行図版3点入りPDF (4ページ)](https://drive.google.com/file/d/1lGPKDr_etIHxcY6-IkGea3-CHRJPIfha/view)
- [図版Base64内蔵HTML](https://drive.google.com/file/d/1JWh-cNDkPKzi0Y1dFFxDitowx6ZEM7Cz/view)
- [48 Forward + 6 autograd CSV・再現Python・PNG・SHA・Run manifest ZIP](https://drive.google.com/file/d/15PvkCjLFayB-703NE6QovGHVUiip7GpH/view)

Local ZIP SHA256 `cdfee522a111e9e0909f6889fe101a11bcfabd865b0766810583d3eea54c8697`. ZIP CRC / member SHA PASS, PDF rendered/checked, Drive upload accepted; remote Drive byte-level readback HOLD.
