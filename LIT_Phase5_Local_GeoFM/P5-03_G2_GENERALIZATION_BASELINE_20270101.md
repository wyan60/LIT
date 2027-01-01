# P5-03 G2｜ランダム復元と連続地域一般化の非学習ベースライン比較
Run ID **P5-03-RUN-20270101-G2GENBASE01** / 2027-01-01

## 実行結果（実Physical13原本）
8,130,922 bytes、SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`をこの実行で再照合。EPSG:32654 / 10m / 431×402×13バンド、共通有効163,898セル。

4象限の連続地域Holdout、32セルChebyshev除外帯、学習側の統計だけで13バンド標準化。各foldの学習側ランダム2,048欠損の最近傍（欠損セルは予測源から除外）と、評価側連続地域全体の最近傍、train-only定数平均を比較した。13×4=52条件。**本検査ではモデル学習を実施しない。**

| 対象 | 標準化MSE中央値（52条件） |
| --- | ---: |
| 学習側ランダム欠損2,048セル / 最近傍 | 0.030158 |
| 連続地域Holdout / 許可済train最近傍 | 1.361774 |
| 連続地域Holdout / train定数平均 | 1.184200 |

連続地域で最近傍が定数平均より良かったのは**12/52条件**。評価対象から最も近い許可済trainセルまでの距離中央値は4foldそれぞれ91,92,91,93セル（10m単位）、ランダム欠損では1セル。したがって、Masked reconstructionの簡単さを空間外一般化と混同してはならない。地域の評価難度と距離/分布差を区別する必要がある。これは科学的なGeoFM性能を示すものではない。

**QA 12/12 PASS**：現物原本SHA、13バンド共通マスク、train/test/embargo分離、学習側だけの正規化、隠したセルを予測源に利用しない検査、非公開原本の再配布防止等。
**科学的採用 HOLD**：2015年基準に対するDEM地表実測時点、利用条件、T1/T2学習投入、Transformer初回学習方法、一般化評価指標。実Transformer Forward/Backward・optimizer・weight update・64D/128D埋め込みは未実行。

## 公式成果物
- [実行図版3点入りPDF](https://drive.google.com/file/d/1LwfFW3sHl4x1YF0rE3j3OmyxcKseD17a/view)
- [自己完結型HTML（図版埋込）](https://drive.google.com/file/d/1x62Wm0WrW-I5SwdHAPmyvX2y_YMITGNR/view)
- [Python・52結果CSV・距離CSV・図版PNG・Run・SHA一式ZIP](https://drive.google.com/file/d/1dlyjd8b3t92a4ESSXzsvDC2Wpr-e6clq/view)

ローカルZIP SHA256 `6345c6449a8cea9175059bd80a11a1ae946ab4a6ff76358c7edc69da0acd4ac7`、ZIP CRC/SHA PASS。Driveアップロードは受理、Driveからのバイト単位の回読照合は別HOLD。Phase3/4凍結資産無変更。
