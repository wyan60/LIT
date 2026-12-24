# R07-P2 v0.2 — Z03地域プロフィールViewer 一括検収向け試作（2026-12-24）
**技術的・静的検証PASS／ブラウザ実機HOLD／正式Viewer未反映**

## 変更範囲
Private LibraryのP2 v0.1から独立版を作成。従来の追加サイドバーをやめ、Z03プロフィールを既存A05評価エリアの先頭に配置。Z03直接選択（地図上のセルを変更しない）、景観・評価の長表スクロールを追加。地図クリック連動、GH50/GH75切替は既存のまま。

## データ保全
P1実原本由来Private JSONは**バイト単位で不変**。Z03=32（Z03-3空領域）、10m有効セル167,245、ES16景観構成1,024行（GH50とGH75は別案）、A05評価864行（NULL301、NOT_APPROVED864）。異なる分母・単位を横断合算せず、A05計算、原単位、R01、R07-L2 v0.9、正式Viewerを変更しない。Private評価値が入ったJSONおよびZIPはGitHubへ公開しない。

## 今回の検証
14/14追加整合性チェック、Node既存4試験＋構文2試験6/6 PASS。ZIP内部Manifest134ファイルのSHA/CRC検証合格。Private Library保存・再取得バイト一致。実ブラウザ操作は環境側のナビゲーション制限により未実施。静的PASSをGUI検収PASSとは解釈しない。

## 成果とゲート
Asset ID: `LIT-P3-R07-P2-001`。Private Library `/LIT_R07_Private/Prototypes/LIT-P3-R07-P2-001_v0.2_20261224_PRIVATE.zip`、6,724,655 bytes、SHA-256 `a9422bdcd06f40a2d6cad0aabbd521ef95f224bd537d6506e0f58d7e73d83fd8`。

後日の一括検収ではMacのlocalhostだけでViewerを起動し、地図クリックZ03、GH切替、Z03-3直接選択、A05 NULL/未承認表示、元レイヤとの共存を確認する。正式Viewer反映・科学的採用は独立判断、P3自動進行なし。

![レイアウト設計](P2_V02_LAYOUT.svg)
