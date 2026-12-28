# D1 Agent委任仕様 v0.1 — 既存Knowledge Core／原単位Registryの非破壊接続監査
2026-12-28 | **HANDOFF_REGISTERED / AGENT_RUN_NOT_STARTED / RESEARCH_DIRECTOR_GATE**
## 目的・範囲
C3設計v1.0を起点に、Phase2 Knowledge Core原本とPhase3 ES原単位Registry・Design_03 Variable/Formula Registry・T5/T6照合結果を直接再利用し、**ID、PRAGMA、SHA、出典・適用条件の整合**を読取専用で監査する。既存DBを物理マージせず、U01一覧/U02詳細/U03来歴へ渡せる**Read API契約候補**と欠測/HOLD一覧を提出する。**D2 GUI実装には進まない**。
## 起動時資料（重複走査禁止）
1. `LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` を各一度読む。
2. 必要レコードのみ `ASSET_REGISTER.csv`, `LOCATION_REGISTER.csv`, `REFERENCE_REGISTER.csv`, `AUDIT_LOG.csv`, ES専門台帳から選択取得。Mac/Drive/ChatGPT Private Library/GitHubの既存所在を優先。
3. [C3 統合設計v1.0](TECHNICAL_DESIGN_JA.md) と [図版入りPDF](https://drive.google.com/file/d/1muhxLyXYlRxXYf6Joj8U5dpRL9s8dcFR/view) を受入済み**設計候補**として使用。
4. [Design_03 原仕様（Drive）](https://docs.google.com/document/d/14xYXyuu7M39lFpJ_n0MpC4WkGFRp2jCd/edit)、T6スキーマ整合監査報告（Drive file ID `1fBTodLmrenXBVwCaQr96gY7_eMJR4xyH`）、`LIT-KC/Design_16/G3_SCIENTIFIC_DECISION_PROVENANCE_20261227.md`、K1/K2ゲート記録を選択取得。過去報告を実DB現物確認と誤認しない。
5. 以前のT4/PR01実診断レシートとDesign13・Design15等の**既に検証済み原本**をSHAで再利用。出典不明・未アクセスを不存在と呼ばない。
## 実作業（A〜F）
A. **資産所在と真正性**。Phase2 Knowledge Core既存6表/関連規則とPhase3 Registry実体の候補パス・サイズ・SHA256・アーカイブ内部manifest・SQLite `quick_check` を読み取り専用で再照合。mac-only原本が接続不可なら `NOT_ACCESSED` とし、ユーザーに再アップロードを安易に求めない。参照用コピーはPrivateに保存。既存DBファイルを書き換えず、SQLite接続 `mode=ro` + `query_only=ON`。
B. **スキーマ対照**。`sqlite_master`、`PRAGMA table_info`, `foreign_key_list`, `index_list` を読み取って、Design03の7テーブル契約、既存Phase3 `evaluation_items→coefficient_definitions→coefficient_values/calculation_rules→coefficient_lineage→source_observations→source_artifacts→data_sources` および `applicability_rules`、T5 10表を比較。`TABLE_MATCH` /`COLUMN_MISMATCH` /`NOT_PRESENT` /`SOURCE_UNAVAILABLE` を分け、既存スキーマを勝手に改名・新設しない。
C. **ID・系譜橋渡し**。実際の `indicator_id` / `coefficient_id` / `value_id` / `rule_id` / `source_id` / `run_id` とVersion/SHAの参照関係を対象範囲で照合。`DOCUMENTED`/`LIVE_VERIFIED`/`HOLD` を厳格に分け、候補Bridgeを新規独立成果として生成。旧A05 392,877行の過去Value/Rule/Runは推定しない。36登録系列・12指標・27A05+9A07/A08の安定キー、NULL、元承認状態を保持。
D. **時間・空間・適用条件**。観測年、土地利用年、評価年、係数年、地域、景観区分、対象空間スケール・分母・単位・適用条件・根拠の出典年次を列別に分離。欠けた属性を自動補間しない。NDVI–PCAは景観解釈用、中間NDVI研究式をEN01炭素計算へ転用しない。
E. **U01〜U03読取専用API候補**。実DBと未検証の式を混ぜず、`GET /coefficients`, `GET /coefficients/{id}`, `GET /coefficients/{id}/provenance` 等の**提案契約**（外部公開APIやサービス実装ではない）。要求パラメータ、返却フィールド、リンク先stable IDs、`UNKNOWN`/`UNAVAILABLE`/承認状態、ページング、権限、エラー時fail-closed、参照キャッシュのsnapshot SHAを明示。U04〜U06の編集・承認は実装しない。
F. **テスト・成果保存**。再現コード、差分CSV、IDブリッジCSV、Schema対照CSV、元Asset/SHA、変換を行った場合はコピーのSHA、検査ログ、PASS/HOLD表、図・フロー図を含む技術報告MD/埋込HTML/閲覧可能PDF、マニフェスト・SHA256SUMS・ZIPを作成。図の数値・凡例は実データ由来のみ。GitHubには公開可能な集計と文書、Private実体・原台帳はDriveやPrivate Libraryに分離し、Master Catalog README/ASSET/LOCATION/AUDITに登録・再読取して停止。
## 検収ゲート
- `SOURCE_ACCESS`: 原本・コピー・監査ログ・未発見を区別できていること。
- `ID_LINEAGE`: 入力IDの既存参照と推定candidateを混同していないこと。
- `SCIENCE_AUTHORIZATION`: 提案候補や既往用途記録を新しい科学的承認として扱っていないこと。
- `WRITE_SAFETY`: 正本DB・正式Viewer・元A05・GISに書込みがないこと。
- `DELIVERABLE`: 図表入り日本語HTML+PDF+MD・CSV・検査コード・SHA・ZIPを直接回読検証できること。
## 明示禁止
新規原単位値・Formula係数の`ADOPTED`昇格、歴史的A05 row証拠の補完でっち上げ、Phase2原本の置換、K3モデルfit、Shadow移行、M01〜M06への反映、C2派生Viewerの本番化、外部本番認証、G4/G5・K4へ自動進行。**D1提出後、研究責任者ゲートで停止する。**
