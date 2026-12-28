# D1d 実Mac PUBLIC ID候補CSVの確認結果
2026-12-28 ｜ **EXACT_ID_OVERLAP_ZERO / SEMANTIC_BRIDGE_HOLD**

研究責任者がMacでD1dを実行後、公開用 `D1d_PUBLIC_EXACT_ID_CANDIDATES.csv`（2データ行）をアップロード。実バイトSHA256 `ffc9e5559234b506af1b04e437934ddae8d4f1b3cc9ab6f0a0a4ff53c825ec29` を照合。

|Phase2 column|Phase3 column|Phase2 distinct IDs|Phase3 distinct IDs|exact string matches|
|---|---|---:|---:|---:|
|query_rule.rule_id|calculation_rules.rule_id|1|18|**0**|
|query_rule.rule_id|coefficient_values.rule_id|1|16|**0**|

`exact_string_join_candidates=2` は同名列の比較ペアの数であり、**非空のID値の一致は両ペアとも0**。異なる目的のID空間の可能性があるため、同名の `rule_id` を自動JOINしない。これはDB破損やデータ欠落の証拠ではなく、異なるDB間の科学的・意味的な対応を立証していないことを示す。

## 判断
- `STRING_MATCH`: 0/2 pairs
- `SEMANTIC_LINKS_VERIFIED`: 0
- `CROSS_DB_JOIN_BY_SAME_RULE_ID`: NO-GO
- `EXPLICIT_BRIDGE_BY_DEFINITION_SCOPE_SOURCE`: separate design/review required
- `D2_PRODUCTION_CONNECTION`: HOLD
- Phase2辞書、Phase3原単位、旧A05 Value/Rule/Run、NDVI炭素評価、正式Viewer変更なし。

CSVは公開用集計で原ID値を含まない。PRIVATE実IDファイルはMac側に保持。D1d実機Consoleの検証結果とこのCSVの実測は区別して記録。