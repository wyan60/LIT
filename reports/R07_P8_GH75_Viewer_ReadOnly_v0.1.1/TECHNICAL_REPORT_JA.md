# R07-P8 v0.1.1 — GH75同質景観の地図表示・既存EV02評価プロフィール接続
2026-12-24 JST｜**169機械確認PASS・原本利用・Mac Viewer一括検収HOLD**

## 対象と入力実体
- R07-P6 v0.1 Viewer：SHA256 `53c2183f299a533680d972b00706260dc3cf5dc7d1ade5a2a575dc18a4c26eec`。
- A02既存同質ポリゴンGPKG：原Private ZIP SHA256 `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9`。
- EV02既存プロフィールCSV：原Private ZIP SHA256 `93e3b52248f4899371427d070dbf5dcd0d70bede8e031f24e77fbe8e90c25e51`。
- 全原本を現物SHA照合してREUSE、元計算・原データの更新なし。

## 実装範囲
A02のGH75 **7,264 MultiPolygon（EPSG:32654）**を表示専用WGS84 GeoJSONへ変換。EV02 GH75の**7,264ポリゴン×13評価変種**を同じ`unit_id`で完全結合。原本のvalue、eligible_quantity、covered_quantity、coverage_ratio、statusは文字列のまま維持しNULLは欠測として表示する。表示用EV02診断値は科学的未承認。

P6のGH50選定32事例レイヤはそのまま残し、上部GH50/GH75の切替と地図レイヤの表示を連動。GH75選択時は全7,264ポリゴンの地図選択→読取専用Inspectorへ。GH50 High/Low対照組18件をGH75へ転用せず、GH75側は個別プロフィール表示に限定。正式Viewerは変更なし。

## 技術検証
GH75 7,264件の幾何/プロフィール全ID一致、分類・セル一致、計167,245セル。13評価変種の元文字列・status保持。旧Node回帰5スイート、新P8実データvalidator、JS構文3件、既存バイナリ/コードのSHA回帰を含む**169項目PASS**。初回P8テストは**テストの相対importパス誤り**で失敗、その後修正して再実行PASS（失敗履歴保管）。ブラウザGUI操作は今回未検証。

## 保存と再現性
安定資産ID `LIT-P3-R07-P8-001`。最終保管版 `LIT-P3-R07-P8-001_v0.1.1_20261224_PRIVATE.zip` 7,933,758 bytes SHA256 `33028f45652c33012929fffc41e67398c69d90a31d65b3e26e282f260e84c634` をPrivate Library `/LIT_R07_Private/Prototypes/`へ保存しraw再取得byte完全一致、ZIP CRC・内部Manifest165ファイルSHA PASS。v0.1（7,922,400 bytes）は実装途中の保存履歴として維持し、v0.1.1でbuilder・validator・packagerスクリプトを追補。Private GIS・評価値はGitHubへ掲載しない。

## HOLDと後続
P3/P5/P6/P8の一括Mac GUI試験、正式Viewer反映、GH75 High/Low対照選定、任意領域GIS演算、原単位/科学的承認、公開は**HOLD**。本チャット内の同期作業であり独立Work Agentを起動したものではない。

![原本データ再利用の構成図](P8_GH75_FLOW.svg)
