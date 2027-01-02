# G30｜全域10m Local GeoFMを完了させるためのPhysical13広域支持整備・固定モデル推論
2027-01-02｜研究責任者 GO（全域ミッション継続）｜SPEC_READY / AGENT_NOT_STARTED

## 未完了の研究ミッション
G29 ARCHIVE_PASSは診断・保存の成功のみ。全域GeoFMは167245セル中28494のみ、追加0。全域ミッションはOPEN。C11/C12既存原典を優先再利用し、不足する空間支持だけ補修した後、G28 Q1 342 anchors固定モデルで新規適格セルを推論する（再学習なし）。G28/G29の検証済み値・出力・SHAは不変。C11原本/既存Viewer/正式LITは改変しない。

## この時点で確認した実在する原資料
- wyan60/note の C11/C12 ASSET_REGISTER.mdには `projects/japan-landscape/assets/C11_Fujisawa_DEM5A_Buffer1000m` の登録記録。GSI DEM5Aの広域5m UTM54N、1261×1203、DEM ROI+1000mを既に整備、ROI被覆99.837%、buffer1000m被覆99.814%。これは元の物理13ではない。調製2025-06-20、観測日ではない。
- 同ディレクトリの C11_Terrain_Physical13_Final10m 13band, Final100m、及び T1b_90_10m/32bandなどの登録記録。Physical13の現存tifは10m 431×402、ROI内中心167245のうち163898で有効、**境界外のPhysical13 13bandを含むとは確認されていない**。
- C11_Fujisawa_Terrain_Multiscale_v1.js（元 GEE 5m DEM・多尺度）、C11_DEM_build.py（元GSI GMLから広域5m DEMの再投影）、T4 design/audit とT4b registration報告で元計算系譜/バンド定義/有効率が確認済み。既存T4 ZIPと元ラスタはMac/Drive台帳から探す。C11_T4_terrain_dataset_design_and_audit.md のPhysical13: Elevation/Slope/Eastness/Northness, TPI50/150/500, ElevationSD50/150/500, SlopeSD50/150, TR150/500 = ElevationSD150/500。既存90%採用ルール・Slope演算・5m→10m処理とNoDataを変更しない。
- G29最終報告: 138751除外の主因 格子外74735, 地形中心欠損1286, 近傍地形欠損62730。G28/G29合格28494。S2単独主因0。ただし地形支持拡大後にはS2・地物観測支持を再確認。

## G30-0 既存広域ソース直接照合（新規再取得の前）
1. Mac/Drive/GEE AssetのCatalog既存所在だけを追跡。DEM5A_Buffer1000m 5m原値、T1b/Physical13派生コードとsource/provenance, checksum, epoch, nodata and coordinate exact transformsを一度readback。研究環境に原本があれば再ダウンロードを求めない。Mac非公開の原DEMと元32/13bandの所在をGitHubへ露出させない。
2. G29の未支持セルマップとROI格子上に、広域DEMの実測カバレッジ・500m TPI/SD演算半径・56セル地形context支持を幾何的に重ねる。**Physical13をROI外へ単純延伸/リサンプリングしてはいけない**。本来の5m DEMから元と同じ13変数をROI+必要幅で計算する。
3. 必要な広域DEM半径は『中心から56×10mの周辺支持』と『各周辺Physical13自体が半径500m等の DEM演算を要する』との和を満たす必要がある。軸方向で最大約1060m（560+500）、矩形の対角方向の必要余白はそれより大きい可能性がある。**1000m bufferは目標全域の厳密支持を保証しない**。同一座標系でROI各セル、DEM footprint、円形500m kernelの幾何支持を実測し、厳密なcoverage（原DEM由来）を算定。
4. G7 13×36 slot の地形窓と G12 support mask/normalizersを再読取。元Physical13の近傍56セルの意味、境界条件、masked/unmaskedの規則をコードで確定し、作成した拡張版が実学習のinput semanticsと数値的に一致することを検証する。
5. 既存広域DEMが不足する範囲のみ、既存C11 DEM5A原GML/同一調製・仕様（必要なら隣接既存メッシュ）を優先探索。追加sourceの来歴や調製日/測量時点差を記録。登録原本で足りない部分は新しい正規ソースを合法に選択取得し、SHA・観測カバレッジ・同一格子再現性を確認。NoDataから補間した値を実測と偽らない。

