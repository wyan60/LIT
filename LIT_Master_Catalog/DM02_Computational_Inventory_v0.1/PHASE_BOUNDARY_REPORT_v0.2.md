# DM02-3 Phase間の役割境界・再利用方針 v0.2
2026-12-22｜設計決定の記録（実装・科学的承認とは別）

## 人間判断
ユーザー確認：**Phase3はPhase2と研究・計算の性質が異なるため、計算コードの重複が少ないことは正常**。これを欠落・未移行の証拠と見なさない。Phase間は計算式の統合を強制せず、共有資産と依存関係を優先して管理する。

## Phaseの役割
| Phase | 主題 | 共通利用関係 |
|---|---|---|
| Phase1 | Landscape representation | Source data and derived landscape classification for Phase2 |
| Phase2 | Landscape intelligence platform | Uses Phase1 assets; provides spatial foundations for Phase3 |
| Phase3 ES | Application-specific ecosystem service evaluation | Uses shared core with new ES-specific method family; little code overlap expected |
| Cross phase | Stable shared infrastructure | REUSE via references; no forced unification of different scientific calculations |

## LIT三層への適用
- **L1 Tool**: GEE、Python/GDAL/DuckDB、路線価Toolkitは実行・取得の環境。各Tool自体のバージョンと入力契約を維持。
- **L2 Core**: Data Core、Knowledge Core、原単位DB、Computationの論理管理。異分野のMethod IDを無理に統合しない。ComputationはMethod/Implementation/Script/Run/Workflowとその適用条件を参照する。
- **L3 Application**: MapLibre Viewer、ES評価、将来Nexus等。アプリ固有の評価式・シナリオは独立。
- Phase3はPhase2の景観分類・Z03・空間演算結果を参照できるが、ESの原単位・推計式・経済性／生産性／環境性の計算能力はPhase3固有として維持。
- 同じ計算能力がGEE/ローカルで再実装された場合（Phase1↔Phase2）は、Method共有候補として比較を進める。4近傍混在と8近傍パッチのように規則が違えば別方法。
- **重複件数は品質指標ではない**。台帳のカバレッジは各Phaseの実体、版、依存、実行証拠から評価する。

## 保全・検証
既存の正式Script/Run/Workflow/Computational Asset台帳を改変しない。Phase2 v1.0の受入とPhase3 ESの診断・未承認を区別。今回の新規GIS処理・再計算なし。GEE実体およびMac operationsの現行実機確認、ES係数の科学的承認、API実装は対象外。

## 次の設計課題
1. **Cross-phase Interface Matrix**: Data ID、空間単位、時間、Method参照、原単位、出力の契約を列挙。
2. **Phase-specific Method families**: P1 GeoFM / P2 spatial / P3 ES という体系と必要時のみ共有する計算方法を定義。
3. **Dependency & provenance**: ES値から使用景観版・原単位版・Method版・Runと根拠に逆引き可能にする。
4. **Viewer scenario boundary**: 承認済基準シナリオと試行的オンザフライ変更を分離。

## 証拠
[Phase対照表](PHASE_BOUNDARY_MATRIX_v0.2.csv)、[方法・実装の前版](METHOD_ARCHITECTURE_REPORT_v0.1.md)、[再現性証拠](REPRODUCIBILITY_EVIDENCE_REPORT_v0.3.md)。設計方針はユーザーの2026-12-22承認を受けた。