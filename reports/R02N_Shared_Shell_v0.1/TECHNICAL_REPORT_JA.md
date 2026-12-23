# R02N 共通LITシェル＋独立Viewer切替 実装・検証報告 v0.1

2026-12-23｜**SOURCE_STATIC_AND_HTTP_PASS / MAC_BROWSER_NAVIGATION_HOLD / RESEARCH_DIRECTOR_GATE**

## 1. 研究責任者が確定した構成
- **LIT**：軽量共通入口・ナビゲーション。
- **LIT-AE**：旧LIT 1、GeoFM/AE景観15区分の既存Phase2 Local Research Edition。**正式Releaseは不変**。既存の起動済みHTTP URLへ通常リンクで遷移する。
- **LIT-ES**：土地利用景観16区分（GH50/GH75未承認診断）を用いた独立Viewer。R02 v0.2.1のソースを新しいR02N専用パッケージ内に別コピーして使用。
- AE15とES16の分類コード・選択状態・係数・シナリオを自動変換/同期しない。iframeや統合Canvas・共通巨大SPAを導入しない。
- 第1段階は**同じブラウザの通常URL遷移**。LIT-ES画面には「LIT ›」入口リンクを追加。LIT-AEは原本変更を避けるため同リンクを注入せず、ブラウザ「戻る」で入口に戻る。将来共通ヘッダを両Viewerへ付ける可能性は別受入。

## 2. 出力
**Private Library正本**
- `/LIT_R02N_Private/LIT_R02N_Shared_Shell_v0.1_PRIVATE.zip`
- 390,922 bytes、SHA-256 `23d3157c28874f2183c2262a27f0ee927cc7d6aa43b6de9daf6e1de0a6d1669c`。
- Libraryアップロード後、同じ原バイトを再取得し `cmp`でbyte一致、両SHA一致。ZIP CRC全件PASS、`R02N_PACKAGE_MANIFEST.json`の28ファイルについてサイズ・SHA完全一致。
- `lit-shell/index.html`、`shell.css`、`shell.mjs`：共通入口。Viewerごとの説明と独立遷移リンク。
- `lit-shell/config.json`：初期値`ae.url=http://127.0.0.1:8765/`、`es.url=./lit-es-viewer/`、個別分類名と版。**AE起動先は仮の既定値であり、利用者環境の実URLと照合して調整する**。
- `lit-shell/lit-es-viewer/`：R02 v0.2.1試作を別コピーで保持し、表示名と「LIT共通入口へ戻る」リンクのみ追加。原本R02、Phase2 Release、ES-A02/A05原本は変更しない。
- `lit-shell/verify_vendor.py`：既存で動作確認済みMapLibre6.22.0のvendorファイル3件をコピーした際、`RUNTIME_SHA256.json`とサイズ・SHAで一致するか検査。
- `lit-shell/tests/test_shell.mjs`：分類体系を取り違えないリンク設定、ES戻り先URL、設定の静的構造を検証。

**注意**：ZIPにMapLibre本体のmjs/worker/CSSは同梱していない。Macで既存R02のvendorをSHA検証付きでコピーするか、別コピーのインストーラで`npm pack maplibre-gl@6.22.0`を一度実行する。**完全オフライン配布版とはまだ呼ばない**。

## 3. 実施した試験と限界

| 対象 | 検査結果 |
|---|---|
| `node tests/test_shell.mjs` | PASS：AE/ESリンク設定、ES→入口、通常URL、iframeなし |
| R02元Grid座標11fixture / 1716格子 | PASS |
| R02 GH50/GH75・Z03 108固定サンプル | PASS：有効167245、GH50施設農業2121、GH75 1502、差619 |
| shell/ESのES Modules構文 | PASS：`node --check` |
| HTTPの7ページ・資産URL応答 | PASS：共通入口、config、JS、ES入口、ES JS、地図契約、画像の7件全て200 |
| ZIP CRC・28構成ファイルSHA | PASS |
| Private Library保存後のバイト一致 | PASS |
| **MacでのLIT-AE接続とブラウザ戻る/進む/再読込** | **HOLD**：本環境から既存Macサーバーへ接続不可 |
| **実MapLibre描画と本体vendor持込後の動作** | **HOLD**：旧R02のMac実描画は別工程で確認済みだが、本R02Nの実ブラウザ試験はまだ未実施 |

静的テストやHTTP200は実ブラウザでの操作結果と異なる。確認できていないものをPASSに含めない。

## 4. Mac実ブラウザ検収手順

