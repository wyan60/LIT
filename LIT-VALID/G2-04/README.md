# LIT-VALID / G2-04

AE Fine15景観区分別のSentinel-2 NDVI（2017）検証工程。景観混在系の植生的特徴とES評価範囲の関係を研究するための**第1段階（記述統計）**。

- スクリプト: [LIT-VALID-G2-04_AE15_S2_NDVI_2017_v0.1.js](scripts/LIT-VALID-G2-04_AE15_S2_NDVI_2017_v0.1.js)
- 対象: 藤沢C10 ROI、10m、AE Fine15、S2年次合成のNDVI。
- 出力: 15区分別のNDVI平均、標準偏差、P10/P50/P90、NDVI有効セル数、AEセル数、NDVIカバー率、GEE地図レイヤ。
- 再利用入力: `LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01`、`C10_Fujisawa_S2_2017_L1C_Median10B`、表示用`C10_Fujisawa_AE2017_PCA15_LocalFit`（いずれも `projects/japan-landscape/assets/` 以下）。
- 運用: GEE Code Editorに貼り付け実行。CSVを必要とする場合だけ `EXPORT_CSV=true` にしてDriveへのExport Taskを実行する。元Assetは書き換えない。
- 状態: GitHubコード保存・回読済み。**GEE実行検収と実数値の科学的評価は未実施（HOLD）。**
- 注意: NDVIは樹冠面積・バイオマス・CO₂の実測値ではない。原単位の変更、EN01/EN02再計算、未計上量の確定はしない。
- 次工程: AE主成分とNDVIの特徴関係を調べ、混在系における森林機能の潜在的取りこぼしを評価する。研究責任者の検収ゲートで停止。

## S02：AE主成分×NDVIの相関（2026-12-26）
- [GEEスクリプト v0.1](scripts/LIT-VALID-G2-04_AE_PC1_15_NDVI_Correlation_2017_v0.1.js) — 全域＋Fine15各15区分におけるPC1～PC15とNDVIのPearson相関（16群×15＝240行）。
- PCA得点はC10の2017年既存Assetを使用。各群の共通有効セルだけで平均を引き、共分散から相関を算出。区分別の有効セル数とrの符号・絶対値を記録。
- 原Asset不変、CSV Exportは既定OFF。GEE Code Editor実行・数値妥当性は未検収（HOLD）。
- 相関はNDVIとの特徴対応であって植生種類の同定・樹冠・バイオマス・炭素ストック・CO₂推定ではない。PCの意味を相関値だけで命名しない。
- S01区分別NDVI分布とS02相関の両結果を見て、植生関連PCを選ぶ研究責任者ゲートで停止。

## S02 v0.2：GEE同時集計数エラー修正（2026-12-26）
- [v0.2 スクリプト](scripts/LIT-VALID-G2-04_AE_PC1_15_NDVI_Correlation_2017_v0.2.js)。
- v0.1 GEE Console実行で `Too many concurrent aggregations` が発生。各区分内の複数 `reduceRegion` を地図化した実装に起因する。
- v0.2は既存15PCとNDVIの一次・二次・交差積モーメントを、**1回の `reduceRegion` の `sum().repeat(...).group(...)`** に置き換え、全域値は区分集計の合算から求める。期待240行。
- v0.1は失敗履歴として保存。v0.2のGitHub回読PASS、GEE実機再試験未実施（HOLD）。元アセット・原単位・既存評価は不変。

