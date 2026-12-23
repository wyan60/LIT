# R04-A3 v0.6｜選択Z03内カラー、周辺景観区分は淡いグレースケール

2026-12-23｜**NODE_AND_PIXEL_PASS / PRIVATE_LIBRARY_READBACK_PASS / MAC_BROWSER_PDF_HOLD**

## 1. 研究責任者が採用した仕様

R04-A3 v0.5では、選択したZ03地区を中心にその地区のみをカラー表示し、周辺は薄灰単色とZ03境界線を描いていた。ユーザーは「周辺の景観構造も読みたい」として、**右景観図の背景を同じAE景観区分図の明るいグレースケールに変更**する方針を採用。左図は位置図、右図は対象Z03の景観と周辺の関係を示す。

- 選択Z03内：元のAE景観5・10・15のPNGの**完全な元色**を維持。
- 選択Z03外：同じ元PNGのRGBから輝度を計算し、**明るく低コントラストな灰色**に変換。別背景のOSM/XYZ、外部タイルなし。
- 透明域・NoData：元画像の透明度を維持。新たな分類画素を作らない。
- Z03境界：既存ローカルGeoJSONの境界を薄線表示。選択地区輪郭だけ強調。
- 選択地区の中心合わせ：v0.5の表示範囲計算を変更しない。地図/CSV/レポート全85指標/PDF印刷機能も変更しない。

## 2. 変更したソース

別成果 `LIT-P3-R04-A3-001_v0.6_20261223_PRIVATE.zip`を作成。v0.5から独立コピーし、`LIT-AE/report/z03-focus.mjs`の**表示合成部分だけ変更**。現在の`major.png`/`small.png`/`fine.png`と`z03_display_mask.png`を再利用する。

表示変換の輝度：
`luminance=0.2126R+0.7152G+0.0722B`、`gray=clamp(round(230+0.22(luminance-128)),205,250)`。これは地図表示の視覚設計であり元データの値や科学的分類を変更しない。

説明文 `standalone.mjs`と表示検査 `test_z03_focus.mjs`、READMEを更新。元Phase2正式Release、元実働LIT-AE v0.3、R04-A3 v0.5、GIS原データと保存済みJSONは**すべて不変**。

## 3. 実測と検証結果

| 検査 | 結果 |
|---|---|
| Z03-7内の表示用カラー画素 | **142,205画素すべて元RGBAと一致** |
| 選択Z03外の有効分類画素 | **866,909画素でR=G=Bに変換** |
| 元分類PNGと出力画像の透明度 | 全1,080,511画素で一致 |
| グレースケールが元の輝度差を保持 | 数値ピクセル検査PASS |
| Z03選択中心合わせ・境界後描画・外部タイル無使用 | Nodeソース・既存テストPASS |
| 地図からの別タブレポート・Z03/AE引継ぎ | Node回帰PASS |
| PDF印刷の事前展開・A4設定 | Node回帰PASS |
| Z03 32地区・85指標84,320行、CSV6系統のNULL/ゼロ | Node回帰PASS |
| ZIP CRC・内部63ファイルSHA/サイズ | PASS |
| Private Library保存後の完全バイト読戻し | **PASS** |
| Mac Chromeの右図の実描画、PDF保存 | **未実施／HOLD** |

この実行環境でChromiumを起動しても`ERR_BLOCKED_BY_ADMINISTRATOR`によってlocalhost遷移が拒否されたため、**実ブラウザ表示PASSとは記録しない**。Python/Pillowによる同じ元PNGと同じ変換式のピクセル検査はPASS。

## 4. 正式候補の保管

- `LIT-P3-R04-A3-001_v0.6_20261223_PRIVATE.zip`
- 3,506,344 bytes、SHA256 `caa9b7b59d4f7bc2d321221656fb8bf8c7ba9adf2a20b2888eb4edf402d3f133`
- Private Library：`/LIT_R04_Private/Accepted_Prototypes/`
- 同拠点から再取得したZIPは元ZIPとbyte-for-byte一致、ZIP内63件のmanifest SHAとCRCはPASS。元ZIPを公開GitHubへ入れない。

## 5. Mac検収の手順

新ZIPを旧版とは別のフォルダに展開し、コード付き最上位フォルダで：
```bash
node tests/test_z03_focus.mjs
node tests/test_carte_report.mjs
node tests/test_report.mjs
node tests/test_pdf_print.mjs
python3 -m http.server 8782 --bind 127.0.0.1 --directory LIT-AE
```

Chromeで`http://127.0.0.1:8782/`を直接開く。Z03-7「打戻」・大分類5を選択し、地域カルテの「レポート」から新タブを開く。選択領域**内部が元色のまま**で、周辺に分類模様が薄いグレーで見えること、選択境界・周辺Z03境界が維持されることを検証する。Z03-6・15、細15でも切替回帰し、PDF印刷で地図・表・配色・改ページを確認。

**R04-A3 v0.6は静的・資産保存PASS、Mac実ブラウザ／PDF検収待ち。研究責任者検収前にR05へ進まない。**
