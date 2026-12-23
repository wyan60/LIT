# LIT-AE / LIT-ES 左パネル配置・表示名称の軽微改訂 v0.1

2026-12-23｜R03-UI-01｜**SOURCE_AND_REGRESSION_PASS / MAC_BROWSER_HOLD**

## 1. ユーザー採用方針

- **LIT-AE**：左上の `LIT` を `LIT-AE` と表示し、左側「景観地図」見出しの直下へ既存の「全域に戻る」ボタンを移動。その下に対象地域情報、景観分類、地域選択、表示設定、凡例を維持。
- **LIT-ES**：左側「地図設定」見出しの直下へ既存の「全域に戻る」ボタンを移動。GH50/GH75の条件、未承認表示、Z03、不透明度を**凡例より上**に残す。評価パネル本体・12指標・27変種の数値、地域/同質景観単位の評価計算は変更しない。
- 旧Phase2正式Release（630ファイル・ハッシュ照合PASS）と元R03 Viewerを**上書きしない**。ブランド表示の変更はユーザー向け表示に限定する。AE/ESの分類体系やGISデータIDは変更しない。

## 2. 成果と方法

非公開成果物：`LIT_R03_UI_Layout_and_AE_Brand_v0.1_PRIVATE.zip`、**1,948,230 bytes**、SHA256 `0f5975657b9e84163f8dd6178e24ef3ed308f165978c11ba410487bb9f2ac127`。

- Private Library：`/LIT_UI_Private/LIT_R03_UI_Layout_and_AE_Brand_v0.1_PRIVATE.zip`。保存済ファイルを再取得し**元ZIPとのバイト一致とSHA一致**を確認。
- ZIPには `lit-shell/`（R03の独立ES ViewerとA05診断評価UI）、`create_lit_ae_derived.py`（Mac正式AE Viewer `viewer_dist` を独立フォルダへコピーして表示変更を注入）、`README.md`、`UI_PACKAGE_MANIFEST.json`を収録。**34構成ファイルSHA・サイズ一致、ZIP CRC PASS**。
- AE側は新しい `index.html` にだけ小さなスクリプトを挿入する方式。DOMContentLoaded後に**同じDOMの#fitボタンを移動**する。クリック処理を再実装・複製しないため、元のイベントリスナーが失われない。既存の地域カルテAPI・データ・元ソースの変更なし。
- ES側は新しいR03作業コピー内の `index.html` で既存 `#fit` を一度だけ上へ移動。主機能とA05評価読込のソースは不変更。
- 旧版からコピーした`R02_PACKAGE_MANIFEST`等を派生パッケージに誤って「現行検証済manifest」として残さず、今回の `UI_PACKAGE_MANIFEST.json` を新しい構成の正本とした。

## 3. 静的検証

| 検査 | 結果 |
|---|---|
| AEからコピーしたHTMLを元に、派生コピーのみへ変更スクリプトの注入 | PASS：元ファイル内容不変 |
| AE注入スクリプト `node --check` | PASS |
| ES `#fit` がちょうど1個、見出しの直下、GH案・Z03・透明度・凡例より上 | PASS |
| ES A05評価セクション・27変種選択UIが同居 | PASS |
| 地図座標11 fixture / 1,716格子 | PASS |
| 景観分類108固定セル・GH50/75・Z03 | PASS |
| A05評価27変種・12基準・81全域組合せ・lookup12 | PASS |
| JS構文 / ZIP CRC / 内部34 SHA | PASS |
| Library保存後の完全バイト照合 | PASS |
| **Mac Chrome実ブラウザでのUI変更と#fitクリック** | **未実施（HOLD）** |

これはR04レポート生成の実装ではなく**UI配置改善**。GEEレポート・CSVの回収はR04の別開発として継続する。

## 4. Mac実ブラウザ受入手順

ZIPを既存Releaseと別の新しい作業フォルダへ展開し、展開先のパッケージルートで次を実行。

### LIT-AE 派生版
```bash
python3 create_lit_ae_derived.py --out "$HOME/LIT/LIT_AE_UI_v0.1"
python3 -m http.server 8769 --bind 127.0.0.1 --directory "$HOME/LIT/LIT_AE_UI_v0.1"
```
Chromeで `http://127.0.0.1:8769/`。左上`LIT-AE`と左パネル「景観地図」直下の`全域に戻る`を確認。ズーム操作後に同ボタンが動くか確認。元のAE正式版`8765`は引き続き別アプリで無変更。地域カルテの動作には元APIの起動条件が必要な場合がある。

