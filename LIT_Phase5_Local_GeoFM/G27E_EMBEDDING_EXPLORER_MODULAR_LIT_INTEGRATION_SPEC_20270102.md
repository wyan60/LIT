# G27-E Embedding Explorer：将来のLIT独立モジュール統合を前提にした実装規程 v1.0
2027-01-02 / DESIGN_READY / 実装・ブラウザ検収は未実行

## 目的と位置づけ
現在のG27研究ViewerにEmbedding Explorerを直接書き足さない。G27-Eは独立Viewerモジュール（将来のLIT Local GeoFM Embedding Explorer）として別ソース・別パッケージ・独立の起動入口を持つ。現段階ではローカルread-onlyの自己完結配布版として動作させるが、将来のSpatial Intelligence Workbench内では共通ヘッダー・Data Core/Computation Core/Knowledge Coreの契約に接続できる構成にする。
既存Phase4 G5、G27、AE/ES/LI、正式DB/Viewer、既存checkpointは不変更。G27-Eは新規版。G25は引き続き延期。

## 4層構造（静的HTMLに埋め込んでもソース上分離）
1. DataAdapter: G17 Q1の96中心×（VISIBLE/GEO/BLIND）×64D、G18-2 Q3の4窓256中心×GEO 64D、G23局所区分、G26の事後リンクを**Mac restricted**からread-onlyロード。manifest/有効中心/窓/元モデル/マスク/epoch/sha/アクセスを検査。G17とG18-2のモデル、fold、対象窓の違いを保持。
2. AnalysisEngine: PCA/SVD、各主成分の寄与率と累積寄与率、有効ランク、PCスコア、64D行列、地理格子上の可視化集計を**選択集合ごと**に計算。Q1とQ3を混ぜたPCA、異モデルの軸自動整列を禁止。BLINDなど全点同一のときはCOLLAPSE、寄与率は未定義。
3. Visualization: PC1–PC2散布図、寄与率棒/累積線・スクリープロット、64D成分ヒートマップ、8×8局所セル図、選択中心64成分の値/PCスコア/G23区分。生値と軸z-score表示は明示し、PCA再計算条件とは分離。クリックした点と格子セル・ヒートマップ行は双方向に選択連動。窓ごとにクラスタ番号がローカルIDである旨表示。
4. IntegrationBridge: Workbenchとの将来接続契約のみ提供。G27・Knowledge CoreへはURI/IDと証拠状態付きの読み取り専用ナビゲーション。Data/Computation層を跨いで閲覧画面から学習・推論・DB更新を行わない。現在の配布版は外部通信0。

## 独立モジュールのインターフェイス（versioned contract）
- manifest JSON: module_id='LIT-LOCAL-GEOFM-EMBEDDING-EXPLORER', module_version, schema_version, scientific_status, source_runs, datasets, permitted_access, sha256, entrypoints, capabilities, compatibility.
- Dataset descriptor: dataset_id、fold、checkpoint_idまたはsha、context_mode、window_id、n_centers、dimensions=64、grid_id、support_type、epoch/source IDs、private/public状態、pca_fit_scope、derived_sha、partition_label_namespace.
- Read-only public API candidate: listDatasets()、getWindowSummary(dataset,window)、getPCAVariance(dataset,window,scalePolicy)、getSpatialSummary(dataset,window)、getEvidenceLinks(window,localClusterId)。getRawEmbedding(row)は**local trusted/private adapterのみ**。この形を実装契約として文書化し、LIT側実API実装と誤認させない。
- selection event contract: {dataset_id,window_id,cell_id,local_cluster_id,source_run_id}; callbacks onSelectionChange / onDatasetChange。座標の公開や他モデルの暗黙JOIN禁止。安全なローカルIDで選択同期。
- Context handoff from Workbench (future): optional region_id, grid_id, source_asset_id, temporal_context, selected_cell_id, scientific_status。受け取れないフィールドはNULLで表示、推定で埋めない。
- Navigation: /modules/local-geofm/embedding-explorer/ を将来の候補入口とし、現在の既存WorkBench URL/portを変更しない。既存AE/ES/LIと同じLIT統合トップへの正式追加は別途承認と統合検収。

## 画面UIワイヤー（responsive）
HEADER: 'Local GeoFM — Embedding Explorer' + G27-E module version + PROVISIONAL/NOT_TESTED/HOLD、Source/Run、dataset/fold/context/windowセレクター。
MAIN 2×2: 左上 PCA 2D散布図（3Dは将来オプション）、右上 PC1〜PC10寄与率・累積寄与率・scree・有効ランク、左下 8×8局所格子、右下 64D成分ヒートマップ。モバイルでは一列に縦積み。
DETAIL: 選択セルの64成分値・PCスコア・局所区分ID・物理/建物/農地筆の観測支持。G26事後証拠（関係種別・時点・独立性・NULLを保持）、G27へ移動可能な根拠参照。
FOOTER: 入力とモデルのSHA/版、観測時間、支持範囲、学習なし/推論なし、分類精度NOT_TESTED、技術検収とGUI検収を分離して表示。
マウス・キーボード双方で点・セル選択、凡例の説明、未リンク値を示す。色を同じクラスの意味として他窓へ越境させない。

