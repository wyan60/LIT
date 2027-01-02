# G28｜既存約340学習アンカーのLocal GeoFMを対象域へ拡張し、S2/AE-PCAと共通格子比較するAgent規程
2027-01-02 / RESEARCH_DIRECTOR_GO / RUNBOOK_READY (execution not started)

## 目的と前提
現行のG12はQ1/Q2/Q3各約340（342/348/343）のtrain anchorから64D Transformerを学習済み。G17/G18/G27Eの96/256局所可視化と**学習範囲は異なる**。まずモデルを再学習せず、G7既存派生格子402×431、nominal167245 10m ROI内の対象に有効な中心だけへ保存済みモデルを適用し、S2・C11 AEの共通セルに対してPCAと地理的構造を比較。局所学習モデルの全域推論は、同じ地域内のout-of-anchor推論／exploratory spatial extrapolationであり独立地域一般化・景観精度ではない。
本工程は、G15_FULL_GRID_FEASIBILITY.jsonのDESIGN_ONLYから実測計算に進む**新しいversioned G28研究Run**。既存G27/G27E、G12 checkpoint、Phase1〜4、KC、C11/AEを改変しない。

## 原本探索と対象データ
- 起点はLIT_Master_Catalog README / MANAGEMENT_POLICY（Agent新セッション一度のみ）。G7/G12/G16D/G17/G23、G15全域構想、C11 S2 2017、C11/C12既存AE-PCA系の該当台帳・原本/計算系譜・利用条件だけ選択回読。既存検収済み全数SHA、元S2ネイティブ寄与を不必要に再監査しない。
- 固定グリッド EPSG:32654 10m 431×402；ROI内nominal167245は対象候補総数で、**有効推論セル数ではない**。地形Physical13、C11 2017 S2 10バンド（元20mを10mへ再標本化した6バンドを含む）、H27 2015建物、Fude 2021筆の個別支持と欠損を使う。外縁/ギャップ/fold purge/権利の欠損を補間して捏造しない。
- C11標準化10バンドPCAの既存全域結果PC1 56.3306%、PC2 32.8343%、PC3 6.8968%、累積96.0617%は**過去の全域参照値であり同一支持の新比較結果ではない**。AE-PCA原本とその対象・出力次元/正規化/有効マスクは事前探索で確認し、もしアクセスできなければAEを`SOURCE_UNAVAILABLE`と記録し、既存成果の断定比較をしない。

## G28-0 — 解析設計の事前固定（全域latentを閲覧する前）
1. 主比較セットとモデルを一つ固定：第一候補はG12 Q1 TWO_GROUP_SIMULTANEOUS 64D、TARGET_HIDDEN_GEO_CONTEXT（近傍S2遮断、地形とH27/Fudeは支持に応じ使用）。Q1 fold train/heldout/purgeは各セルにタグ付け。**heldout-safeと全域transductive内挿可視化を別レイヤー**にする。Q1でheldout-safe支持が領域の一部しかない場合は全域一面の外部検証地図と呼ばない。主モデル以外のfold（Q2/Q3）を混ぜて全域欠落を埋めたり、Q1/Q3のlatent軸を直接結合しない。
2. 全域可視化層は単一Q1 checkpointの推論可能ROIセルを扱い、train areaやtrain近傍のセルはTRAIN_OVERLAP/TRAIN_CONTEXT_NONINDEPENDENTとして明記。fold heldout評価と分離し、精度計算には混用しない。Q1だけで地域全域に必要な入力支持が成立しない場合は、欠測地図として示し、**後付けの支持緩和はしない**。候補の多い地域を自動選別しない。
3. G7支持の56-cell terrain halo、S2派生10m band-valid+四方±9セルの半径4支持、地物30m文脈、13×36 slot、Q1 train-only normalizer、source masks、token orderを継承し、非支持セルと未リンク地物=存在しないを区別。G16D 96中心・32重複セルの固定モデル推論再現性を少数QAに再利用。
4. 既存G15が指示する先行小タイルのtile/untiled一致QAを必須とし、数値許容差、バッチ候補128/256/512、座標・n・SHA、estimated runtime/memoryを**latent結果閲覧前**に固定。10m隣接にわたるチャンネルの重複/境界処理を事前固定。
5. PCA群： (a) 2017 S2 10band PCA, (b) 既存AE embedding/PCA, (c) Local GeoFM Q1 64D。**主比較は同一候補セル集合の交差マスク**、かつ中心化のみと軸z-score後の両系列を同じ列で報告。各モデルの元次元数・次元符号・標準化や出力特性を明示し、rankの直接優劣・情報量の因果的増加を主張しない。可視コンテキストはQ1同一checkpointの副評価（S2 neighbor inputは目標依存の危険性を区別）。S2 PCとAE PCをLocal GeoFMの学習教師には戻さない。
6. PCA fit sampleが共通セルか、別域fit済みPCA投影かを別IDにする。共通サンプル再fitしたPCAを比較主表とし、元C11全域PCA96.0617%などは外部履歴参照として併記。符号を最大絶対loadingで正に固定、RGB PC1→R/PC2→G/PC3→Bのスケール・分位点・clippingを記録。PC1〜PC10の寄与率・累積率・effective rank（中心化）、PCA3距離順位/近傍、局所地理分布を比較。Q1学習域と保留域別にも要約。
7. 比較空間のサンプリング：3モデル共通有効中心を主、外縁の不足領域は透明/欠測マスク、対象域全域の有効率、空間ブロック被覆、類似地形群などを報告。S2/AE欠測が主比較を極端に狭める場合でも別マスク/別母集団の参考解析として分離し、広域比較の結論は限定。
8. 一連の主指標/補助指標・データアクセス・計算範囲・negative cases・GUI状態・保存成果を事前登録してSHAを凍結。代表地点・可視化色を結果に合わせて後選別しない。

