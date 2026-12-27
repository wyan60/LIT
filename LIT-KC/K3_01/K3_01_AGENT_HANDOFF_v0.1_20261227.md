# K3-01 Agent委任仕様 v0.1 — 10mセル研究用抽出と空間CV事前設計
2026-12-27 | Status: HANDOFF_APPROVED / AGENT_EXECUTION_NOT_STARTED

## 目的
K3-P0で証拠化した2017 AE Fine15 / AE-PCA PC2,PC5,PC10 / Sentinel-2 NDVIの一致した10m格子を対象として、**既存データを上書きせず**検証用セル別研究データの品質監査・必要な限定Export可否判断・空間ブロックCV設計を行う。目的変数NDVIは中間観測値。景観区分別関数型原単位の科学モデル採用や炭素密度推定は対象外。

## 実行前参照
1. `LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` を一度読む。
2. 対象資産のみASSET/LOCATION/SCRIPT/RUN/DATASET/原典を照合。
3. [K3-P0総合報告](../K3P0/Closeout_v1.0/TECHNICAL_REPORT_JA.md) と [K3-P0元Issue](https://github.com/wyan60/LIT/issues/58)、G2-04 S03/S04/S06原JS、S06 CSV、K1/K2既存36系列を参照。
4. 元データID：`projects/japan-landscape/assets/LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01` band `Fine15`、`.../C10_Fujisawa_AE2017_PCA15_LocalFit` PC2/5/10、`.../C10_Fujisawa_S2_2017_L1C_Median10B` B8/B4。
5. 共通格子EPSG:32654、10m、affine [10,0,354260,0,-10,3919300]、431×402、S06 UTM ROI。grid_id=431*row+col、0-origin。

## A〜F 作業
A. 既存Console証拠とソースコード・入力マニフェストを回読し、GIS独立実体取得済みとユーザーGEE Console観測を区別する。過去結果35/131セルを不必要に再実行しない。
B. GEE認証環境が利用できればImage存在、native projection、マスク、セルID、入力バンド有効条件を非破壊検査。利用不可ならNOT_ACCESSEDと明記。
C. 全件Export実行前に研究用データ契約（row/col/grid_id、座標中心、Fine15、NDVI、PC2/5/10、原アセットID・年、mask/status、版・SHA）を確定。**全件Exportは研究責任者の別ゲート承認までOFF**。必要な小標本previewは可。研究用CSVは個人情報・機微の地物属性を含めない。
D. 空間block CV設計候補：100/250/500m等の複数空間blockサイズを単位とし、地理的分離と境界bufferの感度検討、景観15区分別の標本数とクラス欠損、neighbor leakage、空間的自己相関、年次整合を点検。基準モデル（平均NDVIのみ、AE区分のみ、PCAのみ、区分＋PCA）を比較設計。サイズ/閾値は仮説であり科学的採用ではない。**実際のCV回帰・係数推定は実行しない**。
E. 背景のS03/S06 ROI統一条件（UTM S06を基準、S03歴史条件は別版保持）、NDVIと最終EN01炭素密度を区別し、空間尺度・原単位観測/適用スケール・評価年・土地利用年を分離。
F. 結果・HOLDと再現性を詳細MD、図版入りHTML/PDF、検査CSV、コード、run manifest、SHA ZIPにまとめてGitHub/Driveの既存正確な保存先に別版登録→直接回読。GEEライブ証拠なければその画像/ログを捏造しない。

## 停止条件
モデルfit、空間CV実行、係数ADOPTED、EC01/EN01新規推定、G2科学採否、正式Knowledge Core/原単位DB/Viewer移行、shadow稼働は禁止。外部認証/独立検証の未達をHOLDとして保持。実施できた作業を提出した時点で研究責任者の次ゲートで停止。
