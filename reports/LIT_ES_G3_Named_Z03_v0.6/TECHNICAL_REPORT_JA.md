# G3第六増分 v0.6：Z03地域名復活と表示・出力監査
2026-12-25 / Private試作 / Mac GUI検収待ち

## 実装
Macで限定PASS済みG3 v0.5から非破壊派生。既存 `base/lit-es-viewer/data/z03_names_from_LIT_AE.json`（出典 `LIT-AE/data/regions/index.json`）の32名称を共通対象選択欄に復活。表示を「Z03-1 大庭」「Z03-7 打戻」「Z03-32 倉見」などとし、選択肢のvalue 1〜32は従来どおり保持。GIS・評価データ・M01〜M06 HTMLは変更しない。全域・Z03選択と既存GH75比較は維持。

## M05・M06コード監査
M05の全域/Z03セレクタ、HTML・CSVボタン、Blob生成・ダウンロード関数を原本から確認。M06のareaSelect、根拠生成関数、refs領域、未承認表記の実装を原本から確認。**ソースコードの存在・契約を検査したもので、ブラウザでの出力内容確認・UI動作検収は未実施**。

## 検証
v0.5親ZIP SHA256・旧227ファイルのManifest SHA再照合PASS。32表示名とID一意性、Nodeラベル試験PASS、JavaScript構文PASS。M01〜M06の原本HTML byte不変、出力ZIP CRC・230内部Manifest登録ファイルSHA PASS。Private Library保存後、再取得byte一致PASS。

成果 `LIT-ES-G3-INTEGRATION-001_v0.6_20261225_PRIVATE.zip` 10,176,976 bytes、SHA256 `46e58ff9d60a7c2c3b4935414ebdbc687489156a2577d6d0fb992b26af302555`、Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。

## 保留
Macで名称リスト、M05 HTML/CSV、M06根拠、地域選択維持の実動作検収はHOLD。G3全体、G2科学監査、G4 6モジュール一括GUI、G5正式昇格はHOLD。メニュー配置は暫定。

![名称復活の構造](G3_V06_NAMED_Z03.svg)
