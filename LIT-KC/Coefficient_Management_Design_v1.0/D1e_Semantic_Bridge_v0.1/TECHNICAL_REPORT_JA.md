# D1e — Knowledge Coreと原単位Registryの意味的対応設計・36系列候補台帳

2026-12-28 | **CANDIDATE_MATRIX_PASS / SEMANTIC_LINKS_VERIFIED=0 / D2_PRODUCTION_HOLD**

## 判断の要約
D1d Mac実測ではPhase2 `query_rule.rule_id` とPhase3 `calculation_rules.rule_id` / `coefficient_values.rule_id` の文字列一致が**0件**。したがって同名IDの直接JOINを行わず、**指標の意味・景観区分・単位・分母・観測/適用年次・地域・原典・科学判断**をそれぞれ照合する、明示的意味ブリッジを設計した。

## 既存資産を再利用した成果
K2の公開36系列台帳（Git blob SHA `928a7eafda18ecc67c309bdc46f39b5c5e0dd06c`）を基礎に、**12基本指標・36系列**の候補レコードを作成。A05由来27、A07/A08由来9、重複キーを増やさず、観測済み単位・分母・年次（未記録なら空欄）・既往科学状態・Legacy ID HOLDを保持した。

**Phase2の具体的な `indicator_dictionary` 行IDや `class_dictionary` の行IDを推測入力していない。** 提案台帳の `phase2_indic_ref` と `phase2_class_ref` は全36行空欄。リンク状態は全行 `NO_VERIFIED_CROSS_DB_LINK`、科学的採用は0件。これはDB間関係がないという結論ではなく、既存原本の辞書意味との逐語照合がまだ未実施という意味。

## 対応確定の条件
|審査軸|照合方法|状態|
|---|---|---|
|指標意味|Phase2辞書定義⇔Phase3評価対象|HOLD|
|景観分類|AE/ES区分の階層・対象の一致|HOLD|
|単位・分母|元係数Ruleと出力単位の一致|HOLD|
|時間|観測年／土地利用年／係数年／評価年|HOLD|
|空間|統計観測単位と適用単位を分離|HOLD|
|原典・来歴|source/asset/version/SHA・検証ログ|HOLD|
|承認|科学的用途、権限、正式Runの真正性|HOLD|

`CANDIDATE` → `EVIDENCE_MATCHED` → `DIRECTOR_REVIEWED` → `VERIFIED_FOR_SCOPE` の状態遷移を提案するが、**この工程でEVIDENCE_MATCHED以上へ昇格したレコードはない**。一致不明、定義不一致、候補複数の場合はfail-closed。異なる名前空間の `rule_id` を同じ文字列でJOINしない。

## UIへ渡す設計
U01では12指標36系列を候補/未承認状態のまま一覧にすることはできる。U02は原単位値・式の真正性が確認された範囲のみ参照。U03の系譜図は未確認枝を灰色/NULL/HOLDとして表示し、**既存A05 392,877行に新しいValue/Rule/Run IDを割り当てない**。

**D2の本番原単位DBへの接続はまだ禁止**。必要なら、既存資料だけを使った別版・読取専用のデモUIを明示的に区別して実装できる。

## 変更なし
正式Phase2/Phase3 SQLite・Coefficient Registry・Viewer rc7/C2・EN01炭素評価式と値・原単位・旧A05・scientific approval。研究責任者ゲートで停止。

**36系列候補CSV原本：** https://github.com/wyan60/LIT/blob/main/LIT-KC/Coefficient_Management_Design_v1.0/D1e_Semantic_Bridge_v0.1/SEMANTIC_BRIDGE_36_CANDIDATES.csv
