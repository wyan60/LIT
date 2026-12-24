# R07-P11 v0.1 — 任意領域描画と純幾何計算のViewer接続
2026-12-24 JST｜**Python実データ試験12/12 PASS・Node既存6スイートPASS・JS構文PASS・ローカルT1 API応答PASS。Mac GUI検収HOLD。**

## 既存資産と非破壊統合
R07-P8 Viewer v0.1.1 SHA256 `33028f45652c33012929fffc41e67398c69d90a31d65b3e26e282f260e84c634`、R07-P10計算コードSHA256 `0c2c99dc01bcdbbc5a992c264ca30aacd7d582a7d58585df387b8d7a684b82ff`、A02幾何原本 ZIP SHA256 `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9` を再利用。既存P8からViewerの `index.html`、`app.mjs`、`ev02_map_selection.mjs`、`gh75_polygon_panel.mjs` の4ファイルのみ変更し、新規 `roi_t1_panel.mjs` とローカルPython APIを追加。既存Private数値JSON・GH75幾何はバイト不変。元Viewer・P8・A02・A05・EV02・係数DBは変更しない。

## 操作
描画開始 → 地図クリックで3〜120頂点 → 領域確定 → 選択中GH50またはGH75で純幾何計算 → クリア。描画中はセル/EV02/GH75のクリック選択を一時停止。表示はROI面積・被覆・範囲外・交差ポリゴンID・景観型・交差面積・元面積比・内包/境界。指標値・原単位・科学承認は計算しない。

## ローカル専用サーバー
`start_r07_p11_t1.command` で `127.0.0.1:8789` にローカルサーバーを起動する。既存 `start_local_viewer.command`（静的HTTP）ではT1のPOSTは不可。ポート競合時 `LIT_T1_PORT=8898 ./start_r07_p11_t1.command`。Python `shapely/fiona/pyproj`が必要。POST `/api/t1` のHost/Origin・最大body・座標・頂点・ポリゴン有効性・最大面積・GH系列を検査。座標は127.0.0.1へ送信し、外部送信しない。スタンドアロンの厳密幾何計算に必要なA02元GeoPackageは**Private ZIP内のみ**に限定同梱する（重複保存は必要性と用途を明記）。

## 検証
- 実A02のGH50=7,255、GH75=7,264ポリゴンでPython unittest **12/12 PASS**。系列混合・幾何不正・座標NaN・頂点制限・決定性・面積保存・ES値不生成を確認。
- 別のローカル検証ポート（8898）でHTTP POST 200、GH75交差14件、`metric_values=null`。ローカルAPI応答を確認。これはMac実機GUI検収ではない。
- 旧ViewerのNode全6スイートとsrc全モジュール構文PASS。
- P8のPrivateデータ3件はbyte一致。成果ZIP SHA256 `c70f4d65f5fbb6a496958db9d14a9cbe7293a73fdada5115464d0ec2ecf772bb`、9,356,004 bytes。Private Library `/LIT_R07_Private/Prototypes/LIT-P3-R07-P11-001_v0.1_20261224_PRIVATE.zip`保存・再取得SHA一致、ZIP CRC・新Manifest内179個別ファイルSHA一致。旧P8 Manifestは歴史記録へ移動し、新Manifestが現行内容を表す。

## HOLD
P3/P5/P6/P8/P11のMac Viewer一括操作・描画検収、正式Viewer統合、任意領域のT2指標別ES計算、科学的承認・外部公開は保留。静的チェックを実GUI PASSとは扱わない。本工程はチャット内で同期実行、独立Work Agentではない。

![P11のローカル幾何計算構成](P11_FLOW.svg)
