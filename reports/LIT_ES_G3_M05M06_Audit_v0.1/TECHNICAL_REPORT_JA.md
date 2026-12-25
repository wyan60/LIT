# G3 M05・M06 増分検証 v0.1（2026-12-25）
**Node実コード契約試験 15/15 PASS / Mac GUI未検収 / G3全体HOLD**

## 対象・方法
Private Libraryにある凍結済みG3 v0.6 ZIP（SHA256 `46e58ff9d60a7c2c3b4935414ebdbc687489156a2577d6d0fb992b26af302555`）を直接取得・ZIP CRC検証。M05/M06 HTMLの実JavaScriptを抽出しNode VM上で関数を実行。Browser Download/DOMは試験用スタブで代替した。**ブラウザ表示・Mac Chromeでのダウンロード検収ではない**。Chromiumのlocalhost/file URIは環境制限で遮断されたためブラウザ自動試験は未実施。

## 確認内容
- M05：全域＋Z03 32地域、27評価変種、全域・Z03-7のCSVとHTML生成関数を実行。CSVはヘッダ・面積・27評価変種・M04保留行の30行。元status、全データ行NOT_APPROVED、NaN非混入、HTML A〜G区分を確認。
- M06：全域＋32地域・27評価変種、元A05参照情報と科学的未承認の表示、地域変更の反映、回答不能な質問に対する保留を確認。ライブLLM・Knowledge Core検索ではない。
- Node契約試験は15/15 PASS。v0.6の元Viewer・GIS・A05・係数・原単位は無変更。

## Mac検収待ち
1. 共通Z03をZ03-7 打戻にし、M05/M06に地域選択が伝わること。
2. M05でHTML/CSVを保存・開き直し、7区分・27変種・元status・NOT_APPROVEDの保持を確認。
3. M06「出典と承認状態」で根拠IDと未承認を確認。
4. M06に対象外質問を入力し「回答できない」を明示すること。

**G3全体/G2科学監査/G4六モジュール一括GUI/G5正式昇格はHOLD。M04は研究責任者指示により最後に実施。**

## 保存
`LIT-ES-G3-M05M06-AUDIT-001_v0.1_20261225_PUBLIC.zip` 5,025 bytes、SHA256 `3344ef88620450013dc34b14704c35775596f5082e7ef32116a27dba2495a54d`。Private Library `/LIT_R07_Private/G3_Validation/` に保存、再取得bytes一致、ManifestとZIP CRC PASS。Private評価値は公開しない。

![検証構成](VALIDATION_OVERVIEW.svg)
