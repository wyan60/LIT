# G3 v0.8 — M04解釈ワークベンチ統合（2026-12-25）
**技術検証PASS／Mac GUI・科学的承認・正式昇格HOLD**

## 実装
G3 v0.7実体を再取得し、既存M04 42相関表示を保全したまま、3つの解釈候補の選択UI・説明・施設農業特別レポートv0.2への導線を追加。共通操作欄のEC/PR/ENをM04代表診断指標（EC01_mean/PR01_Forest2024/EN01）へ反映する限定同期。Z03対象・stock/flowはM04横断相関の個別選択非対応と明示。

M04独立原本はM04_CORE_v0.7.htmlとしてbyte不変に残置。M01・M02・M03・M05・M06・MapLibre・GIS・A05・原単位と42相関値を変更せず、新規ES計算なし。M04の実験機能は代表例と反例を比較するための閲覧補助であり、3知識基盤を自動統合したとは主張しない。

## 結果と検証
入力Private ZIP 4件（G3 v0.7/M04試験/M04解釈候補/M04特別レポートv0.2）の登録SHA・ZIP CRC照合PASS。元v0.7の235項目Manifest SHA一致。追加コードのNode JavaScript構文PASS。既存Viewer Node回帰13/13 PASS。新ZIP CRC・239ファイルManifest SHA・旧ファイルの差分照合PASS。Private Library保存後の再取得ZIP SHA一致。

## 結果の扱い
M04はGeoAI景観構造とES診断の探索的相関。共有分類・対象面積・原単位の構造的相関、未承認指標、少標本、多重比較、空間自己相関が残る。知識グラフ・RAG・LLMの実時利用は未実装。特別レポートは人間とAIの共同編集による利用例。

## アーカイブ
資産ID `LIT-ES-G3-INTEGRATION-001` の別版 `v0.8`、PRIVATE ZIP `LIT-ES-G3-INTEGRATION-001_v0.8_20261225_PRIVATE.zip`、10,540,750 bytes、SHA256 `57c99ae8c77d8fff40352e247a125da93372e3e235d4881c6a1b8b34ab545d58`。
Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。元v0.7保全。GitHubには公開可能な仕様・図版のみ保存。

**次はG4 Macで6モジュール一括機能検収、レイアウトの正式調整、未完成機能の整理。科学的G2/G5は別ゲート。**
![構成図](M04_INTEGRATION_FLOW.svg)
