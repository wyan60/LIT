# R06-12 独立TEST Viewer ブラウザ検収準備・合成回帰監査 v0.1

2026-12-24 JST｜**STATIC 9/9 PASS、模擬DOM 10/10 PASS、旧Controller 16/16 PASS、旧Bridge 19/19 PASS、実ブラウザHOLD**

## スコープとREUSE
研究責任者がR06-11の合成試験結果後に「はい、次へ行きましょう」と回答したため、**R06-11の合成Controller機能に限った技術ACCEPT**とし、R06-12のみ実施。Private Library正本ZIP `LIT-P3-R06-11-001_v0.1_20261224_PUBLIC.zip` を取得し、実体SHA256 `d35286f20007981b91187d22d73cabbf110d8350e15cf7a3277d31e8fa1540d0` を照合。既存Controller、Bridge、Adapter、合成fixture、独立Viewer HTMLはバイト不変でREUSEし、別版の静的監査・模擬DOM試験のみ追加。元のA05、GIS、係数SQLite、正式Viewerは変更なし。

## 技術試験結果
| 検証 | PASS | 注意 |
|---|---:|---|
| 旧R06-11 Controller Node | 16/16 | 凍結されたソースで再実行 |
| 旧R06-10 Bridge Node | 19/19 | 凍結されたソースで再実行 |
| 新規 `tests/test_app_dom.mjs` | 10/10 | **Node簡易DOMでのイベント試験。実ブラウザではない** |
| 新規 `audit_static.py` | 9/9 | HTML/JS参照・安全境界・実A05非同梱 |
| Node --check | 6/6 | ES Module構文のみ |

模擬DOMで独立`src/app.mjs`をそのまま読み込んでボタンのイベント処理を実行。係数2.60の架空結果、dependency表示、係数2.70や負数のHOLDと前回値抹消、2.60への復帰、クリア、HTML風入力の拒否を確認。実Python通信やHTTP接続はない。

## 初回失敗と再試験
静的監査初回は**8/9、1件FAIL**。旧Bridgeコードの「innerHTMLを使用しない」という**コメント文字列を禁止APIの使用と誤検出**していた。正規表現を実際のプロパティ代入の検出へ変更。既存JSは変更せず、再実行**9/9 PASS**。初回FAILログ`runs/STATIC_INITIAL_FAIL.log`と判断`runs/DECISIONS_R0612.md`を保存。

## 保全・実体
`LIT-P3-R06-12-001_v0.1_20261224_PUBLIC.zip`、**25,711 bytes**、SHA256 `4d12600acbcc8ae43800a86dd76068174acad6c20f9a0675d1c1ddd36e9cede1`。Private Library `/LIT_R05_Private/`保存後raw再取得して完全バイト一致、ZIP CRC、内部Manifest29ファイルのサイズ/SHA一致。既存R06-11・新規監査のソース、4種類の実行ログ、初回FAIL、入力・環境記録、原図SVG、MD・図版HTMLを収録。

## 検収境界
前工程のコンテナChromiumは管理者制限でページが開けなかったため、今回も**Chrome/Safari実画面操作や本物のDOM検証PASSとはしない**。必要時のみMacのブラウザ目視を別検収とする。原A05 ZIPは先行直接検証PASS、Mac原単位SQLiteの実体SHA・スキーマとA05最終行`value_id/rule_id/run_id`は引き続きHOLD。正式Viewerへの統合、実Python/API通信、科学的承認は未実施。

**R06-12_STATIC9_SIMULATED_DOM10_CONTROLLER16_BRIDGE19_PASS__REAL_BROWSER_A05_SQLITE_HOLD__DIRECTOR_GATE**。次工程へ自動進行しない。

![検証境界](BROWSER_GATE.svg)
