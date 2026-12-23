# LIT 横断システム開発仕様 v0.8 — 共通シェル・LIT-AE/ES・資産・知識・演算統合
2026-12-23｜v0.7の全条項を継承しP6-04正式構成を追加｜設計確定と実装状態を分離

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

---

## 10. 2026-12-23 正式改訂：LITプラットフォーム・二つの独立Viewer（D76–D89）

本章は研究責任者が決定した構成を横断仕様へ編入する。以前の「単一Viewerへ二分類体系を統合する」案より**本章を優先**する。従前のv0.7のData/Knowledge/Computation/RunとD01–D75は維持する。本章の設計承認は機能実装や科学的採用を意味しない。

### 10.1 正式名称と全体アーキテクチャ

| 役割 | 正式表示名 | 旧称・相当資産 | 主たる分類 | 実装・運用境界 |
|---|---|---|---|---|
| 共通入口 | **LIT** | 共通プラットフォーム | なし | ナビゲーション・共通契約を担当 |
| 景観研究 | **LIT-AE** | 旧LIT 1、Phase2 Local Research Edition | **AE景観15区分** | 既存MapLibre Viewerを保全 |
| ES評価 | **LIT-ES** | ES-M02 A02〜A06等を接続 | **土地利用景観16区分** | 独立MapLibre Viewerとして追加 |
| 将来 | LIT-Nexus等（仮称） | 未着手 | 応用別 | 追加の独立Viewerとして検討 |

LIT-AEとLIT-ESは同じ分類の新旧版ではない。各Viewerは独立アプリ・独立URL・独立状態を持ち、地図Canvas、Inspector、固有の分析・シナリオを混ぜない。共通シェルは入口・ナビゲーションだけを軽量に提供する。

### 10.2 追加設計要求

| ID | 正式な要件 |
|---|---|
| D76 | **Shared Shell**：共通LIT入口＋ナビゲーションと独立Viewerを採用。巨大な単一画面への再実装を前提としない。 |
| D77 | **Naming**：旧LIT 1の表示名はLIT-AE。旧ID/DB/パス/Release/歴史記録は改名しない。 |
| D78 | **Classification isolation**：LIT-AE=AE景観15区分、LIT-ES=土地利用景観16区分。独立system_id/version/codeで管理する。 |
| D79 | **MapLibre inheritance**：LIT-ESはLIT-AEの地図・ズーム・凡例・Z03・10mセル選択・Inspectorの既存実装を別版として継承し、ES16を基底地図にする。 |
| D80 | **Independent releases**：Viewerごとにコード・データ・設定・正本・動作受入を独立管理し、既存Phase2正式Releaseを上書きしない。 |
| D81 | **Selective sharing**：Data/Knowledge/Computation/Catalog/Tool/係数DBの共有は契約レベルで必要な機能のみ。固有方法・用語・UIは分離する。 |
| D82 | **Crosswalk gate**：15→16の番号一致・名称一致による暗黙対応は禁止。必要時だけ来歴・検証状態付きCrosswalkを参照する。 |
| D83 | **Viewer switching**：初期は同一ブラウザ内の通常URL遷移・直リンク・戻る進む。Canvas/SPAの常時切替やiframeを必須としない。 |
| D84 | **Optional context transfer**：座標・site・Z03等の確認済み空間参照のみ後続段階で受渡し、移動先の分類は移動先のデータから取得。機微情報や係数状態は暗黙転送しない。 |
| D85 | **ES evaluation reuse**：A02 16区分候補GIS、A05 12指標・27変種評価UIと状態表示、A03/A04/A06の診断計算を再利用。A05 Canvasそのものを基本地図にはしない。 |
| D86 | **Coefficient/scenario safety**：原単位変更は正式値更新と分離したScenarioOverrideで扱い、計算Run/出典/警告/適用条件を追跡。 |
| D87 | **Report lineage**：GEE ExplorerのZ03レポート・CSVをLIT-AEへ回収確認。PDFはGEE時代に実現できず延期した独立F55として、HTML/CSVと別受入。 |
| D88 | **Evidence-gated work**：既存55機能のREUSE/RECOVER/UPDATE/NEW/HOLD判定、正式ReleaseやPrivate ES実体の回収を実装より先に行う。 |
| D89 | **Acceptance separation**：技術的動作、原データ一致、科学的分類・原単位承認、公開・別ホスト受入を別々のゲートとする。 |

### 10.3 LIT-ES Viewerの最小構成

- **地図基盤**：LIT-AE既存MapLibre/Proj4/グリッド選択機能を継承し、別appへ導入。
- **基底地図**：ES-A02土地利用景観16区分。既存GH50/GH75は候補シナリオであり、どちらかの科学的正式採用を意味しない。
- **空間参照**：固定10m/ROI/CRS/row-col、Z03、選択点とセル中心を別属性として管理。元データに依存する精度・マスク・版を確認。
- **評価パネル**：A05で既に保存した12指標・27変種、Z03/同質景観単位、欠測・非該当・保留ステータスを再利用。
- **原単位・シナリオ**：定義/分母/年次/地域/出典/Runを表示してから変更UI・ScenarioOverride・計算gateへ進む。現時点で動作済みとしない。
- **知識/AI**：DM02の地図・図表・部分KG・解釈・根拠履歴の5表現は各Viewer内で必要に応じ連動。AIが未検証の関係や値を承認しない。

