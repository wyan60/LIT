# Phase3 残ゲート検収と歴代資産整理 — 2026-12-29
Run: LIT-P3-FINAL-AUDIT-20261229. 研究開発終了・RC8 immutable baseline維持。原本や分類・係数・評価・既存ZIPを変更しない。

## 実行済み
Google DriveからFreeze 24,227,258 bytesと独立RC8 12,694,304 bytesを実体取得。外SHA 7c0febea34e2cabc2d18033bb44d297c6ffd6568a6cca97fddcaac6eba0c422d、内SHA 097d6fc89b967e4a4558ff5d2ec1deb65d841fbd1ba2a8f2071f40b59e36fabc、CRC 15/350件 PASS、外側14件manifest PASS、入れ子RC8実バイト同一、RC8変更3件SHA・共起JSON SHA PASS。
G2はRC8の実JS/JSONを隔離Node模擬DOMで実行。Z03-8中10 12,400セル/57フロー、全域中10 167,245セル/109フロー、Z03-3空表示、33選択肢 PASS。AE→Workbenchトップ相対リンク実体PASS。実Chromiumは管理者によるlocalhostブロックで未検証。Mac実操作と同一としない。既往Mac GUI PASSはREUSE。
G1: Mac実原本・PUBLIC_G1_RECEIPT未アクセス、Driveの2正式DB名/receipt名完全一致検索0件、RC8内SQLiteなし、旧receipt physical_sqlite=HOLD。before/after SHA、quick_check、FK、Value→Rule→Observation→Source実レコード未検証。G1 ACCESS_HOLD。G2実Mac未観測操作ACCESS_HOLD。G4既往地図表示PASS再利用、選択回帰HOLD、35セルROI原因は別研究。G3全技術受入HOLD、開発終了判断は承認済み。科学的採用・公開・本番変更なし。

## 保持と整理
Freezeを保存正本、内包RC8を現行起動基準とする。Mac展開1系統。Phase1 GEE Beta/C11-C12、Phase2独立正式Release/operations、Phase3計算原本・正式DB・出典・Agent assetsは保持。RC1〜7/Preflight 8件のDriveメタデータSHAを既往記録に一致確認、合計99,456,715 bytes。RC5/RC6はIssueに記録されているがASSET/LOCATION行が欠落していたため追補。歴代版の新規全数実バイト監査は行わない。既存のLocal Inventoryを保持しv1.1追加（RC1/RC3/Preflight SHA追加、追加ルート、同名展開照合、別出力、隔離fixtureで同一RC8 ZIP2件検出PASS）。Mac実ファイル未アクセス、削除・移動・上書きゼロ、整理候補や容量節約量は未確定。既存起動スクリプトはZIP SHAを検証するが既存展開再検証なしのため、検収用は未変更の新規展開を前提とする。

## 完全報告と実行証拠
[Private audit ZIP](https://drive.google.com/file/d/1nrixvT_Y6n_BzTq_BRNhVsFy4yL5BJtO/view) SHA256 cd0d3b859680d64f43b7898065f19c52ce62cef66a4e8c97005e73d76da6d1c3, 337896 bytes, Drive実体再取得SHA一致・CRC PASS。9メンバーSHA manifest照合済。
[PDF](https://drive.google.com/file/d/1mVCC8SVvMpAiueWwm9axPCZToUiCKUra/view) / [図版HTML](https://drive.google.com/file/d/1Q-BTHB7xj4ZNUedTcfDmdPHVohI-zSqJ/view) / [MD](https://drive.google.com/file/d/1lfkwYAQbeo76HGL3R9zgL2phycVObbJE/view) / [実行JSON](https://drive.google.com/file/d/1L8VP_g3iuUZXpb-3oNz4u9rxhsbiSV_H/view) / [歴代資産CSV](https://drive.google.com/file/d/1ZrzCHo6p-MArc6OeW6wj638DlllQ14Wx/view) / [Mac棚卸しv1.1](https://drive.google.com/file/d/1KR2YX7ju_r9P9kZ64Hyp3kRbon0_c_5Z/view)。
