# LIT K3-P0 G2-04 — 2017年セル別入力アセット所在・格子条件の限定監査

2026-12-27｜資産 `LIT-KC-K3P0-CELL-LOCATOR-001`｜読取専用｜**GEE現物NOT_ACCESSED、K3推定未着手**

## 1. 目的と今回の成果
S06の保存集計CSVには個別セルIDがない。今回、保存されたS06/S03/S01原本GEEスクリプトと歴史的GEE Asset台帳、Phase1 10mバックアップ格子仕様を直接照合し、S06で参照した3 Image Asset IDと、個別セルを識別するための格子契約を確定した。**アセットIDの存在記録を、現在のGEE Asset実体への直接アクセスと混同しない**。GEEに接続する実行ツールが本工程にないため、バンドの現物検査・共通マスク照合・画素抽出は未実施。

## 2. S06原本コードの指定値
- AE15：`projects/japan-landscape/assets/LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01` の `Fine15`。
- AE-PCA：`projects/japan-landscape/assets/C10_Fujisawa_AE2017_PCA15_LocalFit` の `PC2`, `PC5`, `PC10`。
- Sentinel-2 2017：`projects/japan-landscape/assets/C10_Fujisawa_S2_2017_L1C_Median10B` の `B8`, `B4`、`normalizedDifference(['B8','B4'])` を中間目的変数NDVIとする。
- ROI：`[354260,3915280,358570,3919300]`、CRS `EPSG:32654`、affine `[10,0,354260,0,-10,3919300]`、格子431×402、10m。ID = 0-base row ×431 + col、中心座標 `(354260+10(col+0.5),3919300−10(row+0.5))`。
- AE有効対象は15コード `[1,2,11,12,21,22,30,40,50,60,71,72,80,91,92]`。S06の有効条件はAE分類と **PC2/5/10** とNDVIのマスク交差。S06の歴史的有効セル合計167,245は**集計CSVの数値で、今回の現物再計数ではない**。

## 3. 集計対象の差と解釈上の限界
| 比較 | 過去の集計値 | 差 | 実コード上の可能な原因 | 現物確認 |
|---|---:|---:|---|---|
| S06 (PC2/5/10) | 167,245 | 基準 | 3バンド共通マスク | 未実施 |
| S03 (PC1–15) | 167,210 | −35 | S03は15 PCAバンドの共通マスクを使う。3バンドより厳しい可能性 | **HYPOTHESIS** |
| S04 (H27クロス) | 167,114 | −131 | Phase1に保存されたH27 LUSEH27有効セル数も167,114。H27参照マスクが追加された可能性 | **HYPOTHESIS** |

差は*原本値として確認*したが、その差を生じた個別セルの位置・集合包含関係は未検証。特に2015 H27と2017 AE・S2の時間差、旧C10 ROI PCA15アセットの処理・版情報は原本記録からのみ識別。区分ごとのin-sample R²を独立検証精度としない。

## 4. 取得範囲
- GitHub原本：`LIT-VALID/G2-04/scripts/*S06*`, `*Matched_NDVI_AE_PC*`, `*AE15_S2_NDVI*`。
- GitHub既往資産台帳：`wyan60/note/C_series_geofm_japan/C11_C12_shared_data/ASSET_REGISTER.md`。ここでC10 PCA15とC10 S2がGEE Imageとして記録される。
- Phase1固定格子：`wyan60/note/.../LIT-P1-08_Backup_Plan_v01.json`。セルID、原点、中心座標式、分類バンドと登録状態を参照。
- Google Drive正式G2-04 ZIP `LIT-VALID-G2-04-001_v1.0_20261226_PRIVATE.zip` を取得しCRC PASS（23件）。内部はCSV4種、GEE画面・図・報告・台帳であり、10m 3アセットの実ラスタやセル別サンプルは**含まれない**。
- Google Driveで3つのGEE Image Asset名を検索したが、同じ名前の元Imageファイルは見つからない。クラウドGEEへのアクセス未実施であり「不存在」とは判定しない。

## 5. 次の実体検証と研究責任者ゲート
`GEE_CELL_SAMPLE_PREFLIGHT_v0.1.js`を別版で準備。**既定ではEXPORT_CELL_CSV=false**、コード実行時は元GEEアセットを変更せず、Imageメタデータ、共通マスク3/15バンド、画素座標の範囲をConsoleで検査する。アセットの読取が成功し、実際のrow/colとcountを検収してから初めてセル別CSVの新規Exportを許可する。Exportには原本そのものではなく、分類コード、PC2/5/10、NDVI、`valid_all_PC1_15` と安定ID/中心座標を保存し、別版・SHA・適用条件を登録する。H27交差検査、厳格な空間ブロックCV設計はセル実体照合後の別工程。**新規OLS/K3関数推定、係数の科学的採用、正式DB・Viewer・shadowへの移行はNO-GO。**

## 6. 判定
`ASSET_ID_AND_GRID_CONTRACT=DOCUMENTED_PASS`、`GEE_LIVE_ASSET_READ=NOT_ACCESSED`、`RUNTIME_MASK_EQUIVALENCE=HOLD`、`PIXEL_JOIN=HOLD`、`BLOCKED_CV=HOLD`、`K3_MODEL_FIT=NOT_STARTED`。報告・検査コードと現物ハッシュをGitHub/Driveへ保存した後、研究責任者検収で停止する。
