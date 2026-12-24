# R07-P1 Z03別ES16景観・A05評価プロフィール（実原本読取専用）技術監査 v0.1

2026-12-24 JST｜**22/22 PythonテストPASS、4/4出力SHA再実行一致、科学的承認/HOLD、研究責任者ゲート**

## 範囲・既存資産再利用
正式ロードマップR07の未完成「Z03空間プロフィール」に着手し、既に検収済みのR07-L0〜L3レイヤ管理と正式Viewerは変更しない。Private Libraryから次の**登録済み実原本**を直接取得しSHA一致を確認した。
- R01診断ES16/Z03グリッド：`LIT_ES_R01_ES16_diagnostic_map_v0.1.2_PRIVATE.zip`、SHA256 `f7818fc14f429540cdf021c5b59d0bfe5c9d0e3b4f34d028ecc6d9bb84eb2009`。
- A05統合評価原ZIP：`ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`、SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`。既存`evaluation_units_PRIVATE.csv`、`evaluation_values_PRIVATE.csv`を直接参照した。A05原本・係数・GISは再計算も変更もしない。

## 実際に確認した構造
- 基準ラスタEPSG:32654、431×402、10m。対象外6,017セルを除く**167,245有効セル・16,724,500m²**。
- Z03 ID **32件**、うち**Z03-3が0セル**、31件が有効面積あり。
- ES16**16クラス×32 Z03×GH50/GH75の2診断案＝1,024行**の景観構成クロス表。GH代替案は区別し、統合・合算しない。施設農業候補コード160はGH50で2,121セル、GH75で1,502セル。
- A05元評価**27 metric_key×32 Z03＝864行**。全864件の`value`、`status`、`denominator`、`coverage_ratio`を原本と文字列単位で照合し**864/864一致**。欠測値**301件**はNULLのまま。全864件が**NOT_APPROVED**。
- R01全域16クラス×2案のクラスセル数、Z03別A05 unitのセル数・分析面積を照合。旧A05の値を係数から作り直していない。
- 追加の22件Python単体試験PASS、別ディレクトリ再実行した4出力ファイルSHAが全件一致。

## 重要な検収境界
**10mラスタの面積は評価対象セル面積であり、A05の`official_area_m2`と同一とは限らない。** Z03-3の構成割合は空欄（0%へ置換しない）。A05の単位・分母が異なる指標を横断的に加算しない。景観16分類/GH候補と係数の科学的採用は未承認。A05最終結果行の適用`value_id/rule_id/run_id`は**UNVERIFIED**のまま。任意ポリゴンの計算、正式Viewerの組込、Mac係数SQLiteの直接検収はHOLD。

## 成果所在・保管
`LIT-P3-R07-P1-001_v0.1_20261224_PRIVATE.zip`、**40,398 bytes**、SHA256 `2b8e6c225fc93626f8d2a78ce877004559c791efd60f2a6d1b9b067f9f42fe9e` をPrivate Library `/LIT_R07_Private/`へ保存し、再取得バイト完全一致、ZIP CRCとManifest19ファイルSHA一致を確認。**実数値入りのZ03派生プロフィールCSVは非公開ZIP内部のみ**。この公開GitHub報告では、作成方法・構造検証・制限事項と図解だけを公開する。原R01/A05アーカイブを成果ZIPに再同梱しない。

成果：Python標準ライブラリでの再現スクリプト、22試験、初回/再実行ログ、景観構成1,024行、A05値864行、概要32行、VALIDATION.json、4ファイルSHA再実行記録、図版HTML/MD/SVG、入力/環境/パッケージManifest。

**R07-P1_READONLY_REAL_SOURCE_JOIN_22_PASS__REPLAY4_SHA_PASS__SCIENTIFIC_AND_VIEWER_HOLD__DIRECTOR_GATE**。R07-P2は研究責任者ACCEPTまで開始しない。

![Z03_PROFILE_FLOW](Z03_PROFILE_FLOW.svg)
