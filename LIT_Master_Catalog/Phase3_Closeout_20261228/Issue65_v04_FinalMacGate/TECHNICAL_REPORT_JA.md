# Issue65 v0.4 — 差分検収・最終Macパケット
2026-12-28｜Run LIT-P3-ISSUE65-V04-20261228｜18:05–18:17 JST（技術試験18:12、保存検収18:16）｜RC・未凍結

## 新規実行
Driveからv0.3実ZIP 12378122 bytes、SHA af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b、304 entries CRC PASS。前回即時実行の構文・同期試験は再利用。実データを用いた隔離DOM検査で2件再現：ES16構成を12行へ切り詰め、14地域計48行欠落（Z03-7 12/16）；全域選択時URLに直前地域残留。v0.4で修正、12/14→14/14 PASS。AE/ES 32地域、167245セル、GH50 512行・評価864行（NULL301・NOT_APPROVED864・旧A05来歴UNVERIFIED864）原同梱データ一致。打戻23561セル・235.61ha・AE5/10/15・ES16・27系列/NULL1、Z03-3空・27NULL。
親304ファイル中301同一・3変更（bridge.js、START_LIT_VIEWER.sh、diagnostics/G1_G2_G4_MAC_GATE.sh）・1追加（verify_mac_c9.py）・削除0。別途報告と新manifest追加。M01〜M06、AE/ES全mapデータ、C9 adapter、bridge manifest SHA不変。

## G1 / G2 / G4 / G3
D1c既往ユーザーMac Console受入（2原本、SHA前後・既往SHA一致、quick_check ok、FK0、WAL/SHMなし）再利用。Drive原本名検索0、Libraryタイトル検索0、実行環境HOME/LITなし・RCにSQLiteなし。原本不存在とはしない。G1はACCESS_HOLD、C9実レコード確認未実施。追加Mac補助検査は実Value.rule_id＋coefficient_idとObservation/Artifact/Sourceの完全内部チェーンおよびsnapshotの実ID/値/辺を照合、列や関係欠落はHOLD。fixture 9/9 PASS、合成≠正式原本。隔離起動で原本欠落HOLD、snapshotなし、PUBLICレシート生成、HTTP 11/11 200。Chromium localhost ERR_BLOCKED_BY_ADMINISTRATOR、実GUI未実施。G2実GUI HOLD、G4-A既往ユーザー地図PASS継承・選択/カルテ/空地域HOLD、G4-B未解明独立研究HOLD・非阻害。G3正式凍結HOLD。科学採用・正式DB変更・外部公開なし。

## 保存と再現
[Private v0.4 ZIP](https://drive.google.com/file/d/1HQBPQKsyTO9dJFM-9_QOW92Vx0kIDQ4C/view) 14567360 bytes SHA256 7cb3b058aa2ce7b0b285847e73acc93617fdf4872be4707847d0dc5fe008800a。ZIP328 entries、manifest327/327、Drive取得後SHA/CRC再照合PASS。[図版PDF3頁](https://drive.google.com/file/d/15JF2eetf9NzHIZ8aovfW3crfP04DmTaK/view)、[図版内包HTML](https://drive.google.com/file/d/1y9xXsqhu-mIW0FG8P_yrhZxxGKNQFvE5/view)、[MD](https://drive.google.com/file/d/1-Y767h9hPRC1Bmpcvod3ILEzznIHinwC/view)、[Mac手順](https://drive.google.com/file/d/1kHf6Kz8pIPo8ueO9zZxQYqN95_MRmkdR/view)。5ファイル再取得SHA一致。PDF3頁ローカル描画確認済み、DriveプレビューUIは未確認。完全コード/CSV/ログはPrivate ZIP Issue65_v04_report/、viewer/diagnostics/、PACKAGE_MANIFEST_V04.json。旧資料保持。

Macは新ZIP別フォルダ展開後 viewer で `bash diagnostics/G1_G2_G4_MAC_GATE.sh` を1回。PUBLIC_G1_RECEIPT.jsonのみ共有可能。PRIVATE原本/ID/snapshotはMac側保持。G2/G4-Aの残る操作を同一起動で確認。正式凍結は別承認。
