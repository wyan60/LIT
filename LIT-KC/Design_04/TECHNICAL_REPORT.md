# LIT Knowledge Core Design_04 v0.1 — 既存SQLite原本のRead-only監査契約とID連結ゲート
2026-12-26 | asset_id=LIT-KC-DESIGN-04-001 | 設計・合成検証完了 / 原本照合HOLD

## 1. 要旨
Design_03を継承して、現存する景観Knowledge Core・空間規則DB・Phase3 ES原単位DBを単一の新DBに置換せず、実SQLiteの読み取り専用検査によって参照ID・外部キー・版・出典・Run系譜を実証してから接続する。**本工程では正式Mac上の原本SQLiteバイト列は入手できず、実物PRAGMA監査は未実施。** 既存監査ログの記載と直接検証を混同しない。

## 2. 確認に使った原典と証拠の水準
- Master Catalog READMEとMANAGEMENT_POLICY、LOCATION_REGISTER、Design_03、Design_02をGitHubから回読。
- Libraryに保存された2026-12-20のSQLite一覧ログからPhase2藤沢 `lit_fujisawa_knowledge.sqlite` の212,992 bytes・integrity ok・既知の表と行数、`lit_spatial_rules_v01.sqlite` 28,672 bytes・integrity okを確認。**既往ログの記録**であり今回の再実行ではない。
- Phase2 Knowledge Coreの記録：class_dictionary=30、indicator_dictionary=85、class_indicator_candidate=1,275、source_document=4、metric_validation=85、query_rule=1。
- Phase2 spatial rulesの記録：spatial_rule=11、source_evidence=13、registry_metadata=10。
- Phase3 `lit_coefficient_registry_v02.sqlite` の前後同一性とSHA256 `a0dc51193d8f7eef765ca186dd25304c9d323a7882ed0f2120e56bfcea291db5` は既往SCIENTIFIC_AUDIT.htmlに記録される。今回再計算したSHAではない。
- 別の2026-12-18ログには別のKnowledge SQLiteスナップショットSHAが現れる。**同名のDBや同じスキーマでも、SHA一致を確認するまで原本と同一と判定しない。**
- Google Driveは両DBの正確なファイル名で検索したが、直接取得可能な実体は発見できなかった。Mac上のファイルパスは記録あり。**アクセス未達 ≠ 原本不存在。**

## 3. ID連結・非破壊アクセスのゲート
| 対象 | Design_03/02へ橋渡し | 現時点の証拠 | 実体検証が必要な項目 |
|---|---|---|---|
| Phase2 class_dictionary | class_system + class_id | 既往監査スキーマ | exact DB SHA、区分版、コード範囲 |
| Phase2 indicator_dictionary | metric_id | 既往監査スキーマ | metric_id集合、単位と分母 |
| Phase2 spatial_rule | rule_id | 既往監査スキーマ | 対応するsource_evidenceと版 |
| Phase3 evaluation_items | item_id | ESカタログ定義 | 実テーブル・値域・版 |
| Phase3 coefficient_values | value_id / coefficient_id / rule_id | 登録CSVと資料系譜 | 実DB行、外部キー、状態、原典 |
| Phase3 source/data | source_id / observation_id / artifact_id | 公開カタログ・系譜図 | 実DBの欠損・許諾・整合 |
| A05評価結果 | value_id / rule_id / run_id | 未確定 | 結果1行からのエンドツーエンド証明 |
| Design_03 kc_external_key_bridge | kc_kind / kc_ref → external_key | 合成テストのみ | LIVE_VERIFIEDは実原本確認後 |

## 4. 監査契約の実装（read_only_schema_audit.py）
入力は利用者が所在と版を特定したSQLite原本。`file:...?...mode=ro&immutable=1` と `PRAGMA query_only=ON` を使用。監査開始前に原本ファイルSHA256、バイト長を取得し、PRAGMA quick_check、foreign_key_check、table_info、foreign_key_list、テーブル行数、sqlite_master定義をJSONに記録。**入力DBにはALTER/UPDATE/INSERT/DELETEを行わない。** WAL中の活動中DBのimmutableコピーを監査してはならない。必要なら安全に停止してから固定されたスナップショットを使用する。

## 5. 合成試験
独立したメモリ／一時領域の合成DBに対して：原本バイト不変、quick_check ok、外部キーエラー0、テーブル数の取得、外部キー検出、行数取得、存在しない原本の停止の7件を実行し **7/7 PASS**。本試験はPhase2/Phase3実原本の整合性や科学的承認の証明ではない。

## 6. 実DBでの検収チェックリスト
(1) Master Catalog所在と候補実体のSHA・バイト長照合、(2) スナップショットの静止性と利用権限の確認、(3) quick_check / FK check、(4) table_info / foreign_key_list の既往ログとの差分、(5) class/indicator/value/rule/source IDの一意性、(6) ES公開カタログ45件との内容照合、(7) A05成果行のvalue_id-rule_id-run_id追跡、(8) 新BridgeでDOCUMENTED→LIVE_VERIFIEDへの昇格は個別に審査、(9) 影響グラフの閉路・式一意選択と単位/分母の整合、(10) 改訂ログと研究責任者承認。

## 7. 実行境界と次ゲート
本段階で確認したのは、**直接取得可能なコードと既往監査資料、および合成スクリプトの挙動**。正式DBの現物検収、A05の実系譜、外部監視・本番再計算・Viewer接続はHOLD。元SQLiteや正式値は改変していない。Design_04の設計検収で停止し、接続可能な実原本の特定後に独立ゲートで検査する。
