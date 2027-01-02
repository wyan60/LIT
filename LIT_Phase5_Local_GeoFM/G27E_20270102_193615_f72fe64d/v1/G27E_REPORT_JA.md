# G27-E｜Local GeoFM Embedding Explorer

Run `G27E_20270102_193615_f72fe64d`

## 独立研究モジュールと実測の再利用

G17 Q1は96中心の和集合と元の8×8窓2つを表示でき、可視・GEO・全遮断を選べる。G18-2 Q3はGEOの8×8窓4つ。密な中心のユニーク数は352。部分窓は和集合と重複するため独立標本に数えない。

Data Adapterは保存済み配列、マスク、G23局所ID、G26の根拠、G27の来歴をSHAで固定した。既存G27、Workbench、原本は不変。学習、モデル推論とも0回。

![独立4層と検収境界。根拠は固定後に接続する。](FIG06_BOUNDARY.png)

独立4層と検収境界。根拠は固定後に接続する。

## PCAと寄与率の数値検収

13集合の中心化・軸標準化で計26 fit。中心化Q1 GEOの有効ランク1.330、可視2.616。Q3 GEOの窓内は1.307〜2.028。全遮断はランク0で寄与率・累積値・スコアを未定義とした。

各窓・各文脈でSVDを独立に計算。共分散固有値、直交性、寄与率総和、累積の単調性、PCスコア分散を照合した。主成分の符号は任意。既存AEの軸や入力因子の因果寄与と対応付けていない。

![PC1×PC2。点は模式区画の平均、色は窓内最多ID。](FIG01_PCA_SCATTER.png)

PC1×PC2。点は模式区画の平均、色は窓内最多ID。

![PC1〜PC10の寄与率、累積率、scree。](FIG02_VARIANCE.png)

PC1〜PC10の寄与率、累積率、scree。

## 閉域のセル連動と配布版の集計

Mac閉域版は散布点・相対格子・64成分行をマウスとキーボードで連動し、PCスコア、局所ID、観測枠と実使用マスク、G26の根拠を表示する。ヒートマップのraw／軸z-scoreとPCA前処理は別制御。

配布版の散布点・PC図は16中心の粗集計。ヒートマップは8成分ずつまとめた8群を粗集計し、個別行・座標・64D値を含まない。図の輪郭は集計セルの例で、景観境界を示さない。閉域版の原図はMacのrestrictedに保存。

![raw／軸z-score。配布版は16中心×8成分群の集計。](FIG03_COMPONENTS.png)

raw／軸z-score。配布版は16中心×8成分群の集計。

![局所IDと選択例。配布版は4×4セルごとの最多ID。](FIG04_LOCAL_GRID.png)

局所IDと選択例。配布版は4×4セルごとの最多ID。

![PC1/2/3の空間表示。配布版は16中心ごとの平均。](FIG05_SPATIAL_PC.png)

PC1/2/3の空間表示。配布版は16中心ごとの平均。

## 統合契約・再現・判定

Integration Bridgeは窓とデータセットを明示した照会、選択と切替のコールバック、未確認の文脈をNULLに保つ手渡し契約を提供。公開版にraw APIはない。現在のViewerは自己完結・読み取り専用で、外部通信は行わない。

両版のDOM試験で窓・マスク・PCA・選択連動を確認し、公開投影への点ID、全次元行、重複部分窓、点別PC値の挿入を拒否した。別経路のブラウザ接続は制限により未検収。

PROVISIONAL、INDEPENDENT_REFERENCE_UNAVAILABLE、分類精度NOT_TESTED、正式採用HOLD。将来のWorkbench導入は別ゲート。READMEに配布版の再生成と、Mac閉域版を開いて点を選ぶ1手順を記載した。

## 保存と契約

- [Issue #87](https://github.com/wyan60/LIT/issues/87)
- [実装規程](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G27E_EMBEDDING_EXPLORER_MODULAR_LIT_INTEGRATION_SPEC_20270102.md)
