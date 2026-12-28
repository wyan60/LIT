# C3 Viewer v0.2：ブラウザ内操作・6モジュール検証結果
2026-12-28 / status: **BROWSER_DOM_PASS / FULL_GUI_HOLD / RELEASE_NO_GO**

## 追加で確認した不具合と修正
C3 v0.1はM04内部のESプルダウン変更を親の共通評価群へ通知する修正だった。しかしM04の3解釈候補ボタンは`E.value`を変更する一方、`F.dispatchEvent('change')`のみを発火していた。系列表示自体は更新されるが`E`の変更通知がなく、共通評価群が古いままになる経路をブラウザDOM試験で再現した。

v0.2は **`modules/M04.html`のこのイベント発火先のみを`e.dispatchEvent(new Event('change',{bubbles:true}))`へ修正**。親shell.jsはv0.1と同じ既存修正を再利用。旧rc7・v0.1・元評価データ・係数・Knowledge Coreは一切改変しない。

## Chromium実HTML/JS試験（隔離DOM）
- 共通PR→M04 PR01_Forest2024：PASS。
- M04手動EC01_mean→共通EC：PASS。
- 解釈候補②EN03→共通EN：PASS。
- 解釈候補③PR01_Forest2024→共通PR：PASS。
- 解釈候補①EN01→共通EN：PASS。
- 上記5操作のpageerror：0件。

さらに実際のM01〜M06各`modules/M0x.html`をChromium `page.set_content`で個別描画したところ、**6/6で本文表示可能・JavaScript pageerror 0件**。これはM01〜M06全モジュールの実データ/地図結合を通したE2E検収とは異なる。

## Browser環境の明示的制限
- `file://` と `http://127.0.0.1` は Chromiumで `ERR_BLOCKED_BY_ADMINISTRATOR`。通常の統合Viewer E2E起動不可。
- DOMハーネスでは親index/shellと本体M04.htmlをメモリに読み込み、モジュールは`srcdoc`、地図はスタブ。ブラウザ環境の`null` originを回避するため試験ハーネスだけ`postMessage`のtargetOrigin指定をワイルドカードへ置換。**成果ZIP内の製品コードにはこの置換なし**。
- M02計算値とM04 Z03横断相関は意味と空間単位が異なる。数値一致を期待しない。
- Macの通常ブラウザでの完全GUI検収、地図表示、モジュール間実データ同期、本番マージは引き続きHOLD。GUIがすべてPASSしたとの主張禁止。

## 保存と来歴
- 親rc7 SHA256 `47e7ff065def6fb8bece736cc6a2f9af8585f55bca07bbb0f64c74f0e26d702d`。
- **派生ZIP v0.2 SHA256 `d8787532923f08c4b44b105b6f59b2fc41f337e2d72abe8da29fc89d28eff396`、10,690,036 bytes、261 entries、manifest 260/260、ZIP CRC PASS。**
- [Google Drive ZIP](https://drive.google.com/file/d/1W1WcoFBeVn9VeWEGRFDOgxsGIhHCNN38/view) SHA完全一致。
- [Google Drive図版入りHTML](https://drive.google.com/file/d/1RYuPXPD300iVJ2aoE3rX1lW1gGvylbSr/view) SHA256 `9f46624128c1ee9e741ccb10c19c6e04e89bcc654b5be0c6ee16aabef0a518ad` 一致。
- [Google Drive 1頁PDF](https://drive.google.com/file/d/1AHgK2FaV8dp023EUjPTUVENDYDhsPsAL/view) SHA256 `fb3bc7bc28c6ae361802c07a9403c4b39f6c73a90022951f8f2d51cdeeae06cd` 一致。PDFレンダリング目視確認。
- Drive 3成果を直接再取得し実バイト一致、ZIP CRC PASS。
- 作業コード：`patch_v02.py`、`gui_inmemory_contract.py`、`modules_dom_smoke.py`（元データやPrivate GUIスクリーンショットは公開GitHubへアップロードしない）。

## 次ゲート
Mac通常ブラウザで派生v0.2を開き、共通群→M04、M04内手動ES→共通群、3解釈候補、地図と6モジュールの非回帰を短時間で確認。正式rc7へのマージはその後研究責任者承認。科学的正式係数の変更なし。