### 10.4 実装済みと未実装の境界

| 内容 | 現時点の根拠状態 |
|---|---|
| LIT-AE MapLibreの全域/分類切替/Z03/不透明度/セル/座標 | ENV-07f1利用者ブラウザ7項目受入、Phase2 Local Research Editionは藤沢・同一Mac限定正式承認 |
| LIT-AEのData/Knowledge/Computationと任意領域 | Phase2 Reports II〜IVの限定数値実測・運用証拠 |
| GEE Z03レポートとCSV | Explorer β v13実コードあり。PDF印刷統合は延期。現在のPhase2最終Release内の同機能は要RECOVER |
| LIT-ES ES16地図データ | A02のGH50/GH75候補GISは台帳登録。Private GIS実体の現在の再回読・科学承認は未完 |
| A05評価Viewerと評価結果 | 実コード・Run/保存SHA記録あり。Canvas版の実ブラウザ描画未受入。MapLibre統合未実装 |
| Knowledge Core→EN03 | 2026-12-23 Mac実DB＋実ES台帳で診断Contextのread-only縦断PASS。実Viewer選択や科学承認は未実施 |
| 共通シェル/URL切替、LIT-ES MapLibre、ES原単位編集、PDF出力 | **設計承認のみ。実装・ブラウザ受入未実施** |

### 10.5 実装工程・マイルストーン

正本：`roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/STAGE_REGISTER.csv`。**13工程**（R00–R11にR02Nを追加）。

- **R00**：Phase2最終Release（07f2/07f3/API）とES A02/A05の登録済みPrivate資産を読取専用で回収照合。
- **R01–R03**：ES16基底地図→独立MapLibre→A05評価12指標連動（初期実動作M1）。
- **R02N**：R02後、共通シェルとLIT-AE/LIT-ES切替を通常URLで実装。R03と並行可。
- **R04**：LIT-AEのGEEレポート/CSV継承差分の検査・回復。R00後に並行可。
- **R05–R07**：係数のMission・出典・ScenarioOverride・計算Run、空間分析/プロフィールを段階接続。
- **R08–R09**：LIT-AE/ESのレポート、PDF独立ゲート、KG/AI対話を追加。
- **R10**：Viewer別実ブラウザ・数値回帰・署名・再読込/戻る・非破壊・根拠を総合受入。共通シェルR02Nも確認する。
- **R11**：他地域、別ホスト、外部公開・権限・復旧などは別HOLD。

### 10.6 追加受入条件（提案）

| ID | 受入条件 |
|---|---|
| P6-T13 | LIT-AEの受入済み動作とPhase2正本SHAが不変である。 |
| P6-T14 | LIT-ES独立Viewerの基底地図はES16であり、分類version・NoData・GHシナリオが選択Inspectorで識別できる。 |
| P6-T15 | 共通シェルから各Viewerを開き、直接URL・戻る/進む/再読込が正しく動く。 |
| P6-T16 | 両Viewerで独立Contextを維持。任意引継ぎ時も15と16の分類コードを無断joinしない。 |
| P6-T17 | ES選択位置とA05の12指標/27変種/欠測/ステータス/Runが既存結果と一致する。 |
| P6-T18 | 原単位変更がScenarioOverrideに隔離され、正式DBに自動書込みされない。 |
| P6-T19 | GEEレポート/CSV回収とPDF出力を別受入とし、PDF未達でも前者の完了を妨げない。 |
| P6-T20 | 実装前の資産回収と作業後のmanifest/検証/HTML図版/台帳更新を実施する。 |

### 10.7 バージョン移行と参照

- v0.7のD61–D75、DM-T01–09とR1–R4再現性水準を保持。
- 旧Phase2技術仕様v0.5は**歴史原本**であり、そこに書かれた候補（Cesium/Graph DB/フルAI/他サイト等）を実装済みと解釈しない。
- 分類体系の決定：`specifications/LIT_Phase3_Classification_System_Decision_v1.0.md`。
- 二Viewer地図設計：`specifications/LIT_Phase3_P6-04_ES_MapLibre_Inheritance_v0.3.md`。
- シェルと命名：`specifications/LIT_Phase3_P6-04_Shared_Shell_and_Naming_v1.0.md`。
- 55機能比較：`specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/FUNCTION_COMPARISON_REGISTER_v0.1.csv`。
- 工程：`roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/STAGE_REGISTER.csv`。
- 本v0.8は改訂仕様の保存であり、新規Viewer・共有シェル・分類Crosswalkの実装完了を示さない。
