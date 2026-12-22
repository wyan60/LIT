# DM02-4 共通インターフェース契約設計 v0.1
2026-12-22｜設計案／未実装

## 基本方針
LITの承認済み3層構造 **L1 Tool / L2 Core / L3 Application** に、既存資産のIDと入出力契約を接続する。Phase1 GeoFM、Phase2空間解析、Phase3 ES評価は異なるMethod群として保持し、同じコードへの統合を強制しない。専門台帳を正本とし、Master Catalogは横断索引とする。

## 対象
[INTERFACE_MATRIX_v0.1.csv](INTERFACE_MATRIX_v0.1.csv) に13インターフェース候補を登録。対象は (1) GEE/Local/路線価ToolからData、(2) Data/Knowledge/原単位からComputation、(3) ComputationのTool実行・Run証跡、(4) ScenarioとViewer可視化・説明。既存資産の上書きなし。

## 共通Envelope（提案）
識別（`asset_id`, `version`）、媒体・アクセス（`locator`, `format`, `access/license`）、空間（`crs`, `grid_id`, `mask_id`, `spatial_unit_id`）、時間（`reference_year`, `period`）、意味（`method_id`, `indicator_id`, `coefficient_value_id`, `unit`, `denominator`）、演算（`run_id`, `config_ref`, `environment_ref`, `input_refs`, `output_refs`）、信頼性（`validation`, `scientific_approval`, `provenance_refs`）。全フィールドを全種類の転送で必須にするのではなく、転送契約ごとに最小必須を定義する。

### 対象別の責務境界
- **GEE** はL1の実体所在・計算環境。GEE Asset IDをL2 Dataから論理参照し、スクリプト・実行履歴はL2 Computationに登録。Code Editorの現在存在と権限は未検証。
- **路線価Tool** はL1独立ツール。路線価由来10m地価代理面はL2 Data、EC-01等の価格単位・原単位、期待利回りはL2原単位DB、評価式はComputationへ。通貨倍率・適用距離・利用条件のHOLDは継承。
- **原単位DB** は専門SQLite/台帳を正本。確認した現行`INDICATOR_CATALOG`は12行、`COEFFICIENT_VALUE_REGISTER_BASELINE`45行（値の存在は科学的承認ではない）。`item_id`、`coefficient_id`、`value_id`、地域・年・分母・単位・適用条件・科学承認を保持。Viewerのオンザフライ変更を基準原単位に書き戻さない。
- **Computation** はMethod / Implementation / Script / Run / Workflow / Computational Assetを参照。実行はL1 Toolが担う。Phase3 ES固有MethodはPhase2の空間Methodと併存。
- **Viewer** は診断・候補・承認済みを別状態で示し、基準シナリオとユーザー変更を区別。PR-03表示名は「露地畑作」、暫定状態は係数DB側で管理。

## Acceptance gates
[GATE_REGISTER_v0.1.csv](GATE_REGISTER_v0.1.csv) に10ゲートを提案。ID・版、CRS・格子・マスク、年度、単位・分母、科学的承認、公開権限、Run系譜、再利用可否、シナリオ分離、Viewer説明を検査する。条件不一致で停止または診断へ制限し、暗黙の補正・外挿をしない。

## 具体的な二つのデータフロー
**A. Phase1/2 景観**：GEE `projects/japan-landscape/assets/...` → Data Coreの版付き分類・Z03/10m → Phase2空間Method → 受入済みViewerへ。現在のGEE実体の読み取り・ID移行状態を確認するまでは原台帳の過去検証を現在のライブ検証と混同しない。

**B. Phase3 ES評価**：Road Price Toolkit v0.8.0凍結出力＋C11/Phase2の10m/Z03・GH候補 → Data Core → ES専用Method＋原単位Value ID＋適用規則 → 診断Run → 12指標のシナリオ出力 → Viewer説明。路線価単位・未承認原単位・GH分類感度を正式採用と表示しない。

## 非実施事項・残課題
この工程はインターフェース**設計**のみでありAPI、DB schema migration、Viewer連携、Tool実行、数値再計算は行わない。GEEライブ・Mac実体・全Runの回読は未実施。契約内の英語フィールド名は新規正本DBへの一律改名を要求しない；変換層で既存フィールドを利用する。全ゲートの試験実装は次工程。

## 参照
- [横断仕様v0.7](../../specifications/LIT_Cross_Phase_Specification_v0.7.md)
- [Phase境界 v0.2](../DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_REPORT_v0.2.md)
- [原単位専門台帳](../../LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv)
- [Master Catalog](../README.md)
