# G3第四増分 v0.4 — Z03 OFF・GH75 A/B地図選択
2026-12-25 / Private試作・Mac GUI検収待ち

## 変更
Z03境界OFFでは、通常の境界と選択Z03の青い反転強調をともに非表示。地域ID・プロフィールは維持。GH75同質ポリゴン比較は地図でA、Bを順にクリックし、橙・青の別レイヤで両対象を表示。M03へA/BのIDを渡す。手入力IDは補助として残す。GH50基準は不変。

## 検証
元G3 v0.3 Private ZIPを直接再利用。M01〜M06原本・GIS・A05・原単位はbyte不変。JS構文PASS、既存Node回帰13/13 PASS、ZIP CRCとManifest223ファイルSHA PASS、Private Library再取得byte一致。新成果LIT-ES-G3-INTEGRATION-001_v0.4_20261225_PRIVATE.zip（10,159,730 bytes）、SHA256 43a13320c66d972844c985b67eaa22443ed5bd64d4ab2ec93294a6333e8a14c2。保存先 /LIT_R07_Private/Integrated_Viewer_G3/。

Mac Chromeでの実クリック・二色強調・M03連動は未検収。G3全体、G2科学監査、G4六モジュール一括検収、G5正式昇格はHOLD。メニュー位置は暫定。

![概念図](G3_V04_CORRECTIONS.svg)
