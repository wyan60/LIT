# R04-A3 v0.3 — 右側「レポート」から別タブでZ03報告を開く
2026-12-23｜SOURCE_STATIC_PASS / MAC_BROWSER_PENDING / DIRECTOR_GATE

## 研究責任者によるUI変更
LIT-AEは地図をメイン画面にする。地域カルテ内の「レポート」ボタンはそのまま配置するが、クリックすると**新しいブラウザタブ/ウィンドウ**で詳細レポートを開く。右の狭い地域カルテ領域へ85指標表を押し込まない。旧v0.2の「右パネル内に全レポートを表示」は履歴として保全。

## 今回の独立派生版
- v0.2のLIT-AE Viewerをコピーし、右カルテに「概要／景観構成／隣接構造／パッチ／地域特性／レポート」を維持。
- ボタンはユーザーの**直接クリック**で `./report/?zone=<Z03>&level=<major|small|fine>&autoload=1` のURLを新タブで開く。リンクに`rel="noopener noreferrer"`を付ける。地図と従来Inspector/カルテは元タブに残る。
- 現在の選択がZ03地区（`Z03_1`〜`Z03_32`）なら該当IDと景観階層を渡し、レポート側でJSONの取得と描画を自動実行する。全域や任意領域ならZ03を捏造せず、レポート側で手動選択できる。
- 画面全体は既存`report/index.html`＋`standalone.mjs`を再利用。既存85指標・6種類CSVの純粋関数と地区データは変更しない。以前の埋込用`report.mjs`とCSSは履歴互換として同梱するが現画面では読み込まない。
- AE旧Phase2正式Release、AE成功版v0.3、R04-A2、R04-A3 v0.1/v0.2はいずれも変更しない。PDF F55は依然HOLD。

## 検証
| 項目 | 判定 |
|---|---|
| 右地域カルテ「レポート」存在、ヘッダー二択なし、埋込レポートパネルなし | Node static PASS |
| レポートを別タブに開くコード・noopener・Z03/階層引継ぎ | Node static PASS |
| URL queryからレポート側の自動ロード処理 | Node static PASS |
| JS Module構文 | node --check PASS |
| 32地区×6CSV／85指標84,320行、CSVエスケープ/NULLと0 | 既存Node回帰PASS |
| ZIP CRC・manifest57件SHA/サイズ | PASS |
| 非公開Library保存後の原バイト再読 | PASS |
| **Mac Chrome実ブラウザで別タブ・選択引継ぎ・CSV保存を確認** | **未実施** |

ZIP `LIT-P3-R04-A3-001_v0.3_20261223_PRIVATE.zip`、3,490,093 byte、SHA256 `4036c58eace135c6e687984afc9b0cbde276f35deb11d58835d2e67da4adec90`。Private Library `/LIT_R04_Private/Accepted_Prototypes/`で原ZIPと完全一致。57ファイル＋manifest。

## Macでの検収
新しいディレクトリへ展開し、コード付きルートで以下を実行：
```bash
node tests/test_carte_report.mjs
node tests/test_report.mjs
python3 -m http.server 8779 --bind 127.0.0.1 --directory LIT-AE
```
Chromeで`http://127.0.0.1:8779/`を直接開く。Z03 15とAE中分類10を選択し、右「レポート」をクリック。新しいタブ`/report/?zone=15&level=small&autoload=1`が開き、Z03 15のレポートが自動生成されるか確認。元の地図タブが残ること、6 CSV実保存、全域選択時に手動Z03選択できることを確認。ブラウザ設定によりタブでなく別ウィンドウになる場合がある。

**判定：R04-A3 v0.3静的検証合格／実ブラウザ・検収待ち。R05は未着手。**
