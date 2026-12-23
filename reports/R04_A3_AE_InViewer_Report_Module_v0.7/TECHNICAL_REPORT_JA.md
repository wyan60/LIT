# R04-A3 v0.7 選択Z03周辺景観グレーのコントラスト修正

2026-12-23｜**NODE_AND_PIXEL_PASS / PRIVATE_LIBRARY_BYTE_EQUAL_PASS / MAC_CHROME_PDF_PENDING**

## 発見した問題
研究責任者Mac ChromeのZ03-7打戻レポートでは、右図の選択Z03内はカラーだが周辺は白に近く、v0.5から景観の違いがほとんど分からなかった。v0.6の実ソースを読み、グレー変換`230+(luminance-128)*0.22`が元major.pngの周辺有効分類画素を**RGB 228〜244、平均238、標準偏差6.1**へ過度に圧縮することを実測した。Z03-7表示窓内には周辺の有効景観画素が約780,385存在するため、原データ・マスクの欠落ではない。色変換の設計不良と判定。

## 修正仕様
R04-A3 v0.6を上書きせず、`LIT-P3-R04-A3-001_v0.7_20261223_PRIVATE.zip`を別成果として作成。対象Z03の元RGBAは維持。周辺に関しては元AE景観PNGの実分類カラーを列挙し、元色の輝度順に**階調160〜224を均等配分**する。大分類5→5階調、中分類10→10階調、細分類15→15階調。分類の意味・元PNG・透明度・選択区域中心合わせ・Z03境界・85指標・CSV6系列・PDF印刷処理は不変。**OSM・XYZ・外部地図は使用しない**。カテゴリーの違いをグレーの濃淡で示すことが目的であり、元画像の物理的な輝度量を測定値として表すものではない。

## 実施した検証
| 項目 | 結果 |
|---|---|
| Node test_z03_focus / test_carte_report / test_report / test_pdf_print | 全PASS |
| Python test_gray_contrast（元AE5・10・15 × Z03-6・7・15） | 全9組PASS |
| 選択地区元RGBA、アルファ | 完全一致 |
| 背景のグレー化と階調数 | AE5=5、AE10=10、AE15=15階調・160〜224 PASS |
| Z03-7の対象カラー画素 | 142,205画素、元RGBA不変 |
| Z03-7の周辺有効分類画素 | 866,909画素、カテゴリー別グレー |
| 実画像プレビュー | 元PNG/元Z03マスクからPythonで同じ変換を適用、**景観パターンの明暗差を視認**。プレビューにGeoJSON境界は未重畳 |
| ZIP検証 | 65構成ファイル＋manifest、CRC/個別SHA・サイズ全件PASS |
| Private Library保存・再取得 | 3,541,135 bytes、SHA `b319c0e784456f6c62186f78d9f154abc74a2a94dab548436315e2dad2768448`、完全バイト一致 |
| Mac Chrome Z03/PDF表示 | **未検収**。以前のv0.6スクリーンショットはv0.7の証拠ではない |

## 保存・受入境界
非公開ZIP `LIT-P3-R04-A3-001_v0.7_20261223_PRIVATE.zip`をPrivate Library `/LIT_R04_Private/Accepted_Prototypes/`に保存。元Phase2 Release、受入済AE UI、v0.6旧版、景観・係数・GISデータは非変更。実ブラウザでv0.7の背景濃淡、中心・Z03輪郭、PDF印刷を確認するまでR04完了にはしない。R05未着手。

## Macでの実地検収
新ZIPを別フォルダに展開しコード付き最上位フォルダで：
```bash
node tests/test_z03_focus.mjs
node tests/test_carte_report.mjs
node tests/test_report.mjs
node tests/test_pdf_print.mjs
python3 tests/test_gray_contrast.py
python3 -m http.server 8783 --bind 127.0.0.1 --directory LIT-AE
```
Chromeのアドレスに`http://127.0.0.1:8783/`と直接入力。地図のZ03-7打戻、大分類5、右「レポート」。**右図の周辺が明暗差のある灰色景観となり、内部カラーが維持されているか**を確認。そのままPDF印刷。必要ならZ03-6/15、AE10/15にも切替。ポート競合時は空きポートを指定。
