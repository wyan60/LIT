# LIT識別子・名前空間の設計規則 v0.1

2026-12-25。工程ID、指標ID、評価変種ID、資料ID、ViewerモジュールID、表示ラベルは異なる名前空間にする。開発工程の A05 は指標ではない。K14 は既往Z03環境評価アーカイブの参照名であり、NID 2024提出版という公式外部文書とは別。EN02_K14はK14由来の既存評価変種。EN02_NIDはNID候補系列。両系列と2024 NIDの係数・表番号の紐付けは未確認。2012NIDの表示名と元source_label「2012教材」の一致も未検証。

**スキーマ**：ID、id_type、display_ja、原本出典、verification、構造化関係 subject/predicate/object、確認状態、変更履歴・権限。

Knowledge Coreは既存SQLiteのclass_dictionaryとindicator_dictionaryを保ち、この辞書は新たな来歴索引候補として追加するだけ。原A05値/係数/計算を変更しない。

公式資料：[環境省2024提出NID](https://www.env.go.jp/earth/ondanka/ghg-mrv/unfccc/2024unfccc_00001.html)。LIT参照：[A04報告](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/TECHNICAL_REPORT_JA.md)、[A05報告](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/TECHNICAL_REPORT_JA.md)。

Private Library正式ZIP `/LIT_R07_Private/Knowledge_ID_Dictionary/LIT-ID-ONTOLOGY-001_v0.1_20261225_PUBLIC.zip`：67識別子・44関係、CSV3件、図版SVG、図版入りHTML/MD、Manifest。ZIP 8,995 bytes SHA256 `7a24d74d6c76a0629088649a086150c6b013dfa011474cd021a0ebece02102ac`。CRC・6原本ファイルSHA一致。実A05の最終value_id/rule_id/run_id関係はHOLD。
