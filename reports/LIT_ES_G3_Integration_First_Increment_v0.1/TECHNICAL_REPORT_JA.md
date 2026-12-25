# LIT G3統合Viewer 第一増分 v0.1 — 技術報告
2026-12-25 | PRIVATE成果・公開技術概要

## 対象と実装
凍結された「LIT統合Viewer基本設計 v1.0」に従い、既存LIT-ES-MOD-IMP01のViewer原本と独立M01〜M06試作を、単一のPrivate実装パッケージへ非破壊で配置。独立試作の既存HTML/内包データはbyte不変。公開リポジトリには評価実値・GIS・Private HTMLを置かない。

新規の共通シェルはモジュール切替タブ、全域/Z03選択、EC/PR/EN、stock/flow選択を持つ。既存独立HTMLは同一オリジンiframeで表示し、対応可能なselect要素のみ選択同期する。同期対象が存在しない場合「未対応」と表示する。従来の地図Viewerを開くタブもある。

## 検証と原本照合
Private Libraryに登録されていたMOD-IMP01、M01、M02、M03、M04 GeoAI、M04診断、M05、M06の計8 ZIPを再取得・全件CRC検査。6 HTML原本byte SHA照合、Node JS構文PASS。生成ZIPは218 manifest登録ファイルのSHAとZIP CRC PASS。
成果: `LIT-ES-G3-INTEGRATION-001_v0.1_20261225_PRIVATE.zip`（10,022,832 bytes）。SHA-256: `60fd2691cc6a830cf04c108fd8a59b33d30438d9935427875501e41992853ec6`。保存先: ChatGPT Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。保存先から再取得しbyte完全一致、SHA再確認PASS。

## 限界・未検収
本成果はG3の**第一増分**であり、単一MapLibre Contextを持つ完成版ではない。地図クリック↔全モジュール双方向連動、GHポリゴン統合、M04との対象同期、既存試作のブラウザ自動試験、Mac GUI検収、T2任意領域のES計算、ライブLLM/Knowledge Core統合、科学的受入は**未実施/HOLD**。iframe内Selectの動的初期化タイミングはMac GUIで要検収。元評価・係数・GIS・原本Viewerは変更しない。

## 検収ゲート
G1設計凍結完了。G3統合は**進行中**（第一増分のファイル・静的検査のみPASS）。G2科学的監査、G4 Mac一括GUI、G5正式昇格はHOLD。

![G3第一増分構造](G3_FIRST_INCREMENT.svg)