## S03：同一NDVI帯におけるAE主成分の景観別比較（2026-12-26）
- [GEE v0.1](scripts/LIT-VALID-G2-04_Matched_NDVI_AE_PC_2017_v0.1.js)
- 目的：NDVIの値を揃えてもAE主成分が景観区分を区別できるかを、先ず記述的に調べる。NDVIが物理的定義を持つ分光指数であり、AE-PCAの各成分の物理的解釈は未確定という区別を維持。
- 同一のC10藤沢2017年AE-PCA15、S2年次合成、LIT-AE Fine15を固定格子で結合。NDVIは[-1,0)、[0,.2)、[.2,.4)、[.4,.6)、[.6,.8)、[.8,1]の6層で比較。15景観区分×6帯、最大90行を記述統計出力。
- 集計値：有効画素数（整数期待）、観測面積相当ha、平均NDVI、PC1〜15の平均・標準偏差。NDVI帯の出現率は樹冠面積を意味しない。30セル未満の群は小標本フラグ。
- 単一の`ee.Reducer.sum().unweighted().repeat(32).group(...)`で集計。前工程の小数セル数問題を避けるため、同一10m格子の有効セル中心を等重みとして扱う。
- 検収：Asset読取、集計エラーなし、出現群数0〜90、セル数が整数、PC統計に非有限値がないこと、代表群AE3・AE7-1・AE7-2・AE9-1を比較。GEE実行と結果の科学的判断はHOLD。
- 本工程では樹冠面積、バイオマス、EN01/EN02、原単位、景観分類、Viewerを変更・推計しない。相関・クラス間分離を独立正解の証明と読み替えない。

## S04：H27土地利用 × AE Fine15 × S2-NDVI（2026-12-26）
- [GEE v0.1](scripts/LIT-VALID-G2-04_H27_AE15_NDVI_CrossTab_2017_v0.1.js)。既存C11-H27土地利用（2015）・LIT AE Fine15（2017）・C10 S2年次合成（2017）を再利用。セル中心を同じ10m格子へ合わせ、一括 `reduceRegion` によってH27土地利用×AE15×NDVIの6階級の出現数・NDVI平均/SDを求める。CSV出力既定ON。
- 目的：同一土地利用区分に複数AE景観・異なるNDVI帯が含まれる量を測り、土地利用のみの一律原単位適用による潜在的な表現不足を検討する。**炭素ストックの評価誤差・樹冠面積は計算しない**。
- 検収：三重キー一意性、整数セル数、NDVI帯範囲、欠測数、既往C12クロス表との版差・マスク差を区別。GEE実機数値未確認、科学的判断HOLD。
- 原単位・景観区分・既存ES計算・Viewer不変。G2 S01〜S03の研究責任者判断記録は別保存。

## S06：AE-PC2/5/10による景観別NDVI説明モデル（2026-12-26）
- [GEE v0.1](scripts/LIT-VALID-G2-04_S06_AE15_PC2510_NDVI_OLS_2017_v0.1.js)。2017年AE15各区分で NDVI = b0 + b2 PC2 + b5 PC5 + b10 PC10 を暫定推定する。
- 15区分共通有効セルを等重み1回集計したモーメントから係数、標本内R²・RMSEを計算。CSV export既定ON。
- モデルは**M2a（NDVIの説明）**。観測NDVIや原単位は置換しない。炭素密度の推計精度・PCの物理的意味・植物相の識別力を保証するものではない。
- 農業施設の地上部作物バイオマスは今回のストックに算入せず、土壌炭素評価を別管理。GHコード160は本回帰から除外。
- GEE実機実行、係数数値、空間分割による外部的な予測検証は未実施（HOLD）。15区分の係数・有効セル・R²/RMSE・条件不良を確認後に研究責任者ゲート。

## G2-04工程終了・Knowledge Core設計への引継ぎ（2026-12-26）
研究責任者判断により、AE-PCA-NDVIのS01〜S08探索的検証と条件依存・関数型原単位の基本思想は今回で一区切りとした。閲覧用[正式閉鎖PDF](https://drive.google.com/file/d/1yVCqrCJ4CmGBLlsVkVUXa3g56SV1Sa39/view)、[Markdown判断原本](G2-04_CLOSEOUT_DECISION_v1.0_20261226.md)、[図版付きHTML](G2-04_CLOSEOUT_DECISION_v1.0_20261226.html)を参照。EC01は路線価による既存相対価格面をREUSEし新規地価回帰は実施しない。交通立地由来モビリティCO2は今回の調整区域主体の評価に適用しない。既存原単位DB・EN01・Viewerは変更せず、Knowledge CoreのVariable/Formula/Dependency/Run系譜設計を次の独立工程とする。炭素較正・科学的式採用はHOLD。
