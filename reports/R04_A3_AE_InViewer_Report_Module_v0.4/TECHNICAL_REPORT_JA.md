# R04-A3 v0.4：新タブの「レポートを作成」→「PDF印刷」
2026-12-23｜技術報告｜**STATIC_PASS / LIBRARY_READBACK_PASS / MAC_BROWSER_PRINT_PENDING**

## ユーザー要望と既存画面
LIT-AE地域カルテ右の「レポート」タブで独立したZ03レポートを開く。ユーザー提供の既存PDF（Z03=7 打戻、小分類10、3ページ）で概況・図・指標などが印刷可能な画面であることを確認した。**このPDFは今回作成したv0.4の試験結果ではない**。

## 実装変更
- R04-A3 v0.3を別版にコピーし、正式Phase2 Release・既存実働版は変更しない。
- 新タブの主ボタン「レポートを作成」を「PDF印刷」に変更。地区・AE階層はURLで継承し、レポートは初期表示時と地区変更時に自動生成。
- 正しいデータが読み込めるまで印刷ボタンを無効化。エラーの場合は印刷不可。
- ボタンの実操作により`window.print()`を実行。Chromeで**「PDFに保存」**を選択する方式。サーバーがPDFを直接生成・保存するものではない。
- 印刷時だけ6ファミリーの折り畳み表を展開し、**85指標すべて**を印刷対象とする。印刷後は元の開閉状態に復帰。
- A4縦の印刷CSS：設定/CSVサイドバーを非印刷、図・表・数値カードの改ページを抑制。
- 6種類のCSVの元データ・列順・ダウンロードコード、既存AE景観分類と保存JSONは不変。

## 実施済み検証
| 項目 | 判定 |
|---|---|
| PDF印刷ボタン・自動生成・読み込み成功ゲート | Node静的検査PASS |
| window.print、beforeprint/afterprintと全85指標展開 | Nodeソース検査PASS |
| A4印刷CSS・サイドバー非表示 | Nodeソース検査PASS |
| 右側レポートリンク→別タブでZ03/AE状態引継ぎ | Node回帰PASS |
| Z03 32地区×6CSV、85指標84,320行、NULL≠0 | Node回帰PASS |
| v0.3からの非変更ファイル | 53件byte一致 |
| ZIP CRC・58ファイル個別サイズ/SHA | PASS |
| Private Libraryへ保存後の完全バイト回読・SHA | PASS |
| **Mac Chrome印刷ボタン・PDF保存・A4全ページ表示** | **未検証・検収待ち** |

## パッケージ
`LIT-P3-R04-A3-001_v0.4_20261223_PRIVATE.zip`：3,491,983 bytes、SHA-256 `331981cf8d4d5e5868a16d4efb3d95c4d412ac43948bab6b90cf41eafeac08e6`。
Private Library：`/LIT_R04_Private/Accepted_Prototypes/`。内部58ファイル＋manifest。旧版を保全。

## Mac検収
新ZIPを旧版とは別に展開し、コード付き最上位フォルダで下記を実行。
```bash
node tests/test_pdf_print.mjs
node tests/test_carte_report.mjs
node tests/test_report.mjs
python3 -m http.server 8780 --bind 127.0.0.1 --directory LIT-AE
```
Chrome `http://127.0.0.1:8780/`。Z03地区を選択→右「レポート」→新タブにレポートが**自動表示**され、「PDF印刷」ボタンが有効になることを確認。クリックし「PDFに保存」を選んでPDF化、全6ファミリー85指標・位置図・景観構成・表の改ページ・残る6CSVを検証する。ポート使用中なら空きポートに変更。

## 留意点
これは**PDF印刷操作のUI追加**であり、F55の独立した自動PDF生成パイプラインの完成ではない。PDFに保存するブラウザ実操作・成果物の回読を待つ。R05へ進まない。
