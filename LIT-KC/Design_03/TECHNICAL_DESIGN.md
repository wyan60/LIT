# LIT Knowledge Core — Design_03 v0.1
## 既存Knowledge Coreのスキーマ照合とVariable / Formula Registryの非破壊統合案
2026-12-26 | 設計・合成契約検証 | 研究責任者ゲートHOLD

### 1. 調査対象と確度
GitHubのMaster Catalog管理規程・Design_01 / Design_02・ES原単位カタログ・DB生成スクリプト、LibraryのPhase2 SQLiteスキーマ監査ログ、ENV-07c1移行スクリプトを回読した。**実Mac上の正本SQLiteバイト列は未取得**。以下の「既存DBスキーマ」は、実物を直接PRAGMAした結果ではなく、既往の監査ログ・コードに根拠を持つ記録である。

### 2. 二つの既存知識系列を維持する
| 系列 | 確認したスキーマ・規模 | 役割 | 今回の対応 |
|---|---|---|---|
| Phase2 藤沢景観Knowledge Core | class_dictionary 30、indicator_dictionary 85、class_indicator_candidate 1,275、source_document 4（既往記録）；他にmetric_validation 85、query_rule 1などの記録 | 景観・指標辞書、空間計算、検証と出典 | 参照IDを保持。新DBで再定義しない |
| Phase2 spatial rules | spatial_rule 11、source_evidence 13、registry_metadata 10（既往ログ） | 演算条件・原典系譜 | rule_idと証拠参照を継承 |
| Phase3 LIT-ES coefficient registry | evaluation_items → coefficient_definitions → coefficient_values / calculation_rules → coefficient_lineage → source_observations → source_artifacts → data_sources、およびapplicability_rules | 評価原単位、適用範囲、根拠 | 既存value_id/rule_id維持 |
| Phase3 公開統合検索用DB | 12 indicators、45 baseline、249 research candidates、16 sources、12 transfer profiles（生成スクリプト定義） | 検索・候補管理。学術承認とは別 | 参照専用。正式マスターと同一視しない |
| Design_02（提案） | External Watch / Revision / Trigger / Dependency / Plan / Decision / Run Request の7テーブル | 外界変化から採否までの管理 | 変更せずDesign_03から連携 |

### 3. 設計結論
**既存DBの統合・移行を先に行わない。** 各系列のstable IDを参照する外部レジストリとしてVariable / Formulaを追加し、実DBの連結キーは原本のPRAGMAと外部キー検証後に確定する。`kc_external_key_bridge.evidence_status` は DOCUMENTED / LIVE_VERIFIED / HOLD を区別する。

### 4. 追加提案スキーマ（7テーブル）
| テーブル | 保持する情報 | 既存契約とのつながり |
|---|---|---|
| kc_variable | 変数の意味、単位、時点、スケール、元資産 | Data Core、indicator_dictionary |
| kc_formula | 式ID/版、目的変数、出力単位、status | calculation_rules、coefficient_definitions |
| kc_formula_io | INPUT / OUTPUT（変数の役割はモデル依存） | Formula Registry |
| kc_formula_applicability | 景観、地域、時点、分母、優先度、承認状態 | applicability_rules |
| kc_formula_asset_binding | 変数と資産ID、版、SHA、格子、観測年 | Master Catalog / Data Core |
| kc_model_dependency | 推計→推計、較正・検証などのモデル間関係 | Design_02 Dependency Graph |
| kc_external_key_bridge | 既存DBのキーと新レジストリIDの対応、検証状態 | 旧value_id / rule_id / source_idなど |

関数型原単位は選択肢の一つである。EC01は路線価由来の相対価格面をそのまま利用し、地価形成の回帰を新設しない。EN01のNDVI説明モデルM2aは中間変数のモデルであり、炭素係数ではない。

### 5. Design_02との連結・実行条件
EXTERNAL更新検知→出典版の候補化→影響分析→適用条件・式版の照合→診断Run（必要時・別承認）→研究責任者採否→正式Runという系譜を継承する。
- `ADOPT`判断IDの存在だけで権限検証が済んだとしない。判断状態、判断者、版、適用対象と一致する必要がある。
- 同一SHA・同一式・同一入力条件なら既存RunをREUSE。出典のメタデータのみ変更では数値再計算しない。
- 計算依存は有向非循環を原則とし、閉路検査・式の一意選択・単位整合は実行計画エンジンの別テストで行う。
- 学術判断の改訂循環と一回の数値計算の依存循環を混同しない。

### 6. 合成検証（実DBとは独立）
新しいSQLをメモリ内SQLiteへ適用し、7テーブル生成、integrity、M2a中間目的変数、未登録目的変数拒否、不正IO役割拒否、未承認の適用条件HOLD、旧キーBridgeのDOCUMENTED状態の7条件を確認。**すべてPASS**。これは正式Mac DBとDesign_02の7テーブルの連結試験ではない。

### 7. 未検証・検収ゲート
- Mac上のPhase2とES正式SQLiteの現物SHA・PRAGMA table_info/foreign_key_list・readonly quick_check：**HOLD**
- A05結果行における`value_id / rule_id / run_id`の連結立証：**HOLD**
- 式出力単位、分母、地域・時点・景観に対する式の一意解決：**HOLD**
- 認証済み研究責任者の採用権限、計算閉路、診断Runと正式Runの境界：**HOLD**
- 実データ再計算・外部Watch巡回・正式Viewer更新：**未実施**

この設計は非破壊・設計専用。既存DB・EN01・EC01価格面・Viewerは変更していない。

### 8. 次の工程案
Design_04では原本が直接アクセス可能な場合に限り読取専用スキーマ比較とキー整合を実施する。確認できない場合、文書上の差分表を作成して実体検証HOLDを維持し、開発を強行しない。研究責任者の検収で停止する。
