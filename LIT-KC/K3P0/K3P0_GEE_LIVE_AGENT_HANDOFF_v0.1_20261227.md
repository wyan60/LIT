# K3-P0 G2-04｜GEE実体・共通マスク・セルIDのAgent検収指示 v0.1
2026-12-27 / 対象：藤沢2017年NDVI–AE-PCA / 状態：**HANDOFF_READY・LIVE_GEE_NOT_STARTED**

## 目的
G2-04 S06で使われた3 GEE Imageの**実体**を読み取り専用で検証し、格子・バンド・共通マスク・安定セルIDを確かめる。旧CSVに記録されたS06 167,245、S03 167,210、H27交差167,114の差35/131セルの原因を、実セル集合を比較して証明または棄却する。現段階は実験前のソース適合性ゲートであり、NDVIの新規回帰、空間CV、炭素密度係数推定、正式DB・Viewer更新は行わない。

## 起動時参照
まず `wyan60/LIT/LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` を回読、必要なASSET・LOCATION・SCRIPT・RUN・DATASETレコードだけ取得。原本・監査結果：
- `LIT-KC/K3P0/CellLocator_v0.1/TECHNICAL_REPORT_JA.md`、`AUDIT_RESULT.json`、`SOURCE_ASSET_LOCATOR.csv`、`GATE_RESULTS.csv`
- **実行ベース**：`LIT-KC/K3P0/CellLocator_v0.1/GEE_CELL_SAMPLE_PREFLIGHT_v0.1.js`（初期 `EXPORT_CELL_CSV=false` のまま）
- `LIT-VALID/G2-04/scripts/*S06*`、`*Matched_NDVI_AE_PC*`、`*H27_AE15_NDVI*`、`*AE15_S2_NDVI*`
- `wyan60/note/C_series_geofm_japan/C11_C12_shared_data/ASSET_REGISTER.md` と `LIT-P1-08a_Backup_Plan_v01.json`
- Issue #57と科学的原則 G2-04「NDVIは**中間目的変数**」。

## 参照画像（既存アセット、絶対に上書きしない）
`projects/japan-landscape/assets/LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01` band `Fine15`
`projects/japan-landscape/assets/C10_Fujisawa_AE2017_PCA15_LocalFit` bands `PC1..PC15`
`projects/japan-landscape/assets/C10_Fujisawa_S2_2017_L1C_Median10B` bands `B8,B4`
S04 H27土地利用アセットはS04元コードの**実際のID・バンド**を別途抽出・確認してから追加読取。推測名禁止。

共通グリッド：EPSG:32654、10 m、アフィン`[10,0,354260,0,-10,3919300]`、431列×402行、ROI `[354260,3915280,358570,3919300]`、IDは0起算`grid_id=row*431+col`。投影は`ee.Image.pixelCoordinates(ee.Projection(...))`の生値が記録どおりの行列範囲を取るか**現物で検証**し、合わなければ式を採用しない。

## Agentの実行範囲（A〜E、取得可能な限り続行）
**A. アクセス・版の実体監査**：利用可能なGEE認証済み接続またはエージェントが許可されたGEE実行環境で、3 Imageの存在、読み取り権限、bandNames、各band native projection/transform、mask、asset metadata、更新履歴と可能ならasset fingerprintを収集。**接続手段や権限がなければ`GEE_NOT_ACCESSED`として停止し、勝手にPASSしない**。既存GitHub JSや台帳記録は現物アクセスの代替ではない。

**B. マスク実数検証**：元S06と同じROI・CRS・crsTransform・unweighted countで
- `M3 = Fine15 valid (15 codes) ∩ PC2/PC5/PC10 valid ∩ NDVI valid`を作り実測し167,245と比較。
- `M15 = Fine15 valid ∩ PC1..15 valid ∩ NDVI valid`を作り167,210と比較。
- `M3 ∧ ¬M15`と`M15 ∧ ¬M3`、各セル位置を数え35セル仮説を直接検証。
- S04原本と同一のH27マスクと結合し、167,114なら**実際の集合一致と排除131セルの位置**も照合。単純な過去件数の一致のみでは原因認定しない。

**C. 格子・セルID QA**：`row:[0,401],col:[0,430],grid_id:[0,173261]`を実測、同一セルID一意、座標中心と左上・右下を確認。S2の2017年・PCAの2017年および元マスク・NoDataの意味を保持。異解像度やgrid misalignmentを黙って補正しない。

**D. 出力判断と条件付追加抽出**：A〜C全PASSなら、まず集計数値・証拠を提出して**研究責任者ゲートで停止**。デフォルト `EXPORT_CELL_CSV=false` を維持。セル全件CSV Exportはこの実体QAの結果を研究責任者が承認した次工程に限定。必要なら読み取り専用5セル previewは可、モデル推定・fold構築を始めない。

**E. 保存・回読**：現物アクセス可能な場合、実際のConsole/metadata出力（日時・使用プロジェクト・スクリプトSHA・画像ID・格子・maskとセル数）を含むRun manifest・集計CSV/JSON・検証コード・図（実画素地図は取得できる場合のみ）と図入りHTML・PDF・MDを新規資産IDで保存。Private raw・認証情報はGitHub非公開化し、公開可能な検証記録だけ`wyan60/LIT`。Google Driveの既存`GeoAI Platform/C_series/LIT開発`下へ新規別版。SHA256/CRC/再取得、Master Catalog ASSET/LOCATION/SCRIPT/RUN/WORKFLOW/AUDIT更新→回読。現物アクセス不可なら**その範囲・停止要因・未検証ゲートだけを報告**し、虚偽の実行ログ・実画像・PASSを作らない。

## 判定・停止
- `SOURCE_REFERENCED`と`LIVE_ASSET_VERIFIED`、`MASK_VERIFIED`、`CELL_ID_VERIFIED`、`SCIENTIFIC_VALIDATED`を混同しない。
- S06の既存R²=0.220〜0.491はin-sample説明力。今回独立精度評価に昇格させない。
- 旧A05 36系列のValue/Rule/Run 108欄HOLD、PR01旧2622数値行のROW_VERIFIED=0、K1/K2意味論の人間承認待ち維持。
- **正式K3推定、K4、原単位DB・正式Knowledge Core・A05・Viewer変更、shadow移行は禁止**。
- **A〜Eの実施可能分を回収後、研究責任者検収ゲートで必ず停止。**

## 実行可能性
このGitHub仕様の登録はAgent/GEEの実行開始を意味しない。認証済みGEEの実行環境を持つAgentがこの指示を受領して初めてライブ検査となる。