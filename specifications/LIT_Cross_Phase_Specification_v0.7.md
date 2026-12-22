# LIT 横断システム開発仕様 v0.7 — 資産・知識・演算統合補遺
2026-12-22｜DM01｜設計方針・実装候補

## 0. 位置付け
[Phase2技術仕様 v0.5](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/01_specifications/LIT_Phase2_Technical_Specification_v0.5.md) の横断的補遺。D01–D60、Phase2受入結果、既存実装を変更しない。既存仕様のKnowledge Core、Geo Data Core、Execution、Data Access Layer、A1–A3を拡張する。四体系の統合方向は2026-12-22の議論に基づく。以下の詳細ID・契約・試験は提案であり実装済みではない。

## 1. 追加設計要件
| ID | 要件 |
|---|---|
| D61 | Catalog-first：起動時に軽量入口と規程を参照し、必要レコードのみ検索 |
| D62 | Semantic modularity：小さな上位概念と分野別オントロジー、版付き対応関係 |
| D63 | Evidence-linked knowledge：主張・根拠・適用条件・反証・人間判断を分離 |
| D64 | Computational assets：検証済み演算・モデル・環境を安定IDで登録 |
| D65 | Executable knowledge：評価方法から入力資源・演算契約へ接続 |
| D66 | Selective retrieval：全件走査を避け、検索範囲・取得件数・トークンを計測 |
| D67 | Provenance loop：実行結果・検証・判断をrun IDで各体系へ還元 |
| D68 | Controlled execution：権限・版・単位・CRS・時間・適用条件を事前検査 |
| D69 | Human approval：AI提案と承認済み知識・係数・公開を区別 |
| D70 | Portability：既存SQLite/DuckDB/Parquet/APIを活用し専用基盤は必要性に応じ追加 |

## 2. 論理構成
Human/Agent → Ontology（問いの構造化）→ Knowledge Graph（方法・根拠）→ Catalog（資源解決）＋ Computation（実行）→ 結果・検証 → 各体系へ還元。これは既存のA1発見・A2解読・A3統合を支える横断基盤でありUIやGeo Data Coreを置換しない。

## 3. 最小契約（提案）
| 実体 | 最小属性 |
|---|---|
| Concept | concept_id, version, definition, domain, relations, constraints |
| Claim | claim_id, revision, subject, predicate, object, evidence_ids, applicability, review_status |
| Asset | asset_id, version, type, locator, checksum, access, verification |
| Method | method_id, version, concept_ids, claim_ids, coefficient_ids, computation_ids, applicability |
| Computation | computation_id, version, code_asset_id, entrypoint, input_schema, output_schema, parameters, units, CRS, environment_id, tests, status |
| Run | run_id, method_version, computation_version, input_versions, parameters, environment, output_ids, logs, validation |

関係型の例：requires、implements、supported_by、derived_from、applies_to、produced_by、validated_by。資源の所在と意味関係を分離し、参照整合性を監査する。秘密情報を台帳に格納しない。演算の自動合成は入力出力契約と適用条件を検査した場合に限る。

## 4. 演算資産台帳
初期候補はGeoFM/PCA、地形、空間構造、任意領域集計、座標変換、ES評価、将来Nexus。既存コード・試験・実行環境を確認してから登録し、候補と実証済みを区別する。台帳の最小項目は上記Computation契約。コードを再生成する前に既存演算を検索する。

## 5. 段階実装
現行Phase3 ESを優先。ES-M02を四体系接続の試験例とし、既存の指標・係数・原典・計算規則のIDを維持する。ES完了時にLandscape/ESの概念対応を整理。Nexus開始時に上位オントロジーを設計し、施設・資源フロー・空間単位を拡張。複数地域で検索・推論・再利用を検証する。RDF/OWL等の採用は相互運用・推論要件に基づき判断する。

## 6. 追加受入試験（提案）
| ID | 合格条件 |
|---|---|
| DM-T01 | 新規チャットが自発的に入口を参照し結果を報告 |
| DM-T02 | 対象資産を選択検索し全件走査を避ける |
| DM-T03 | 概念→方法→原典・データ・演算をIDで追跡 |
| DM-T04 | 既存演算を版付き入力で再実行し基準結果と照合 |
| DM-T05 | 単位・CRS・版・権限・適用条件の不整合で停止 |
| DM-T06 | 結果から入力・コード・環境・判断へ逆引き |
| DM-T07 | 検索件数・トークン・再利用率を計測し基準を設定 |

現時点でDM-T01〜07の一括受入は未実施。Phase2の既存合格を取り消さない。
## 7. 根拠
[DM01技術報告](../reports/DM01_Asset_Knowledge_Computation_Report_v1.1.md)・[管理規程](../LIT_Master_Catalog/MANAGEMENT_POLICY.md)。

## 8. 演算過程の再現性（2026-12-22 追加設計方針）
最終パッケージのみでは研究開発過程の再現性を保証できない。途中のAI生成スクリプト、SQL、GEEコード、シェルコマンド、手動操作、修正、失敗と採否を実行記録に結び付ける。既存Phase2 operationsは保存するが、全スクリプトの所在・再実行性は未監査。

| ID | 追加要件 |
|---|---|
| D71 | Script capture：実行前に実際のコードを保存し、修正は別版とする。未保存の対話内コードも実行時に捕捉する |
| D72 | Run lineage：入力版・コード版・環境・パラメータ・出力・ログ・終了状態・判断をrun_idで結ぶ |
| D73 | Workflow lineage：run間の依存関係と採用経路を記録し、原資料から成果まで追跡可能にする |
| D74 | Experimental retention：失敗・棄却・中間成果を区別し、研究上重要な判断根拠を保持する。全一時ファイルの永久保存を要求しない |
| D75 | Promotion：検証済みスクリプトを再利用可能な演算資産へ昇格し、元runとの関係を維持する |

再現性水準（提案）：R1 保存結果の確認、R2 保存コードの再実行、R3 原資料からの処理系列再現、R4 試行錯誤と判断の追跡。R4はLLMの同一出力を保証する意味ではない。外部サービスの版・非決定性・手動処理・許諾制約を明記する。

追加受入案 DM-T08：代表工程について保存コードとrun manifestから再実行し、事前定義した許容差で出力を照合。DM-T09：採用結果から途中スクリプト、入力、判断、失敗・棄却記録へ逆引きする。現時点では未実施。既存operationsを削除せず、今後のES工程で先行適用する。

## 9. 運用契約と登録（追加）
D71–D75を今後の新規実行に適用する。実行前にscripts/へ保存、実行後にruns/へmanifestとログ、validation/へ検証、DECISIONS.mdへ採否を記録する。修正は別版。既存の専門台帳を正本とし、マスター台帳は参照索引とする。
- Script: script_id, version, stage_id, code_locator, checksum, language, status
- Run: run_id, script_id, script_version, input_refs, config_ref, environment_ref, output_refs, log_ref, exit_status, parent_run_ids, decision_ref, validation_status
- Workflow: workflow_id, version, ordered_run_refs, dependency_ref, acceptance_ref, status
- Computation: 第3節の契約に加え origin_workflow_ref を保持する。
登録先はMaster CatalogのSCRIPT_REGISTER.csv、RUN_REGISTER.csv、WORKFLOW_REGISTER.csv、COMPUTATIONAL_ASSET_REGISTER.csv。詳細manifestは工程側に置く。初期台帳は空のスキーマであり、実体確認後に登録する。旧版v0.6を保存し、本補遺v0.7を後続設計の参照版とする。
