# LIT Phase3 Issue #65 — GUI微修正・統合起動画面試用 rc3
2026-12-28／G3正式凍結前の派生候補。Run ID `I65-UX-20261228-RC3`。

## 結果
研究責任者は予定されていたrc2検収項目をMac実機で「PASS」と報告。これはUSER_REPORTED_PASSで、macGPTによるPRIVATEレシートの実体回読と区別する。未承認の係数や旧Runを昇格させない。

|以前の指摘|rc3修正|区分|
|---|---|---|
|M02 Z03-7「打戻」の地名|既存Z03辞書 `z03_names.js` をM02の空辞書へ読取専用反映。原IDは不変。|表示のみ|
|M05 ES16番号のみ|`class_legend_DIAGNOSTIC.csv` の実名16件を番号横・ツールチップに表示。code160は「施設農業（候補）」と表示。|表示のみ|
|原単位管理 U01 と関係グラフ|36系列の日本語表示名を選択欄・表・グラフ・詳細に表示し、生IDは併記・Value/Rule/Runは不変。|表示のみ|
|M06 FAQ|既存6テンプレートに対応した質問と回答例・ボタンを追加し、同じルールベース出典付き回答を呼び出す。AI生成・科学的承認とは主張しない。|表示のみ|

## 統合起動画面の使用可否
**条件付きで利用可能／既定起動への切替はHOLD**。`viewer/launch/index.html` を任意の入口として新規追加。AE ViewerとES Viewerの選択リンクのみ。既存 `viewer/index.html` を変更せず、AE–ESの分類・計算を強制統合しない。既存設計の「2 Viewer＋共有Knowledge Core」の論理を尊重。
原初の起動画面モックそのものの正本同定は今回未完了なので、現デザインを「当初モックの忠実な再現」とは主張しない。研究責任者の画面レビュー後、採用/調整/不採用を決める。

## 版と差分
唯一の親はrc2の完全Private Viewer。rc2はG4 v0.3から派生しG1/G2を統合、原Z03と分類・A05・C9を無変更。
親zip SHA256 `f5fcdc32b8b66207686069e7db6ae29dee54503557022112e4d7b52a5308a8b5`、rc3 zip SHA256 `2a394fdae32264859913cbd114c6977572c210d0ebb3240d9b4d5b71dfc8602e`。親ファイル299件、変更4件、削除0。新規: launcherとUX runbook/テスト/manifest。全ZIP 327 entries、manifest 302件。

## 検収
実データ不変、正確な表示辞書・URL、Node構文を含む機械試験 **19/19 PASS**。元M02/M05/M06の埋込評価データは完全同一SHA。G4-A格子表示とC9読取コードもSHA不変。
ローカルHTTPのブラウザ配信は実行環境の接続拒否により検収できず（ENV_CONNECTION_REFUSED）。rc3 UIのMac GUIはHOLD。

## Mac最小確認
`cd viewer && bash START_LIT_VIEWER.sh`。① M02でZ03-7「打戻」、② M05でES16名称、③ 原単位管理で2系列切替と関係グラフの日本語ラベル、④ M06 FAQの質問選択・回答更新、⑤ `/index.html` を `/launch/index.html` に変えてAE/ES両リンクを確認。既存G1/G2再検収の全件繰返しは不要。

## 残る工程
G1/G2：研究責任者からrc2一括実機PASS報告、原本レシートの独立回読は保留。G4-A地図表示PASS。G4-B元AEのROI/UTM問題は独立研究HOLD（凍結非阻害）。rc3の新GUI部分と統合起動画面の採否判断を済ませた後、G3技術凍結を研究責任者が判断。科学的原単位採用、旧A05のRun ID認定、本番DB更新は行わない。
