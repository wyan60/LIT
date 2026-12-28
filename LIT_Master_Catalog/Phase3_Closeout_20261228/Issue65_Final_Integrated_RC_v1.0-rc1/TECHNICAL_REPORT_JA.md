# LIT Phase3 Issue #65 — 最終統合Viewer v1.0-rc1 技術報告

2026-12-28｜技術版候補・正式凍結HOLD

## 1. 本工程の実物成果
「最後に正常動作した」G4 v0.3 Viewer（SHA256 af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b）を唯一の親として、新しい Private Viewer ZIP `LIT-P3-ISSUE65-FINAL-INTEGRATION_v1.0-rc1_20261228_PRIVATE.zip` を生成した。

## 2. 親版との差分
親版の既存304ファイルはすべてバイト不変。新たにRun2のG2検証結果、G1否定試験、検収状態、テストコード、G4図、Mac一括検収ガイド、SHA差分manifestなどを9ファイル追加。新ZIPは315ファイル、SHA256 d516c74c0465dd5b0b6a8838c7c0ba86cc47ecbad906df8cf1878059977cc796、ZIP CRC PASS。既存Viewer機能（M01～M06、AE/ES、C9、原単位管理、Knowledge Explorer、AEのZ03格子境界改善）は親版と同一コード。

## 3. 実施試験と受入状態
- 親304ファイル SHA一致: PASS（改変0）
- JS 4ファイル Node構文: PASS。Bash起動2ファイル構文: PASS。
- 新RCからG2データ契約19/19再実行: PASS。過去Run2のES9スイート・G1 fail-closed5/5結果を同梱（今回の再実行と混同しない）。
- G1: Mac Console `PASS_PHYSICAL_READONLY` はユーザー報告あり。実DBのValue/Rule/Observation/Sourceの実行レシート・内容照合はHOLD。
- G2: ユーザーMacでGUI7件中6件PASS。AE–ES橋のZ03-7引継ぎ・大5中10細15切替のみ未確認。v0.3同一版の全GUI機能を改めて認定したわけではない。
- G4-A: AEのZ03地図表示はユーザーMac PASS。G4-B元AE Z03/UTM/35セル差は研究HOLD、Phase3凍結非阻害。
- G3: 最終正式技術凍結は研究責任者未承認・HOLD。

## 4. 次の最小Mac実機確認
新ZIP展開後、`cd viewer && bash START_LIT_VIEWER.sh`。ES ViewerでZ03-7「打戻」を選択し左の「感度分析」→「LIT-AE × ES」を開く。表示がZ03-7でありAE大5/中10/細15を切替できるかのみ確認。C9の`kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json`について原本のSHA/FK/適用Rule/Sourceの実データを検証する。テスト結果をG3正式凍結の判断資料に集約。

## 5. 科学的・管理上の境界
旧A05の歴史的Value/Rule/RunやPhase2↔Phase3意味的JOIN、科学的原単位採用、正式DB上書き、AE分類改変はしない。PRIVATEデータをGitHubへ公開しない。Run2の技術監査を新機能実装や科学的承認と取り違えない。
