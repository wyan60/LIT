# R07-L0 共通地図レイヤ資産監査（2026-12-24）

**SOURCE_AUDIT_PASS / LIBRARY_BYTE_EQUAL_PASS / R07-L1_NOT_STARTED / REFERENCE_DATA_HOLD**

## 証拠の実体
GEE Explorer β v13 (`wyan60/note`、`LIT-P1-06b_Explorer_Beta_v13.js`、GitHub blob SHA `a6b72e3fc3ac39edf94fa6b30252b3a254a08811`)で、主題12種・Z03/修正箇所/Z01-Z03差のoverlay3種・opacity sliderを確認。前日保存済みLIT-AE `LIT-P3-R04-A3-001_v0.7_20261223_PRIVATE.zip`、LIT-ES `LIT-P3-R05-A2-001_v0.1_20261223_PRIVATE.zip`のZIPを実読み、CRC/データ/HTML/JSの存在を確認。

## 資産可用性
| レイヤ | AE ZIP | ES ZIP | R07-L1/L2の扱い |
|---|---|---|---|
| 主景観区分 | AE5/10/15画像3枚・基準10m属性 | ES16 GH50/75診断画像2枚・10m属性 | **REUSE**。両Viewerは独立体系 |
| Z03境界 | `zones.geojson`、`zoneToggle` | `z03_grid_boundary.geojson`、`z03line` | **REUSE**。描画形状の由来差を維持 |
| AE初期・GIS補正 | `OriginalFine15`と`GISFine15`列が元i32に存在 | 該当なし | **UPDATE_EXPORT_REQUIRED**。元列から表示用画像を派生 |
| 分類修正／Z01-Z03差 | AE元i32に該当列が存在 | 該当なし | **UPDATE_EXPORT_REQUIRED**。mask・凡例検証後に追加 |
| H27土地利用2015 | 現Viewer ZIPに表示画像なし | 同左。A03私有入力に原資料利用の証拠 | **HOLD_SOURCE_RETRIEVAL** |
| 標高・傾斜 | GEE参照アセットあり、Viewer同梱なし | 同左 | **HOLD_SOURCE_RETRIEVAL** |
| 夏冬相対LST100m | GEE参照アセットあり、Viewer同梱なし | 同左 | **HOLD_SOURCE_RETRIEVAL**。100m本来解像度保持 |
| 暫定農振・線引き | GEE参照アセットあり、Viewer同梱なし | 同左 | **HOLD_SOURCE_RETRIEVAL**。年次・制度と利用条件確認 |

AEの`metadata.json`はEPSG:32654、431×402、10m、167245有効セル、`fields`に`OriginalFine15`, `GISFine15`, `Z01_Z03_mismatch`, `Z03`を含む。ESの`map_contract.json`はGH50/GH75候補画像と`z03_utm54_u16.bin`、EPSG:3857表示用1073×1007を記録。**ラスターの可用性とライセンス/科学的採用は別**。現行Viewerを変更していない。

## 次の段階
**R07-L1**：両ViewerのZ03チェックを共通「地図レイヤ」折畳みへ移す。主題1枚選択・複数overlay・主題opacityを実装。最初は元画像とZ03だけを使い、地図とAEカルテ/ES評価のクリック、数値・分類・NULLの不変をMacで検収。**R07-L2**：土地利用・DEM・LST・制度層の原資料とSHA・利用条件を個別取得し、利用可能なものから表示画像を追加。GEE層12種すべてがローカルにあると仮定しない。

## 監査アーカイブ
`LIT-P6-MAP-LAYERS-001_v0.2_20261224_PUBLIC.zip`（**10,488 bytes**、SHA256 `719c9e0afb0867a6924eafc4c618a3efb7ddac4a69f0d7c20602b1540990e608`）に16行の`LAYER_SOURCE_AUDIT.csv`、保存元ZIPのSHAと静的チェックを含む`VALIDATION.json`、再現用マニフェスト、Markdown、図版HTML、SVGを収録。Private Library `/LIT_R07_Private/`へ保存し、再取得後完全バイト一致を検証。PrivateのViewer本体・個票・GIS原資料を公開用ZIPへ複製していない。

**現行R04-A3 v0.7、R05-A2 v0.1、Phase2 Release、K19/A05評価は無変更。今回の作業はR07-L0のみ実行。**