### LIT-ES 派生版
新しいターミナルで、パッケージ内の `lit-shell/lit-es-viewer` において `python3 install_local_maplibre.py`（または既に動作済みのvendorをコピー・署名検査）。その後、`lit-shell`で
```bash
python3 -m http.server 8770 --bind 127.0.0.1
```
Chromeで `http://127.0.0.1:8770/lit-es-viewer/`。左側「地図設定」直下の「全域に戻る」、GH案・Z03・透明度の配置とMapLibre起動、セル選択→A05評価の維持を確認。元の`8766`、`8767`、`8768`には影響しない。

### 検収と未実施
ブラウザで操作した画面・ログを残してから受入とする。**GH50/GH75の科学的採否、A05原単位、R04のレポート・CSV、PDF F55は今回一切承認しない**。本工程の最後で研究責任者検収を待つ。


## 2026-12-23 Mac Chrome UI配置表示受入（LIT-ES）
ユーザー提供Chromeスクリーンショット `http://127.0.0.1:8771/lit-es-viewer/` で、左パネル「地図設定」の**直下**に既存「全域に戻る」ボタンが置かれ、その後GH75条件・未承認注意・Z03地域境界・不透明度・暫定凡例の順で表示されることを確認。MapLibre GL JS 6.22.0ローカル起動、ES16地図、セルInspector（row202/col204、code160）、A05評価パネルへのリンクも画面上で確認。
判定：**ES_UI_LAYOUT_BROWSER_VISIBLE_PASS**。全域に戻る実クリック後の地図フィット、GH切替動作、A05評価再表示はこの画像だけでは未検証。LIT-AE派生版8769での左上`LIT-AE`・ボタン移動も未確認。元Release・元R03は変更していない。


## 2026-12-23 UI改訂版のMac表示検収：両Viewer合格
研究責任者がChrome `127.0.0.1:8774` の画面を提示した。LIT-AEヘッダー、景観地図直下の全域に戻るボタン、AE景観5区分の地図、地域カルテ、Z03表示を直接確認。`8771/lit-es-viewer/` のES版も地図設定直下に全域に戻るを表示確認済み。
**判定：両ViewerのUI配置をVISUAL_PASS**。旧Phase2正式Releaseの改変はしておらず、AE表示変更は別の派生版のみ。なお、既存ボタンの実操作によるfit動作、GH選択・A05評価回帰などは本スクリーンショット単独では確認していない。v0.3生成時にはコピー済み `index.html` の書込権限が不足し修正を要した経緯を保持する。新規成果の命名はARTIFACT_NAMING_POLICY v1.0を適用。


## 2026-12-23 LIT-AE v0.3実機成功版・原ファイル保存
ユーザーMac端末で`UI_ARCHIVE_READBACK_PASS`を確認。実働派生版の**47ファイル**を`~/LIT/LIT_Archives/LIT-P3-UI-001_v0.3_20261223_PRIVATE.zip`として保存（ZIP SHA256 `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe`）。実行スクリプトは元フォルダ前後SHA不変とアーカイブ回読を検査。これは**Macローカル保存成功**であり、独立拠点Library/Driveへの実バイト複製は未実施。古い版やPhase2正式Releaseを削除・上書きしない。


## 2026-12-23 LIT-AE成功版の独立拠点バックアップ PASS
ユーザー提供の `LIT-P3-UI-001_v0.3_20261223_PRIVATE.zip` を取得し、47ファイルの manifest 個別SHA・サイズとZIP CRCを検証。ZIP 3,469,290 bytes、SHA-256 `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe` はMac実行記録と完全一致。非公開Library `/LIT_UI_Private/Accepted_MAC_Archives/`へ保存後、同一ファイルを再取得し、元ZIPと完全バイト一致を確認。**Mac/Library二拠点回読完了**。既存Phase2正式ReleaseおよびUI元版は変更していない。


## 2026-12-23 LIT-ES実働版二拠点保全の完了
Macの`LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip`（37件＋manifest）と`.sha256`を回収し、2,421,958 bytes、SHA `5c475f9744526236136050c8d73d4a79a08415d07cace7ee9b6297c954a095be`、ZIP CRC・37件の内部hash/sizeが一致。Private Library`/LIT_UI_Private/Accepted_MAC_Archives/`へアップロードし、再取得・元ファイルの完全バイト一致、SHAとCRCを検証した。LIT-AE 47ファイル実働版も同様に二拠点回読済み。**UI成功版の資産保全は両Viewerで受入可。** ブラウザ上の「全域に戻る」実クリックとR03 GH75切替などの操作受入は別課題。