## G30-A 数学的に同じPhysical13の不足領域だけを派生作成
- 元5m DEMから計算。Slope, Eastness, Northness, TPI50/150/500, ElevationSD50/150/500, SlopeSD50/150, TR150/500を固定C11 T4定義で生成。近傍窓、5m→10m重み、>=90% support採否、-9999 nodata、CRS32654、native 10m affine and ROI masksを保持。T1bとT4の閾値が異なる場合は当時の最終Physical13実装で検証した正しい仕様・数値系譜を優先し、定義不明なら仮値を正式扱いしない。
- 境界・ROI外追加セルの必要部分を派生するが、既存ROI内Physical13を全置換しない。少数から数百の固定G28既存セルと元13band/有効maskのバイト/数値照合を行い、P13の旧ROI内で差がある場合は再現性が成立するまで原因確認、元値を上書きしない。全域候補 + 560m context のラスタに観測由来maskを必ず持つ。
- 何が実測可能かは支持マスクで数える。100%実測で成立できない場合はその欠測を分離し、追加取得の根拠を明記。閾値を緩めて全域達成したと見せない。

## G30-B 追加Local GeoFM推論、S2/AE三者全域比較
- G28既存28494埋め込みをUID/SHAで再使用し、追加で入力支持を満たすROIセルだけ固定Q1 GEO 64Dモデル+学習時train-only normalizerでMPS推論する。training updates 0。追加入力がG28と同じであることを既存G16D/G28に照合。訓練地理との重なりは探索目的では別フラグを残しheldout-safeと誤称しない。
- S2/AEは全域167245セルの既存G29基準を再利用、GeoFMに追加セルが生じたときのみ共通新セル集合のPCAを再fit。同一mask、PC1-10, centered/zscore, RGB, spatial associations（GEO vs S2 同地点 PC scores /RV/地形地物条件付き感度）を追加計算。旧C11-C12検証は再実行しない。
- ROIが完全にならない時は、次の足りない入力コンポーネント・エリア・取得候補を示して現実の追加原本整備へ進む。追加推論が0なら同じ『coverage diagnostics ARCHIVE_PASS』で全域ミッションを終了扱いにしない。

## G30-C 図版、Viewer、技術報告、検収
- 新しいRun版・Mac restricted full resolution GeoTIFF/Zarr 64D/masks, public aggregated output, 3-way PCA RGB, terrain coverage figure, reason masks, QA logs, preflight acceptance, figure-embedded HTML, PDF, Markdown, code, source provenance, SHA ZIP CRCを正式保存。GitHub新規ブランチ、所有者限定Drive、Master Catalog ASSET/LOCATION/AUDITへ追補して回読。G28/29旧成果とPhase1–4凍結版は不変。
- AGENT はG30-0→G30-A→G30-B→G30-Cを形式的な『次へ』確認なし連続実行。Codex sandboxでPyTorch Xbyak Error11の時はMac通常ターミナルの単一安全runnerを自動作成し、必要箇所でのみ実機実行依頼。データ取得許可/権限制約や原本不足はHOLD_SOURCE_SCOPEで明示しほかの有効工程は継続。学習変更・原本上書き・本番Viewer改造は禁止。閲覧実機検収はGUI_NOT_VERIFIEDのまま分離。

## 完了判定
- G30のアーカイブ検収と、GeoFM全域167245有効セル到達は別ステータス。前者がPASSでも後者が不達ならMISSION_OPENと記録。ROI全域で科学的入力支持が成立し、全セルに同一モデル推論が実際になされた場合に限り FULL_ROI_INFERRED を許す。独立景観境界未取得、accuracy NOT_TESTED、scientific adoption HOLDは継承。