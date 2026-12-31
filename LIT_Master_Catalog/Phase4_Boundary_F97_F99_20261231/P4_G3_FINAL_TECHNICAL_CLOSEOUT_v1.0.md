# P4-G3 地域活動量・原単位・Regional Ontology 総合技術検収 v1.0

2026-12-31 / **TECHNICAL_CLOSEOUT_PASS_WITH_LIMITATIONS** / SCIENTIFIC_ADOPTION_HOLD / P4-G4_NOT_STARTED

## 目的・範囲
研究責任者の指示により、施設単位の栽培面積・稼働率・収量・売上の取得／評価を完全に対象外とする。既存の地域・景観・Z03集計、原単位と式の来歴、地域オントロジーの位置づけを保持し、科学的判断と技術的再現を厳密に区別する。

## 現物横断検収
v0.1〜v0.8の**8親成果ZIPを実体取得**し、SHA256・ZIP CRC **8/8 PASS**。それぞれの内容物数、完全SHA、サイズは `PARENT_ARCHIVE_REGISTER.csv` に記録。原本は変更なし。原本A03/A05を用いた既往v0.4のPR04空間集計を再確認し、今回の**横断12検査PASS**。これらは科学的精度の独立試験ではない。

## 科学的に意味づけられる技術成果
- A03のGH-A/B施設屋根・建物投影代理面積 **198,824.28131445945m² = 19.882428ha**。11 Z03正値、GH50で664、GH75で685ポリゴンがPR04診断対象。
- PR04 low / standard / high の既存仮説値 **387,707,348.563 / 610,390,543.635 / 874,826,837.784 JPY/year**。A03/A05のZ03・景観・GH50/75別集計に一致する再現候補であり、実生産額、収益・純便益の真値ではない。
- 上位3ゾーンの代理面積構成比 **65.84358%**、HHI **0.188285**、Gini **0.552234**。固定原単位で地域順位・シェアが変わらないことは計算構造上の恒等性。地域生産性の差や道路・制度の因果を認めない。
- Regional Ontology文脈18件、D02-01歴史図の文字ラベル8点は現行Z03表示格子4ゾーンに対応するが、歴史的谷戸調査区域ポリゴンJOIN **0件（科学的HOLD）**。ラベル座標は面積・調査区域・対象地域を代替しない。

## 現状の独立HOLD
1. 原単位候補の正式採用とPR04低中高のFormula Registry依存の最終承認。
2. GH-A/B屋根・建物投影代理面積と実際の作付／栽培面積を同一視すること。
3. 実際の施設農業生産額や道路/土地制度の因果推定。
4. 歴史的谷戸の調査区域ポリゴンと現行Z03の幾何JOIN。
5. 正式Knowledge Core、原単位DB、Phase3 RC8への反映。
6. G4 Mac実機GUI統合・最終リリース。

これらのHOLDを全工程の停止条件とせず、技術的なP4-G3は条件付き終了。個別施設の収量・売上・稼働などはHOLDではなく**評価対象外**とする。既存の216科学的HOLDは解除しない。

## 成果物・保存
`LIT-P4-G3_FINAL_TECHNICAL_CLOSEOUT_v1.0_20261231_PRIVATE.zip`、**139,471 bytes**、SHA256 **126857954c90716677f6ec5748d105c6ed76f5dec085c44574e420a57061662d**。原成果8ZIPのSHA台帳、横断12検査、科学的HOLD一覧、再現Python、図版原図SVG/PNG2点、SVG埋込の自己完結HTML、Markdown、PDF（2ページを実レンダリングして目視確認）、manifestを収録。ZIP CRC/各内部メンバーのSHA PASS。

Drive正式保存：`GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`、File ID `1sDk8Ce60kLDgi70UndpZwSP9cgkO9Syc`。保存後、Driveからファイル実体を再取得し、SHA256・バイナリ `cmp` 一致を確認して**SAVE/READBACK PASS**。

## 次工程：P4-G4
凍結RC8はそのまま保ち、派生の Spatial Intelligence Workbench 上でAE・ES・Local Intelligence・Dashboard・知識グラフ・Knowledge Boundaryのナビゲーションと、G3地域集計結果・出典・HOLD表示を統合検証する。大幅なGUI再配置や本番凍結は研究責任者判断とMac実機検収のゲートに置く。新しい未承認原単位を正式DBへ書き込まない。

Parent issue: [P4-G3 #74](https://github.com/wyan60/LIT/issues/74)。
