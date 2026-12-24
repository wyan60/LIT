# R07-L0 追加棚卸 v0.2：Phase3生成レイヤ（地価・ES計算成果）
2026-12-24｜**SOURCE_CATALOG_PASS / ORIGINAL_PRIVATE_GEODATA_NOT_REMATERIALIZED / VIEWER_NOT_IMPLEMENTED**

## 経緯
先行のGEE 12主題・3重ね合わせに限ったR07-L0初回監査に対し、研究責任者からPhase3で生成した地価等を含めるよう指摘。Master Catalog既存DATASET_REGISTERとA01 v0.8.0、A02、A03/A04/A07/A08、A05/A06、EV03の専門Run manifest、DM01結果カタログのSERIES_LOCATORを選択的に実読。**既存資産の二重計算は行っていない。**

## 発見・登録
追加の**15レイヤ／表示候補**を`PHASE3_LAYER_CANDIDATES.csv`に記録。GEE由来の元レイヤとは別の`Phase3 generated`グループに属する。
- 地価：藤沢市R8公式路線価原本（13,882）、A01統合道路セグメント（14,417）、10m最近傍道路価格代理サーフェイス（167,245セル）、参照道路距離・欠測/由来、地番図の比較。
- ES：A02地価評価、GH連続被覆面積、A03生産機能、A04環境機能、A07 PR05/06候補、A08 EN03/04候補、A05評価単位、A06ストック/フローのプロフィール。
- EV03の相関・トレードオフは**地図に重ねるGISレイヤではなく「ES相関・比較」モジュール**に置く関係図として分類。

## 実装設計
「地図レイヤ」は、(1)基底景観・地形/土地利用等、(2)重ね合わせのZ03/ROI/制度境界、(3)「地価・エコシステム評価」グループに分ける。価格サーフェイスや生産・環境GISを選択した場合でも**表示の切替は計算シナリオを変えない**。別シナリオは明示的な計算条件と状態で管理する。MapLibreで画素・vector/Raster/Tilesへ変換する前に各レイヤの入力SHA、CRS、NoData、数値の意味、プライバシー/利用許諾、解像度、適用年、科学的未承認を確認する。

**特に地価は税評価の路線価を利用した「代理値」であり、市場価格や実取引価格ではない。** 藤沢公式原本と画像OCRの価格候補を混同せず、R8価格の倍率/単位/再配布許諾・道路からの距離・欠測を必ず表示する。A07/A08はA05の旧スナップショットへ自動上書きしない。GH50/75は候補シナリオであり追加主題を勝手に正式分類扱いしない。

## 検証境界
GitHubの`DATASET_REGISTER.csv`、A01 v0.8.0 `RUN_MANIFEST.json`（原private ZIP SHA `2b75ef8fce624408651db9bbc41dad5c346b7df0d77c43eaf7b620cf3a202fdd`）、A02のfrozen_surface SHA `fc2344d8203600514b6849c6b51d2f02ca8ef713cdaa3eca9d9eb3ed1f8cc4de`、DM01 SERIES_LOCATORの具体的ZIP memberパスを読み取って既存アーカイブの所在を確認。ただし**この追加監査ではPrivate ZIPを再取得して各画素・ベクトルを新規検算していない**。ゆえに`SOURCE_CATALOG_PASS`と`VISUAL_ASSET_READY`は区別し、追加15候補の実ブラウザ表示はHOLD。

## 今後の工程
R07-L0bとして追加15候補の利用可能性・所在を統合Layer Registryに収録し、R07-L1は既存主題と境界の操作UIを先行実装。R07-L2以降、地価/ESのラスター・ベクトル変換は小工程を分けて出典/値/欠測の検収を行う。既存A01〜A08計算・Mac/Library・旧Releaseを変更しない。
