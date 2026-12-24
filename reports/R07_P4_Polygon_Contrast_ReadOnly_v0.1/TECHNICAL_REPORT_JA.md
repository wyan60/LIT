# R07-P4 v0.1 同質景観ポリゴン対照の読取専用基盤
2026-12-24 JST | **原本照合・9/9試験PASS / Viewer・科学的承認HOLD**

## 目的
R07未完成の同質景観ポリゴン比較について、既存EV02の診断対照を再計算せず呼び出すためのデータアダプターを作成。正式ViewerやR07-P3は無変更。任意領域計算やViewer操作はこの工程の対象外。

## 原本・範囲
Private Libraryから`ES-M02-EV02_PRIVATE_within_class_contrasts_v0.1.zip`（5,437,018 bytes、SHA256 `93e3b52248f4899371427d070dbf5dcd0d70bede8e031f24e77fbe8e90c25e51`）を直接取得してCRC PASS。EV02ポリゴンプロフィール14,519行、型内分布512行、対照18組・36側事例を照合。

## 実装
EV02の原本CSVから`(pair_id, side, series)`を鍵に36事例の13評価指標のvalue、eligible quantity、covered quantity、coverage ratio、statusの文字列を変更せず転記。欠測は欠測のまま。診断的対照・NOT_PERFORMEDの独立科学検証状態を明示。原EV02 ZIPは新成果ZIPに複製せずREUSE参照。

## 検証・修正
初回9試験中1失敗：pair_idの接頭辞からGH50/GH75を推測したことが不適切。原本PAIR_CASESを正として修正、再実行9/9 PASS。失敗・修正ログをパッケージに保持。原本CSVと36事例の各指標値・状態は完全一致、出力再生成SHA一致。

## 保存
`LIT-P3-R07-P4-001_v0.1_20261224_PRIVATE.zip` 14,450 bytes、SHA256 `8e65bd3f0b51384a9f3c2f7a1acc2ad96bf8025842633da542dfacfc03808e20`。Private Library `/LIT_R07_Private/Prototypes/`へ保存、raw再取得byte一致。11ファイルのManifest SHA・ZIP CRC照合。実値入りJSONは公開しない。

## HOLD
元EV02の科学的妥当性・独立精度、任意ポリゴンの幾何演算、実地図での対照選択UI、正式Viewer統合、原単位DB・A05の承認はすべてHOLD。今後Viewer検収は一括実施。

![読取専用基盤](P4_READONLY_FLOW.svg)
