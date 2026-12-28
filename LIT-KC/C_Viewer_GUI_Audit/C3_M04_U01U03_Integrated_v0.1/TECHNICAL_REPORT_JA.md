# LIT Phase3 Bundle B — M04同期の限定修正とU01〜U03独立試作
2026-12-28 | status: **TECHNICAL-DERIVED-PASS / BROWSER-GUI-HOLD / FORMAL-RELEASE-NO-GO**

## 対象と結果
既存rc7版（Private Library親ZIP SHA256 `47e7ff065def6fb8bece736cc6a2f9af8585f55bca07bbb0f64c74f0e26d702d`）を読み取り、既存M04の共通評価群とモジュール内ES系列の状態同期を限定修正。親rc7、M01〜M06の評価データ、A05、係数、Knowledge Coreは変更していない。独立したU01/U02/U03ブラウザ試作には既存D1gの36系列公開証拠だけを埋め込み、正式DBと接続しない。

## M04の確認事項
- 親shell.jsのM04同期は共通評価群（EC/PR/EN）→代表系列（EC01_mean/PR01_Forest2024/EN01）への片方向更新。一方、M04.html内でES選択や3候補ボタンを操作しても共通評価群に通知する処理がなかった。**このため、表示系列と共通評価群の状態が食い違う経路が存在する。**
- 派生版はM04内ES変更を同一originのpostMessageで通知し、親shellは正しいiframe/source/6系列許可リストを検証して共通評価群を更新。共通groupのchangeを再発火しないため、M04個別系列を上書きしない。全評価群時の表示文言も修正。
- ただし、過去に報告された「ES評価ボタンとM04表示結果の不一致」が**これだけで完全に解消するとは未検証**。M02の評価計算とM04のZ03相関は独立の処理なので、同一数値の期待は適切か別途研究責任者GUI上で確認する。

## M04試験
- 親ZIPをLibraryから直接取得し登録SHA256一致（今回直接計算）。
- 派生ZIP SHA256 `88bbf0a4a9c7b73c59da9842ca6ce7bad7b2a86067484f07aa998ce16709a70c`、10,689,743 bytes、Manifest 260 memberのSHA/size一致、CRC PASS、改変対象JSおよびM04 inline JavaScript構文PASS。
- Node VMの隔離メッセージ挙動テスト6/6 PASS：origin不一致拒否、source不一致拒否、6系列allowlist、PR同期、EC同期、他モジュールへの無効化。
- Private Library `/LIT_R07_Private/Integrated_Viewer_G3/LIT-KC-C3-M04-SYNC_v0.1_20261228_PRIVATE.zip`へ新規保存し、取得後の実バイトSHA256一致。Private原本をGitHub公開しない。**Mac GUI未検収**。

## U01〜U03
- [自己完結HTML](../../Coefficient_Management_Design_v1.0/U01_U03_Readonly_Integrated_v0.1/index.html)を新規作成。U01一覧・系列検索・根拠レベル選択、U02詳細、U03既往計算来歴を1画面にまとめた。正式Value/Rule/RunやPhase2辞書との結合を発明しない。
- 36系列、12指標、全件NOT_APPROVED、Phase2 binding NOT_VERIFIED。GitHubへ実保存、再取得したHTMLの11/11静的条件PASS。Webブラウザ操作検収は未実施。
- JSON原本：`D1g_Code_Input_v0.1/D1G_36_CODE_EVIDENCE_VS_CONTEXT.csv` git blob SHA-1 `fc9d78dea7b742f2858c7c25fac9b2244fb908bc`。

## 未完了・次の最小ゲート
1. M04の実機画面での「共通評価群→系列」「内側選択→共通群」「3解釈候補」「M02との違い」の4項目だけを確認。問題がなければ本修正はC3派生候補として維持し、rc7正式マージは研究責任者の別判断。
2. U01〜U03画面は表示・検索・キーボード操作のGUI検収を行う。正式のU02係数値・実行Run詳細は原本系譜確認後のみ。
3. Google Driveへの追加保存、HTML/PDF、Master Catalog登録・回読は別ゲート。科学的採用・原本変更・本番リリースはSTOP。

## 計算原則
K3-05 NDVI/PC2/PC5/PC10をEN01炭素の算式に加えない。既存NULL/未承認・旧A05 Value/Rule/RunのHOLDを保持する。
