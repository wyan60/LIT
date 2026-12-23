# R02 LIT-ES独立MapLibre Viewer試作 v0.1 — 技術報告
2026-12-23｜**静的コード・座標・地図データ受入PASS／MapLibre実ブラウザHOLD／研究責任者検収待ち**

## 1. 目的・設計境界
R01で受入した土地利用景観16区分（ES-M02-A02、GH50/GH75の**未承認診断二案**）を、LIT-AE（旧LIT 1）から独立したViewerとして実装。MapLibre GL JSを主地図とし、LIT-AE 07f1の表示用PNGと元10m分類値の分離、Z03、クリック、凡例、Inspector、ズーム・移動・全域復帰を参照した。既存のLIT-AE正式Releaseは無変更。

## 2. 実装済みソース（非公開パッケージ内）
- `index.html`・`style.css`：地図、GH50/GH75切替、16型凡例、Z03境界切替、不透明度、全域復帰、セルInspector、候補ステータス、レスポンシブ構成。
- `src/app.mjs`：`MapLibre GL JS 6.22.0`をピン止めしたランタイム参照。ES16表示PNGをImage Source、Z03格子境界をGeoJSON lineとして配置。MapLibreクリックからWGS84座標、元10m属性配列の選択値へ変換。選択セルのGeoJSON輪郭描画、GH50/75分類を並列表示、Z03区域コードとセル中心を表示。
- `src/grid.mjs`：固定EPSG:32654 / WGS84変換、`selectUtm` / `selectLngLat`、セル中心・輪郭。座標選択にはPNG色を使用しない。
- `data/z03_grid_boundary.geojson`：保存済A05のZ03 10m属性から新たにポリゴン化した**表示専用**区域境界（43パート、31有効Z03コード）。旧行政ポリゴンとの幾何一致を主張しない。
- `data/`：R01の元10mクラスbin、Z03 bin、表示PNG×2、16型辞書、契約、108固定セルなどを収録。データは診断限定。GH50/75選択によって別の正式分類への承認は行わない。
- `tests/test_grid.mjs`：UTM投影確認の11座標fixtureと1716格子サンプル。
- `tests/test_r02_data.mjs`：108地点の分類・Z03・クリック中心往復、Mask、16型、GH50 2121/GH75 1502、差619、Z03 geoJSON構造を照合。

## 3. 技術検証の実測
| 対象 | 結果 |
|---|---|
| Node座標変換 | **PASS**：11個のpyproj比較fixture、誤差25mm未満。 |
| 元格子選択 | **PASS**：1716セルのrow/col → 座標 → 元row/col復元。 |
| R01照合 | **PASS**：108サンプル（GH50/GH75/Z03）完全一致。 |
| 保存済ES16本体 | **PASS**：431×402、167245有効、16型、GH50 code160 2121、GH75 code160 1502、差619。 |
| Z03表示用GeoJSON | **PASS**：31有効区域を43ポリゴンパートへ変換、元Z03属性値を保持。 |
| JS構文 | **PASS**：`node --check`。 |
| ZIP構造/manifest | **PASS**：19構成ファイル、18データ・ソースファイルのSHA/サイズ記録、ZIP CRC合格。 |
| Private Library保存後回読 | **PASS**：379339 byte、SHA `f140775ae05a757c30afb0ca665e033a2eddd4dc64a8e1dcbc3cf3585683f61c`、原本とbyte一致、18 SHAレコード一致。 |
| MapLibre実描画・マウス操作 | **HOLD**：実行環境のChromiumでhttp/https/fileへの画面遷移が`ERR_BLOCKED_BY_ADMINISTRATOR`。MapLibre 6.22.0の配布コードもこの環境からダウンロード不能。 |
| 静的縮退表示（fallback）の実ブラウザ動作 | **HOLD**：コードは存在するが同じChromium管理制限でブラウザ動作未受入。 |
| 色・分類/地価/係数の科学的承認 | **HOLD**：全16型が`UNAPPROVED_16_CLASS`、パレットは`PROVISIONAL_DISPLAY_COLORS`。 |

## 4. 機能境界と注意
- これはLIT-AEコードの機能を参考にした**独立ES Viewer試作**であり、既存LIT-AEソース/Releaseを直接改造していない。LIT-AEの全操作を網羅済みとは言わない。
- MapLibreは利用者Mac側のネット接続でCDNの固定版`maplibre-gl@6.22.0`を取得する方式。初期版では実際のMapLibre bundle/ローカル依存を同梱していない。CDN不可の場合、独立のPNG表示画面へ切替。縮退表示ではズーム・移動がMapLibreと同一にならない。
- 既存ES A05の12指標27変種表示は**R03**が担当。今回のInspectorには分類/Z03/セル中心のみ。原単位・シナリオ編集はR05/R06。
- Z03の独立行政ポリゴンと中心帰属格子の差異は従前のまま保持。R02のZ03境界は格子由来の表示で、国勢調査の行政形状と完全一致するものではない。
- コード・分類属性は非公開のLibraryに保管。公開GitHubには専門方法・図版・エビデンス/結果のみ保存、R01の非公開GISとR02のバイナリをコピーしない。

## 5. 保存
- 非公開正式候補：Library `/LIT_R02_Private/LIT_ES_R02_Viewer_v0.1_PRIVATE.zip`
- ZIP 379339 bytes、SHA256 `f140775ae05a757c30afb0ca665e033a2eddd4dc64a8e1dcbc3cf3585683f61c`
- 旧Phase2正式Release不変。GitHubは本報告MD、図版入りHTML、SVG、受入手順・公開マニフェストの索引を保存。
- R02パッケージは**コード・データの静的技術候補**であり、実ブラウザ受入前の最終Viewerではない。

## 6. Mac実ブラウザ受入手順
1. Private Libraryまたは添付ZIPをMacの新しい独立ディレクトリへ取得し、展開。既存LIT-AEの`~/LIT/LIT_Phase2_v1.0/release`へ書き込まない。
2. `lit-es-viewer/index.html`がある場所で `python3 -m http.server 8766 --bind 127.0.0.1`。
3. Chromeで`http://127.0.0.1:8766/`を開く。`MapLibre GL JS 6.22.0・地図操作有効`と表示されることをまず確認（表示されない場合は縮退表示であり本受入はHOLD）。
4. 実地図表示、GH50/GH75切替、16型凡例、Z03境界ON/OFF、不透明度・移動・ズーム・全域復帰、セル選択枠、クリック地点vsセル中心・Z03/分類の照会、無効域、Consoleエラーを確認。
5. `node tests/test_grid.mjs` と `node tests/test_r02_data.mjs`を実行し、元格子テストを再確認。
6. 実際のブラウザスクリーンショット/ログを記録してから、R02を技術検収する。**R03への自動進行禁止**。

## 7. 資産根拠
- `specifications/LIT_Cross_Phase_Specification_v0.8.md`
- `reports/R01_ES16_Map_Delivery_v0.1/TECHNICAL_REPORT_JA.md`
- `wyan60/note/LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh`
- A02/A05既存RUN_MANIFEST、LIT Master Catalog
