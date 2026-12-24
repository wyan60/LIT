# R06-11 独立Viewerでの合成表示結合検証 v0.1
2026-12-24 JST｜**Node controller 16/16 PASS／既存bridge 19/19 PASS／ブラウザ実操作HOLD／研究責任者ゲート**

## 目的と実装範囲
研究責任者はR06-10の合成表示ブリッジ試験を確認後「はい、次へ行きましょう」と指示。R06-10を**合成表示層に限定して技術ACCEPT**と扱い、R06-11では**正式Viewerに組み込まない独立TEST画面**を実装した。元の実A05評価、GIS、係数SQLite、検収済みR06-3 PRIVATE Viewerは変更しない。

## 既存資産の実体照合とREUSE
Private LibraryからR06-10 PUBLIC ZIPの実体を取得し SHA256 `aa784ee99e9c23da83eaf83b1a3282e817a81e16ed8c6286a1be71476fbbc657` 一致。R06-3 PRIVATE Viewer ZIP（6,777,736bytes）は SHA256 `4124b7849562e10d2ad6bd308409d1b54034bfbc27e3a802190d6d5a43ce826c` 一致。Private ViewerのGIS・評価payloadは本成果へ同梱しない。

R06-10の`viewer_adapter.mjs`、`src/display_bridge.mjs`、合成`SCENARIO_PREVIEW.json`および`DEPENDENCY_PREVIEW.json`をバイト不変REUSE。新しい`src/viewer_controller.mjs`・`src/app.mjs`・`index.html`を別版として追加。

## 表示・操作契約
- 独立ページのシナリオ表示と依存グラフ表示、クリア操作を実装。
- 固定合成応答は**変更係数2.60のみ**の結果であり、入力値が2.60以外のときはHOLDにして前回の表示値も消去。恣意的な係数に対して計算したようには表示しない。
- 合成シナリオ: 2380→2600、差+220。依存プレビュー: A/AB/TOTAL再計算、B/C再利用。
- 不正な応答型、偽の科学的承認、実データ許可の自己申告、負値等はHOLD。DOMへは既存R06-10の`textContent`を利用。
- **Python APIとの通信・HTTP backend・正式Viewer接続・Run保存・実A05再計算は行っていない**。

## 技術試験
| テスト | 結果 |
|---|---|
| 新規Controller Node単体 | **16/16 PASS** |
| R06-10既存Bridge Node回帰 | **19/19 PASS** |
| 元ZIP2本のSHA256 | **2/2一致** |
| 成果ZIP CRC・Manifest個別SHA | **19件CRC／18件SHA・サイズPASS** |
| Private Library再取得 | **完全バイト一致** |
| Chromium画面遷移 | **ERR_BLOCKED_BY_ADMINISTRATOR、実ブラウザHOLD** |

ローカルContainerのPlaywright/Chromiumでは管理者によりページ遷移がブロックされたため、**Mac Chromeの目視検収やブラウザ操作PASSは主張しない**。

## 成果保存
`LIT-P3-R06-11-001_v0.1_20261224_PUBLIC.zip`、**17,719 bytes**、SHA-256 `d35286f20007981b91187d22d73cabbf110d8350e15cf7a3277d31e8fa1540d0`。Private Library `/LIT_R05_Private/`に正式保存し、raw別フォルダに再取得してbyte一致。収録：独立`index.html`、Controller/App JS、既存ブリッジとadapter、固定合成JSON、Node新旧テスト・Runログ、INPUT/ENV manifest、MD/図版HTML・原図SVG、PACKAGE_MANIFEST、判断記録。

## HOLD・ゲート
Mac元係数SQLiteの実体SHA/schemaとA05最終27結果行`value_id/rule_id/run_id`系譜、正式Viewer・Python通信統合、実ブラウザ操作、科学的係数承認・公開許諾は未検証。R06-11の合成機能の独立試験だけPASSとして提出する。**研究責任者のACCEPTがあるまで次工程は実行しない**。

**R06-11_SYNTHETIC_STANDALONE_CONTROLLER_16_AND_BRIDGE_19_PASS__BROWSER_REAL_DATA_HOLD__DIRECTOR_GATE**。

![独立合成Viewerの接続概念](INTEGRATION_FLOW.svg)
