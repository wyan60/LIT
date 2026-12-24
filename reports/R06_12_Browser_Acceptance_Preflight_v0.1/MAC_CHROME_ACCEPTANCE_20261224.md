# R06-12 Mac Chrome 独立TEST Viewer 操作検収（2026-12-24 JST）

## 判定
**限定PASS／研究責任者ACCEPT**。対象はR06-12の独立HTML合成表示・拒否・クリア操作のみ。正式Viewer、Python実通信、実A05計算、係数SQLite、科学的承認を含まない。

## 研究責任者提供の実機エビデンス
MacBookPro14 Chromeで `LIT-P3-R06-12-001_v0.1_20261224_PUBLIC/index.html` を開き、以下の順に操作検収した。

| 操作 | 実機での観察 | 判定 |
|---|---|---|
| `file://`で直接開く | 初期HTMLは描画されるが「検証済み合成応答を表示」は無反応 | **環境制約の発見**。file URLでのES Modules読み込みが要因と推定。ログ/consoleによる確定診断ではない |
| `python3 -m http.server 8791 --bind 127.0.0.1` で独立フォルダを配信 | `http://127.0.0.1:8791/` のMac Chromeに画面表示 | PASS |
| 係数 `2.60`・合成シナリオAの応答表示 | 画面に `SYNTHETIC PASS (not real computation)`、`baseline: 2380.00`、`updated: 2600.0`、`delta: 220.00`、`unit: t-CO2/year` | PASS。研究責任者のスクリーンショットで確認 |
| 係数を `2.70` に変えて同じボタンを押す | `HOLD \| REJECTED RESPONSE — no values displayed` と研究責任者が報告 | PASS。2.70への変更操作は研究責任者の申告に基づく |
| 「表示クリア」で初期状態に戻す | 研究責任者「はい、pass」によりクリア・IDLE復帰を受領 | **ユーザー申告に基づくPASS**。クリア後の追加スクリーンショットは未提出 |

## 証拠と境界
- スクリーンショット：初期`file://`画面と、`http://127.0.0.1:8791/`における合成応答表示の2画面。画像はこのチャット内でユーザー提供。GitHubへ画像を無断転載しない。
- `file://`の無反応から、HTTPによるES Modules配信を正式な**TEST専用起動手順**とする。ただし失敗原因はConsole等で直接確定していない。
- 元R06-12のNode Controller16/16、Bridge19/19、模擬DOM10/10、静的9/9、構文6/6は従前の別証拠。実機操作の確認と混同しない。
- 実A05 ZIPのSHA/CRC/内部Manifestは先行段階でPASS。Mac元係数SQLiteの直接SHA/schema・A05最終結果の`value_id/rule_id/run_id`、Python APIとのリアルタイム通信、正式Viewer改修、科学的承認は引き続き**HOLD**。
- TEST Viewerのみの限定ACCEPTとしてR06-12を終了し、**次工程へ自動着手しない**。

最終状態：`R06_12_MAC_CHROME_SYNTHETIC_DISPLAY_HOLD_CLEAR_DIRECTOR_ACCEPTED__REAL_A05_SQLITE_FORMAL_VIEWER_HOLD`。