## G28-A — 実際の全域推論
- Agentはまず既存コードとモデルに対してstatic/NumPy準備と入力QA。Mac閉域で全適格10m中心の入力をタイル/チャンク生成しread-only MPSでQ1固定モデルのみバッチ推論。**追加学習0回、モデル重み改変0回**。テスト済みG16Dの同一中心入力/埋込のパリティと重複セルのバイト/許容差一致を検証。失敗なら該当tileだけ原因診断、既往成果の再処理はしない。
- Codex sandboxでPyTorch Xbyak Error11がある場合は、固定済みMac通常ターミナルの一括ランナーを1本出し、当該RunだけWAITING_NATIVE_EXECUTIONとする。その他のCSV・比較基準・図表テンプレ・台帳作業は継続。未実行の推論を実行済みと断定しない。
- Private GeoTIFF/Zarr/NPZ: 64band、grid transform、eligible/support/train/heldout/purge/mask bits、checkpoint/input/normalizer hash、source time、chunk/resume log、n inferred/coverage、技術受入。非公開元座標・個別64D・checkpointはMac restricted。別foldの推論は科学的な第二条件として再事前登録。

## G28-B — S2 / AE / Local GeoFM共通支持分析
- 同一10mセルセットで再fit PCA: S2 10band、既存AE（実体を証跡確認した次元数・年・適用域）、Local GeoFM64Dを別々に解析。PC1〜PC10寄与率・累積・PC4以降残差、effective rank、PCA RGB（同一地理的範囲の3並列地図）とPC1/2/3の単独地図を作成。
- 比較には、(1) 共通セル中心化、(2) 同じ共通セルの軸z-score後、(3) 学習・保留・purge区別、(4) 位置・S2情報の元観測/モデル利用状況、(5) 空間ブロック感度を含める。
- PC空間同士の分散割合だけでは『情報増加』と結論しない。地理変数/地物、G23局所区分、既存AE区分の事後比較は外部独立参照とは別系統。学習/評価漏洩、トレーニング域含有セルへの性能報告を防ぐ。元分光のPCAのような広域連続構造と、64Dの局所構造を対比し、距離帯と隣接パターン・空間的一貫性・遮断差を数値化。
- 3モデル共通支持に該当が0なら主比較NOT_TESTEDとし、代替の二者比較/既存全域図の記述的対照を行う。その際モデル変数の同一性や有効範囲を偽装しない。

## G28-C — Viewer・報告・正式保存
- 別版の「G28 Full-Domain Embedding Explorer」をG27-Eのmodule contract互換read-only研究ビューとして作る。対象域を地図上に表示するには正確な座標が必要なMac閉域版と、公開集計/非識別図版版を分離。各図の画面に全域候補/有効推論/共通支持/heldout-safeの区別を明記。AE/ES/LI/G27/G27E既存凍結版は改変しない。
- 最低限の図：対象域有効・除外マスク地図、S2/AE/GeoFM PCA1-3 RGBの同一セル並列地図、主成分寄与率と累積、PC1/PC2/PC3単独地図、train/heldout/purge境界図、空間支持差、入力地物の事後説明、推論チャンクQA。各図と指標の年次/モデル/前処理/原本SHAを表示。
- 詳細技術報告MD、図版埋込HTML（自己完結）、PDF、原図/数表/出典/コード/個別窓QA/Run manifest/SHA/ZIP。Master CatalogのASSET/LOCATION/AUDIT、GitHub新規版、所有者限定Driveへ非破壊保存・remote readbackとSHA/CRC。Browser実機は最後の最小Mac確認に回し、GUI_NOT_VERIFIEDを勝手にPASSにしない。
- G14/G24独立境界なし、景観精度NOT_TESTED、G23局所区分PROVISIONAL、モデル正式採用HOLD。G25（他地域展開）はこの実験ではなくLIT全体次期ミッションとして延期のまま。

## 一括実行権限・停止
研究責任者の本GOによりAgentは上記preflight→新規全域inference→共通域PCA→報告→正式保存まで、形式的な中間承認なしで連続可能。実質的な権限/データ真正性/学習保留域リーケージ/領域支持破綻など科学的に無効な場合は対象比較をHOLDし、他の有効な部分は続行。正式採用・破壊的変更・本番Viewer導入は別ゲート。新しい計算前のレシートを固定、実行したMPS呼出し数だけを記録する。

STATUS: RUNBOOK_READY, AGENT_NOT_STARTED, G28-MPS_NOT_RUN.