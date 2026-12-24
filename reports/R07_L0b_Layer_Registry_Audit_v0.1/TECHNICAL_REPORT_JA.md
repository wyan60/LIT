# R07-L0b 共通GISレイヤ台帳の統合・ネイティブ表示方式監査 v0.1
2026-12-24｜**CATALOG_METADATA_PASS / SOURCE_GEOMETRY_LICENSE_HOLD / R07-L1_NOT_STARTED**

## 概要
研究責任者の「Master Catalog更新して次へ」の指示に従い、既存GEE Explorer β v13で確認したレイヤ16項目（主題12＋重ね合わせ等4）と、LIT Phase3の地価・エコシステム評価生成レイヤ15候補を統合した**31候補の新レイヤ台帳**を作成した。

正本：`LIT_Master_Catalog/LAYER_REGISTER_v0.1.csv`（31行）。列は`layer_id,group,display_name_ja_candidate,geometry_type,native_render_type,source_crs,source_asset_id,original_or_archive_member,scientific_state,rights_or_availability_gate,current_disposition,r07_stage,provenance_level`。既存の`DATASET_REGISTER.csv`は書き換えず、各データセットの資産IDで関連付ける。内部レイヤIDは安定維持し、表示名は辞書管理の候補とする。

## 具体的なネイティブ形式
| 例 | 形式 | 出典・限定 |
|---|---|---|
| 藤沢市R8路線価（13,882線） | ベクトル LineString → GeoJSON/Vector tiles | 原本EPSG:30169。価格単位・再配布条件HOLD |
| A01統合道路価格セグメント（14,417） | ベクトル LineString | A01 `integrated_road_segments_v080_DIAGNOSTIC_PRIVATE.gpkg`。元CRSは実バイトで後検証 |
| A01最近傍道路地価代理面（167,245セル） | ラスタ・ラスタタイル | A01 `landprice_surface_10m_v080_DIAGNOSTIC_PRIVATE.tif`。実価格ではなく診断代理 |
| A02 GH50/GH75同質景観ポリゴン | ベクトル Polygon | `homogeneous_polygons_candidates_PRIVATE.gpkg`。閾値科学的未承認 |
| Z03/ROI境界 | ベクトル境界を優先 | AEとESの境界生成方式が異なる。統一前に幾何・元ID照合 |
| 景観分類・DEM・LST・ES機能格子 | ラスタ | 原解像度・NoData・単位・研究年次を維持 |

A05評価単位、A06地域プロフィール、EV03相関のような**表形式の成果は直ちに地図レイヤとはせず**、必要に応じて確認済みの評価単位IDへ結合する。相関は「ES相関・比較」モジュールに置く。

## 実施した照合
- GitHub Master Catalogの管理規程・ASSET/LOCATION/DATASET/OPEN_ISSUESを選択回読。
- 既存の`reports/R07_L0_Common_Map_Layer_Asset_Audit_v0.1/LAYER_SOURCE_AUDIT.csv`16件と`v0.2/PHASE3_LAYER_CANDIDATES.csv`15件からキーを保持したまま31レコード生成。
- DM01結果カタログ`SERIES_LOCATOR.csv`からA01/A02/A03/A04等の元ZIP内部パスを確認。表示用変換の実在を推定で補完していない。
- 新Registryは**公開できるメタ情報のみ**。非公開価格/GIS成果や個票をGitHubへ再配布せず、閲覧権限や科学的未承認を独立HOLD。
- 31件は**表示可能レイヤ31件**という意味ではない。実値・CRS・属性・配布権利・ブラウザ確認済みの状態とは明確に区別する。

## 残る小工程
**R07-L0b 残課題**：登録した元ZIPを個別に実バイト照合し、LineString/Polygon実geometry、attribute ID、正確なsource CRS、数値のNoData、ライセンスを確定する。今回それらを再取得・再ハッシュしたとは主張しない。
**R07-L1**：既存AE R04 v0.7とES R05-A2 v0.1のZ03境界・主題図・不透明度を、独立派生UIの同じ「地図レイヤ」折畳みパネルへ移植。最初は実体確認済みレイヤのみ有効化し、ES評価・AEカルテ・元ID/Runの不変をテスト。科学的審査と元Release更新は別ゲート。

## 判定
**REGISTRY_31_KEY_AND_SOURCE_CATALOG_PASS / PRIVATE_ORIGINALS_AND_LICENSE_HOLD**。今回のGitHub書込は名称辞書/レイヤ台帳・報告・工程台帳のみであり、元Viewer・GIS・計算値を変更していない。
