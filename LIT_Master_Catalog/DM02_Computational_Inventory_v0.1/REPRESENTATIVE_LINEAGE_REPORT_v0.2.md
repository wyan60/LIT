# DM02-2 代表計算6工程のコード・証跡照合 v0.2
2026-12-22。前版v0.1の100コード所在台帳を保持し、6工程を選択的に深掘り。既存処理を再実行しない。

## 結論
Phase1 GEEで景観区分最終監査、Z00/Z03構成・多様性、4近傍隣接。Phase2ローカルで構成・多様性再現、任意ポリゴン、MapLibre配信の実コードをGitHubから読み取った。**同じ計算能力が異なる実装を持つ**ため、method_idを独立させimplementation/script_idを複数結ぶ。今回のソースコード回読はローカル・GEEでの再実行証明ではない。

## 6工程の追跡
| Case | 機能 | 証跡レベル | 残課題 |
|---|---|---|---|
| DM02-C01 | Landscape classification final audit | past_audit_PASS | GEE current asset/export completion and fresh run |
| DM02-C02 | Composition and Shannon/Simpson diversity | historical_downstream_consistency | Individual run outputs and asset current access |
| DM02-C03 | 4-neighbor landscape adjacency | historical_downstream_consistency | Exact execution logs, raster inputs and scope |
| DM02-C04 | Local composition and diversity reproduction | source_code_and_existing_report | Mac run bundle and environment hashes |
| DM02-C05 | Arbitrary polygon analysis | source_code_checked | Mac run manifest, actual accepted parameters, portability |
| DM02-C06 | MapLibre full grid Viewer generator | source_code_checked | Final release linkage; real browser conditions |

## 確認した科学・演算上の特性
- P1-03e: 10mグリッド EPSG:32654、7バンド、候補とC11/GIS補正の差分を監査、167245有効、83孤立残存、監査報告はPASS／正式Export完了は当時の報告では未確認。最新Phase1 Asset Catalogに正式Asset登録記録があるが、GEEライブ実体は未確認。
- P1-04d1: ラスタ直接カウントとZ00/Z03 85指標表の整合を確認後、Shannon、Simpson、Pielou等を計算しGEE Table／CSVを出力するコード。計算は入力テーブル登録とAsset参照に依存。
- P1-04d2: 4近傍を東／南方向で一度ずつ計数、Z00はゾーン間を含みZ03は内部のみ。分類・Z03・04d1出力に依存。
- P2-07e1: DuckDB v2.0.1、外部Spatial拡張、SQLite Knowledge Core、分類同一性を検査し、統計をローカルで再現。実行前後SHA台帳を使う。
- P2-07e6: EPSG:32654の有効2D Polygon/MultiPolygon、独立地区集計・多様性・4近傍混合・8近傍パッチ計算。固定された複数のMac証跡フォルダと環境依存があり、任意地域への一般化は未検証。
- P2-07f1: Pythonの格子配信データ生成、Node/ViteのViewer構築、過去の証跡SHA照合、実ブラウザ確認の手順をコードに含む。構築成功と実機表示合格を区別。

## Proposed method mapping
- `LIT-METHOD-DIVERSITY`: implementation `P1-04d1` and `P2-07e1`, different runtimes, comparable formulas; strict equivalence (input definition, null, precision, area scale) not yet formally accepted.
- `LIT-METHOD-ADJACENCY`: `P1-04d2` and P2 local 07e2/07e6 related implementation; 4 vs 8 neighborhood and zone-crossing policies must be explicit in contract.
- `LIT-METHOD-CLASSIFICATION-AUDIT`: `P1-03e` source with GEE asset lineage.
- `LIT-METHOD-REGION-ANALYSIS`: `P2-07e6` local implementation.
- `LIT-METHOD-VIEWER-PACKAGING`: `P2-07f1` application build workflow (not itself a scientific numeric method).

IDs are proposals, not new accepted Core IDs. Do not add to formal Script/Run/Workflow/Computation registers until mapping with existing IDs and underlying manifests. Details in [six-case register](REPRESENTATIVE_LINEAGE_GAPS.csv).

## Reproducibility limitations
- Historical P1-03e and P1-04e1 reports contain submitted GEE Console PASS, but export task creation is not equivalent to confirmation of completion. Later Asset Catalog records a registered formal classification; resolve chronology rather than assuming.
- Phase2 shell scripts embed large Python/JS bodies; wrapper vs generated source should be indexed as a versioned execution bundle, not only the .sh SHA.
- No GEE live read, Mac runtime, new computation, external rerun, independent quality approval in this investigation.

## Next
DM02-2B: selectively inspect GEE current asset list / Mac release manifest through authorized connector or existing bundles, map each representative case to run manifest and input/output hashes. Mark unverifiable historical provenance HOLD instead of reconstructing fake originals.
