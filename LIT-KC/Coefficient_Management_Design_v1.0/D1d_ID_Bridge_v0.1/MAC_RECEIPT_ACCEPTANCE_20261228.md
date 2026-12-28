# D1d Mac正式DB ID・スキーマ読取専用検収（2026-12-28）
**Evidence level: USER_MAC_CONSOLE_REPORTED / READONLY_PASS / SEMANTIC_ID_HOLD / D2_PRODUCTION_HOLD**

研究責任者がD1dキット `bash RUN_ON_MAC.command` をMacBookPro14で実行し、PUBLIC receipt全文をチャットに提示した。実行UTC 2026-12-28T01:57:38.532575+00:00（日本時間10:57:38）。レシートのディレクトリ識別子：`KC_D1d_ID_Receipt_20261228_105738`。本ファイルは**ユーザー提示Consoleの記録**であり、PRIVATE_SCHEMA_IDS、PRIVATE_ID_VALUES、正式SQLiteのバイトを助手が独立取得したものではない。

|検査|Phase2 Knowledge Core|Phase3 Coefficient Registry|
|---|---|---|
|status|PASS_READONLY|PASS_READONLY|
|size bytes|212992|528384|
|table_count|6|17|
|quick_check|ok|ok|
|fk_errors|0|0|
|expected_sha_match|true|true|
|sha before=after|true|true|

Phase2 SHA256: `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`。
Phase3 SHA256: `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`。

公開レシート：
- `exact_string_join_candidates=2`
- `semantic_cross_database_links_verified=0`
- `historical_A05_row_value_rule_run=HOLD`
- `scientific_adoption=HOLD`
- `D2_prod_connection=HOLD`
- `status=READONLY_SCHEMA_COUNTS_PASS_SEMANTIC_ID_HOLD`

**候補数の厳密な意味**：実装 `d1d_audit.py` はPhase2とPhase3の同名ID列ペアごとに `exact_string_matches` を算出し、比較した列ペアを `cross` へ追加する。公開レシート中の2は `len(cross)` であり、**非空文字列一致が2件、意味的なID連結が2件、あるいは2組がすべて有効とは意味しない**。実際の一致件数・列名の評価にはD1d_PUBLIC_EXACT_ID_CANDIDATES.csvの確認が必要。NULLや定義差も考慮し、原典/スコープに基づく意味的検証は未実施。

## 接続判断
正式2DBのMac実行と無変更性はUSER_REPORTED_PASS。既存連結情報は前工程D1/T5/T7と統合する余地があるが、独立した意味的Joinの確認はHOLD。D2の**正式原本に接続する**U01〜U03 Read AdapterおよびDB移行はHOLD。元DB・原単位・A05・EN01炭素評価・rc7/C2 Viewerに変更なし。公開集計CSVのみ将来の次ゲートに共有可能、PRIVATE ID資料はMacに保持する。