## 出力する図表
図1 Q1/Q3を個別計算したPC1×PC2散布図（窓/局所区分で着色）。図2 各選択集合PC1〜PC10の説明分散比と累積寄与率。図3 64D成分×中心のヒートマップ（raw表示・標準化表示は別）。図4 8×8局所格子とクラスタID・選択位置。図5 PC1/PC2/PC3スコアの局所格子表示。図6 G27/G26接続の来歴と安全境界。
表1 Dataset/モデル/fold/mask/n/時点/sha; 表2 PC1〜PC10固有値/寄与率/累積率、有効ランク; 表3 局所区分頻度、PCスコア範囲と地物支持; 表4 G26後付け関係（relation_kind/evidence_independence/epoch/NULL）; 表5 技術QA、GUI QA、学術状態、未実装機能。

## 計算上の明示的な注意
AE-PCAとの類比は**寄与率の表示形式のみ**。AEの既存PCA軸・係数との同一性を主張しない。64Dの『元の次元』は学習済み潜在成分であり、その各成分の絶対的地理意味は自明でない。
寄与率は64Dの中心化共分散固有値から計算、合計は対象集合の非ゼロ固有値について100%。寄与率はモデル重みの寄与率や入力地形/農地筆の因果寄与率とは異なる。符号反転の任意性を説明し、PC1の各窓の比較を軸一致と見なさない。
rawとz-scoreの区別: 成分表示の色分け/標準化とPCA fit preprocessingを別制御にし、操作ラベルが同じ概念と誤認させない。ランクの計算は中心化した64Dと表記。
安全: private 64D、10m正確座標、checkpoint、詳細個票は公開用GitHub/Driveの静的HTMLに埋め込まない。閲覧用Macのprivate HTMLはprivateディレクトリに別生成してよい。公開版は粗集計/模式図だけとし、実値閲覧と明確に分ける。

## 推奨ディレクトリ/成果
G27E_.../src/adapters/{private_npz_adapter.py,public_summary_adapter.py}; src/analysis/pca.py; src/ui/{viewer_template.html,viewer.js,viewer.css}; src/integration/lit_module_contract.json; tests/{test_pca.py,test_adapter.py,test_viewer.js,test_privacy.py}; scripts/build_viewer.py; safe/{G27E_VIEWER_PUBLIC.html,G27E_REPORT_JA.pdf,G27E_REPORT_JA.html,G27E_REPORT_JA.md,EXPLAINED_VARIANCE.csv,PCA_SUMMARY.csv,FIGURES,MANIFEST.json,SHA256SUMS}; restricted/{G27E_VIEWER_PRIVATE.html,private_vectors_cache/}。
実際の技術選択は既存G27のPython/JS・自己完結ファイル方式と整合させる。依存が複雑化する新ライブラリは原則追加しない。

## Agent受入・保存
Stage1: 既存Mac closed filesを元SHAで選択照合、G17/G18-2/G23/G26/G27の実体がどこにあるか確認。新規モデル呼出し、再学習、再推論は0。
Stage2: モジュール契約/データ境界/画面の設計を前処理結果の閲覧前に固定、実装。PCA寄与率合計・SVDとnp.cov固有値整合・直交性/累積単調性・effective rank・Q1/Q3分離・collapsed caseの負例試験。
Stage3: UI実際の窓選択・マスク切替・点選択・リンク表示・区分3 ID・根拠のNULL・プライバシー漏洩防止をDOM自動試験、別途Macブラウザでprivate版GUI検収。
Stage4: 公開用とMac private版の分離、図表原本とBase64自己完結HTML、PDF、MD、コード、schema/API契約、インストール/将来LIT統合手順を別版保存。
Stage5: GitHub wyan60/LIT、所有者限定Google Drive、Master Catalog ASSET/LOCATION/AUDITへ新規版登録。実体再取得・ZIP CRC・SHA照合してARCHIVE_PASS。実ブラウザ未検証ならGUI_NOT_VERIFIEDと記録。
正式Workbenchへの組込み・機能配布・利用権変更・外部公開・景観意味論採用は別ゲート。G27のFREEZE_PASSは変更しない。

## 進捗状態
DESIGN_READY / AGENT_NOT_STARTED。仕様書はG27-Eの実装・実機GUI受入を意味しない。