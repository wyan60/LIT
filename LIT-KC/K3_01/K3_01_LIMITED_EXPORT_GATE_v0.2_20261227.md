# K3-01 限定GEEセル抽出ゲート v0.2 — 2026-12-27

## 研究責任者判断
研究責任者の「はい、次へ」により前工程の停止ゲートを解除し、**最大1500セルの限定研究用CSVの新規Export準備・実機実行**へ進む。これは全167245セルExport、空間CV実行、モデルfit、科学的Formula採用、DB/Viewer変更を認めるものではない。

## 出力仕様
- [GEEスクリプト](K3_01_LIMITED1500_EXPORT_v0.2_20261227.js)（別版、原資産読取専用）。
- S06 ROI：EPSG:32654のUTM矩形、10m、431×402、3 GEE画像AE Fine15・PC2/PC5/PC10・NDVI 2017。
- 有効セル167245（K3-P0ユーザーGEE Console基準）。ランダム固定seed=20261227、numPixels=1500、limit(1500)を組み合わせ、実出力行数は**1500以下**。15区分の代表性は保証せず、景観頻度やfold構成の研究用推定には使わない。
- 出力row/col/grid_id・UTM中心・Fine15・PC2/5/10・NDVI・source_year・source asset IDs・grid契約・抽出状態など。Run timestampや出力SHAはGEE Task結果と実ファイル受入時に追記し、コードに捏造の値を埋め込まない。
- GEE Code EditorでRunしてTaskを明示実行する必要がある。スクリプト登録だけではGEE Exportは走らない。

## 検収条件
GEE Consoleで有効セル数、限定sample.size、distinct grid_id、区分別件数、Task完了を確認。Driveの新CSV実体にアクセスしてサイズ・SHA・列・NULL・一意性・数値範囲・座標式・15区分・source metadataを独立監査。Task失敗やファイル未取得ならEXPORT_NOT_VERIFIEDで停止。

## 禁止
元GEEアセット変更なし。全件Exportなし。fold実割当・CV回帰・関数係数推定・原単位登録・Knowledge Core/Viewer/Shadow変更なし。新CSVを独立参照真値と呼ばない。
