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
