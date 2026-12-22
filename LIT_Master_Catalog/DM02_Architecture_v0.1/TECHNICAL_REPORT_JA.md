# DM02-1 Architecture Asset Matrix — 初期棚卸し v0.1
2026-12-22 | status: design/inventory, not implementation acceptance

## 目的と決定
LITを **L1 Tool / L2 Core / L3 Application** として整理する。L2は Data / Knowledge / Coefficient DB / Computation の4機能。L1のGEEはクラウド計算・データ保管プラットフォーム、Road Price Map Toolkitは独立処理Tool。GEE上の実体を無理に複製せず、GEE Asset IDをL2 Dataから参照し、スクリプト・実行情報をL2 Computationで登録する。L3はViewer、ES等の応用。Phase2 v0.5の既存レイヤーを置換するのではなく横断整理のビューとする。

## 参照（対象を選択して確認）
- Master Catalog README / MANAGEMENT_POLICY v0.2 / ASSET_REGISTER / CATALOG_REGISTER / Script / Run / Workflow / Computational Asset registers（現在の登録行数 209 / 176 / 38 / 77、版履歴を含む）。
- Phase1: [GEE Asset Catalog v01](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-07_Reports/data/LIT-P1-07_Asset_Catalog_v01.json)。景観ラスタ ID `projects/japan-landscape/assets/LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01`、基準 173262 矩形/167245 有効、Z03 32ゾーン。Z01画像の現行IDはカタログでも未確定。
- Phase2: [Technical Specification v0.5](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/01_specifications/LIT_Phase2_Technical_Specification_v0.5.md)、Mac正式releaseへの登録所在（実体未回読）。
- Phase3: [ES specialist catalog](https://github.com/wyan60/LIT/tree/main/LIT_Phase3_ES/evidence_catalog)、[Road Price Tool Contract](https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/tool/TOOL_CONTRACT.md)、[DM01 cross-phase v0.7](https://github.com/wyan60/LIT/blob/main/specifications/LIT_Cross_Phase_Specification_v0.7.md)。

## Architecture Asset Matrix
| ID | Layer | 対象 | 管理・検証状態 | 次の行動 |
|---|---|---|---|---|
| DM02-01 | L1 | GEE cloud tool (Phase1) | asset_metadata_recorded | HOLD |
| DM02-02 | L1 | Local Python/GDAL/DuckDB (Phase2) | specification_and_release_index | REGISTER |
| DM02-03 | L1 | Road Price Map Toolkit (Phase3) | historical_execution_indexed_diagnostic | REUSE |
| DM02-04 | L2 Data | Phase1 landscape raster and 10m grid (Phase1) | registered_historical_no_live_read | REUSE |
| DM02-05 | L2 Data | Phase1 Z03 statistics and tables (Phase1) | registered_historical_no_live_read | REUSE |
| DM02-06 | L2 Data | Phase2 local site package and spatial indexes (Phase2) | release_acceptance_recorded | REGISTER |
| DM02-07 | L2 Data | Phase3 road-price proxy surface (Phase3) | frozen_diagnostic_not_formal_price | REUSE |
| DM02-08 | L2 Knowledge | Concept, claim, evidence, decision (Phase2/3) | specification_and_evidence_recorded | REGISTER |
| DM02-09 | L2 Coefficient | ES coefficient registry and candidate values (Phase3) | specialist_registry_confirmed | REUSE |
| DM02-10 | L2 Computation | Script/Run/Workflow/Computational Asset (Phase3) | indexed_es_m02_history | REGISTER |
| DM02-11 | L3 Application | GEE Phase1 Viewer and profile (Phase1) | historical_catalog_only | HOLD |
| DM02-12 | L3 Application | MapLibre Phase2 Viewer (Phase2) | released_local_research | REUSE |
| DM02-13 | L3 Application | ES integrated diagnostic Viewer/scenarios (Phase3) | diagnostic_only_browsertest_pending | HOLD |

CSV正本参照：[ARCHITECTURE_ASSET_MATRIX.csv](ARCHITECTURE_ASSET_MATRIX.csv)。本表は調査対象13行の初期整理であり、全資産の網羅ではない。

## 計算資産の管理方針
**Script** は実体コードと版、**Run** は入力/設定/実行環境/ログ/出力、**Workflow** は採用・失敗を含む依存関係、**Computational Asset** は検証付きの再利用計算能力。GEEスクリプトはGEE実行環境にあり、GitHubに保存された写しだけで実在・再現性を保証しない。Phase1 GEE Scripts、Phase2 operationsのコード/依存は次工程で選択照合する。再計算を行わず既存登録のREUSEを優先。

## 原単位DB
12指標、ベースライン値45行、K18u研究候補249行を専門台帳に保持。単位・分母・地域・年度・原典・統計処理・品質と、承認状態を別軸で管理。Viewerの変更は基準DBへ直接書き込まず、シナリオのoverrideとして保持する。土地価格の空間面はL2 Data、期待収益率など評価係数はL2 Coefficient、演算規則はL2 Computationと区分する。

## 決定・未確認・制限
- **設計承認**：L1/GEE、L2の4機能、L3 Application。Toolを疎結合で運用。
- **カタログ確認のみ**：今回のGitHub読み取りはGEE、Mac、Drive実データへの直接接続検証ではない。
- **保留**：GEE Assetの現在存在/権限、Phase1スクリプト全数、Phase2 operationsの演算実体全数、単位・ライセンス・科学的承認、ブラウザ実機受入、DM-T08/T09。
- GEEという実体保管・実行先を追加認識するが、GitHub/Mac/Driveの正式管理責務と混同しない。外部サービスへのアクセス権限・利用条件は要確認。

## 次工程
DM02-2でPhase1 GEE実コードとPhase2 operations/Releaseの計算資産候補を段階的に確認。復元できない履歴は後補版とし当時の原本と偽らない。リンク/レンダリング/ファイル実体の回読を別に記録する。