1. 新しい作業フォルダにZIPを展開し、`lit-shell/`へ移動。**既存Releaseの中に置かない**。
2. `lit-es-viewer/vendor/`へ、すでにMacで動作実績のあるR02 v0.2.1の `maplibre-gl.mjs`、`maplibre-gl-worker.mjs`、`maplibre-gl.css`、`RUNTIME_SHA256.json` の4ファイルを**コピー**する（旧ディレクトリは変更しない）。または `python3 lit-es-viewer/install_local_maplibre.py` を一回だけ実行する。
3. `python3 verify_vendor.py` と `node tests/test_shell.mjs` を実行してPASSを確認。
4. `python3 -m http.server 8767 --bind 127.0.0.1`、Chromeで `http://127.0.0.1:8767/` を開く。
5. **LIT-ES**：入口→ES Viewer→地図起動・セル表示→「LIT ›」で入口へ戻る。URL直接入力、戻る・進む、リロードを確認。
6. **LIT-AE**：旧Releaseの既存HTTPサーバーを別途起動。接続先の実URLが8765でなければ `config.json` の `ae.url` を変更（旧Releaseのファイルは編集しない）。入口→AE→ブラウザ戻るで入口へ復帰できることを確認。
7. Chrome Consoleに異常がないこと、AE15とES16が別々の分類として表示されていることを確認。ネット遮断による完全オフライン試験は独立ゲート。

## 5. 工程状態・判断
- **R02N**：SOURCE_STATIC_AND_HTTP_PASS / MAC_BROWSER_NAVIGATION_HOLD / DIRECTOR_ACCEPTANCE_PENDING
- **R03**：NOT_STARTED。R02Nの研究責任者検収前に開始しない。
- **R02**：旧R02の独立Viewer実地図表示はユーザーMac画面で確認済み（全操作回帰は継続事項）。
- **GH50/GH75・原単位の科学的採用**：従来どおりHOLD。

## 6. 根拠
`specifications/LIT_Cross_Phase_Specification_v0.8.md`、`specifications/LIT_Phase3_P6-04_Shared_Shell_and_Naming_v1.0.md`、`reports/R02_LIT_ES_MapLibre_Prototype_v0.2.1/TECHNICAL_REPORT_JA.md`、既存Master Catalog。

## 2026-12-23 Mac実ブラウザ画面証拠（ユーザー提供3画面）

研究責任者がChromeの以下の画面を提示した（ユーザー提供画像を非公開原本として扱いGitHubに転載しない）。

1. `http://127.0.0.1:8766/`：**既存の独立LIT-ES R02 v0.2 Viewer**、MapLibre GL JS 6.22.0ローカル同梱表示、診断16区分地図、Z03、Inspector選択状態を視認。
2. `http://127.0.0.1:8767/`：**新規共通LIT入口**、LIT-AE（AE15）とLIT-ES（ES16）の独立アプリ2カードおよび各遷移ボタンを視認。LIT-AEカードの既定宛先は`127.0.0.1:8765`と表示されているが、AEサーバーの稼働はこの画面だけでは確認できない。
3. `http://127.0.0.1:8767/lit-es-viewer/`：**共通入口同梱のLIT-ES R02N Viewer**、左上「LIT ›」戻りリンクとMapLibreローカル同梱動作表示、ES16地図、Z03、分類凡例を視認。Inspectorは「未選択」で、クリック済み属性をこの画面では確認していない。

**検査済み：Macブラウザで共通入口、LIT-ES独立リンク先、地図描画および戻りリンクの表示。**
**未確認：** LIT-AEへの実リンクと正式Release起動、LITボタン実クリックによる戻り動作、ブラウザの戻る/進む/再読込、GH50/75切替・各種操作の回帰。特に第3画面の未選択は初期画面状態として整合し、動作不良の証拠ではない。

R02N判定を `MAC_SHELL_ES_RENDER_PASS__AE_LINK_AND_HISTORY_PENDING__DIRECTOR_GATE` に更新。既存LIT-AE正式Release、LIT-ES R02 v0.2データの変更なし。R03は未着手。


## 2026-12-23 LIT-AE実起動と名称修正要望
研究責任者のMac Chrome画面で `127.0.0.1:8765` にて既存LIT Phase2 Viewer（AE景観5/10/15、地域カルテ、Z03、167245有効セル）が表示された。LIT-ES `8766` と別ポートで動作し、接続先の混同は解消。ユーザーは「直しました。AE: 8765, ES: 8766」と明示した。**R02NのAE接続問題は解決**。ブラウザ戻る/進むの操作については個別ログ未取得。

新しい軽微な表示要望：LIT-AE画面左上の既存表示「LIT」を**「LIT-AE」**へ変更する。共通入口は「LIT」、ESは「LIT-ES」を維持。変更はユーザー向け表示名のみであり、Phase2既存Releaseの原本・SHA・資産ID・データ・API・ソース名を改名しない。次のシェル派生版の独立表示資産に適用し、ブラウザで確認。既存正式Release内のindex/bundleに直接書き込みをしない。

技術判定：R02Nの**独立Viewer二接続と実描画はPASS**。名称修正は`UI_POLISH_PENDING`、戻る進むは`HISTORY_TEST_PENDING`として小さな残課題で引き継ぐ。研究責任者による本工程の最終検収とR03開始判断は区別。
