# G3第三増分 v0.3 GH75ポリゴン選択ブリッジ — 技術報告
2026-12-25 / Private prototype / G3 IN PROGRESS

## 実装
凍結済み基本設計v1.0に基づき、研究責任者Mac GUI検収済みG3 v0.2から非破壊派生。既存MapLibreのGH75ポリゴン選択が成功した時、IDのみを`lit:gh75PolygonSelection`イベントで通知。既存`g3_map_bridge.js`経由で同一originの`GH75_POLYGON_SELECTED`を親シェルに渡す。親が選択IDを保持し、M03を開いた際に既存ID一覧を確認して`mode=poly`、比較対象A`pa`を更新する。比較対象B`pb`は維持。共通Z03の明示変更では古いGH75選択をクリアし、旧Z03連動を維持する。

GH75は**参考主題図・診断系列**であり、GH50基準の科学的承認を変更しない。M03の独立原本HTML・埋め込み数値、M01/M02/M04/M05/M06、GIS、A05、係数、計算Runはバイト不変。GH75評価値を他モジュールへ流用しない。

## 技術検証
入力v0.2 ZIP CRC・219ファイルManifest照合PASS。親成果から変更した既存ファイルは`index.html`、`shell.js`、`base/lit-es-viewer/g3_map_bridge.js`、`base/lit-es-viewer/src/gh75_polygon_panel.mjs`と報告MD/HTML。Node JavaScript構文PASS、新ZIP CRC/221ファイルSHA PASS。生成ZIPをPrivate Libraryへ保存・再取得してbyte一致。

Private ZIP: `LIT-ES-G3-INTEGRATION-001_v0.3_20261225_PRIVATE.zip`、10,145,003 bytes、SHA-256: `bde2f76e3bf6830eb37a2da6b094d96aafdeb896613694ce4177eadc655221e0`。所在: `/LIT_R07_Private/Integrated_Viewer_G3/`。

## 保留
Mac Chrome GH75クリック→M03比較A反映のGUI検収、G3全体、G2科学監査、G4全6モジュール一括GUI、G5正式昇格はHOLD。GH75クリックするにはGH75ポリゴン主題図または表示レイヤの有効化が必要。地図とM03はタブ切替であり同時表示ではない。

![GH75ブリッジ概念図](G3_GH75_BRIDGE.svg)
