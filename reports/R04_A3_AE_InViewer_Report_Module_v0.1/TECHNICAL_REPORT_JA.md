# R04-A3：LIT-AE内「レポート・出力」モジュール統合 v0.1

2026-12-23｜**SOURCE_AND_DATA_STATIC_PASS / PRIVATE_LIBRARY_READBACK_PASS / MAC_BROWSER_PENDING**

## 1. 目的と変更境界
ユーザー判断：Z03レポート・出力を別ブラウザページへの単独リンクではなく、LIT-AEの既存モジュールの一つとして統合する。**LIT-AE正式Release630ファイルおよび実働保存版v0.3を変更しない**。既存R04-A2は別版の原本として保全し、report CSV/85指標の計算・データは再利用。

## 2. 実装
- LIT-AE同一HTMLのヘッダーに「地図・景観探索」と「レポート・出力」の2モジュールボタンを追加。モジュール切替で地図画面とレポート画面を切替、iframe・外部アプリを使わない。
- 選択したZ03地区（regionSelectのZ03_ID）とAE大5/小10/細15の現行ラジオ選択を、地図→レポート切替時に引継ぐ。全域/任意領域をZ03と誤認しない。
- レポート表示はR04-A2の既存 `report.mjs` を再利用し、root相対のデータ参照を同一画面用に調整。6種CSV・85指標のデータ処理を変更しない。
- report CSSは `#ae-report-module` 以下へスコープして地図・カルテのCSSを上書きしない。既存HTMLのID重複なし。
- URLハッシュ `#report`/`#map` による通常のブラウザ戻る・進む、地図への復帰時resizeイベントを追加。ブラウザでの実操作は未検収。
- 旧別ページ `/report/` は `standalone.mjs` を使って**元R04-A2機能を保持**（比較と互換のため）。派生版の表紙リンクだけを変更。
- Z03レポートの選択地区別景観マスク詳細図は従前どおり不足。表示は既存の位置図と全域景観参考図。PDFは別途F55 HOLD。

## 3. 技術・数値検証
| 試験 | 判定 |
|---|---|
| R04-A2からの既存ファイル継承 | **48ファイル byte一致** |
| 同一画面二モジュール・選択条件引継ぎ・hash routing | Node静的検査PASS |
| Report CSSスコープとHTMLの重複ID | PASS |
| report.mjs・module-nav.mjs・standalone.mjs JS構文 | PASS |
| 既存Z03 32地区×6系列および84,320指標 | R04-A2テスト全PASS |
| CSV BOM・カンマ/改行/引用符・NULLとゼロ区別 | Node PASS |
| ZIP CRCと57ファイル個別SHA・サイズ | PASS（ZIP58エントリ） |
| Libraryへアップロード後の原バイト再読 | **PASS** |
| Mac Chrome画面切替・Z03選択引継ぎ・戻る/進む・6CSV実保存 | **未検収** |
| Phase2正式Releaseの今回の実Mac再検証 | **未実施（別原本を不変のまま保持）** |

## 4. 資産保存
`LIT-P3-R04-A3-001_v0.1_20261223_PRIVATE.zip`、3,446,166 bytes、SHA-256 **`d49611e145ecaf803eb2f00cac7157d9a79928446be2cb92d701cb2ae4851a0c`**。
Private Library `/LIT_R04_Private/Accepted_Prototypes/`へ保存し、再取得ZIPが完全バイト一致、CRC・manifest内部57件すべてPASS。ZIP内にREADME、テスト、VALIDATION.json、PACKAGE_MANIFEST.json、派生LIT-AE一式を収録。原本系を上書きしない。

## 5. Mac実ブラウザ検収（次の工程内で停止）
1. ZIPを別の新規フォルダに展開し、コード付き最上位ディレクトリで `node tests/test_module.mjs` と `node tests/test_report.mjs` を実行。
2. そのフォルダから `python3 -m http.server 8777 --bind 127.0.0.1 --directory LIT-AE` を実行（8777が使用中なら未使用ポート）。
3. Chromeのアドレス欄に `http://127.0.0.1:8777/` を直接入力。上部2モジュールの切替を確認。地図でZ03-7・AE細15を選んでから「レポート・出力」を押し、Z03 7・細15の引継ぎを確認。
4. Z03レポート、構成、構造、85指標を確認。CSV6種類を実際に保存して列・ファイル名・行数を照合。Z03=3の無効域と欠測表示を確認。
5. 地図へ戻りMapLibreの地図・カルテが再表示され、ブラウザ戻る・進むが使えることを確認。スクリーンショットと実CSVを検収証拠として残す。
6. **R04-A3の実ブラウザ検収までR05へ進めない。** 科学的妥当性・PDFは別ゲート。

## 6. 判定
**R04-A3 STATIC_PASS / LIBRARY_READBACK_PASS / MAC_BROWSER_HOLD / DIRECTOR_GATE**。外部独立Agentは起動しておらず、このチャットで実装・Node検査・原バイト保全を実行した。各工程は研究責任者の検収で停止する。
