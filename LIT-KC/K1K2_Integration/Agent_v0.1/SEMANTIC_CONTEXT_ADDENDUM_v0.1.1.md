# K1×K2 意味論補遺 v0.1.1 — Place–Program–People と既存 Formula 設計
2026-12-27｜既往研究者判断・既存監査スクリプト照合。元の論文・DDLを再発見したと主張しない。

## 1. 既往研究者判断の回収
2026-12-23の研究責任者との既往議論では、Place–Program–People の **Program は広い意味を持つ**と確認され、イベント・活動・事業・サービス・施設利用プログラム・ネット上のイベント情報を含める方針が受け入れられている。Place は場所・施設・空間・環境、People は個人・組織・団体・参加者・利用者を含む。Program と Facility は同一概念でなく、Program は複数の Place/Facility に関わり得る。これらは**本工程で新規に意味を再定義する対象ではない**。

元のPlace–Program–People研究論文本文はこのAgent工程で直接取得できていないため、原論文に記載された全属性や厳密な語義の書誌確認は引き続き `ORIGINAL_TEXT_NOT_INSPECTED`。既往の研究者判断と原論文本文の直接照合を区別する。

## 2. Design03について新たに直接回収した二次証拠
Private Library原本 `LIT_KC_Mac_Audit_Agent.sh` を実取得。ファイル内の監査候補として `kc_variable`, `kc_formula`, `kc_formula_io`, `kc_formula_applicability`, `kc_external_key_bridge` の名称を直接確認した。これはDesign03の**提案スキーマ監査用スクリプトに残るテーブル名**であり、7テーブル全てのDDLを現物で確認したことにはならない。

既存 `calculation_rules` の `rule_id`、`source_observations` の `observation_id`、`applicability_rules` の対応を再利用し、必要な意味役割・式・版のブリッジだけを補う構想が同スクリプト内に記録されている。既存17表を置換しない。元SQLiteスキーマ現物やDesign03/T7の独立ソース検収はHOLD。

## 3. K1コンセプトクロスウォークへの影響
Program行は今後 `PREVIOUSLY_ACCEPTED_BROAD_SEMANTICS / ORIGINAL_TEXT_PENDING` と記録する。Place・Peopleも既往判断の範囲で同様に扱う。K1の関係候補11個について、今回の新しいedge定義そのものは引き続き `PROPOSED` であり研究責任者承認待ち。

本補遺はv0.1原本の追加証拠であって置換ではない。K2の12指標36系列・Value/Rule/RunのHOLD・G2科学的未承認・DB/Viewer無変更はすべて維持する。
