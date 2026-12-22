# LIT Phase3-6 P6-01 共通資産・インターフェース契約 v0.1（設計草案）
2026-12-23｜status: proposal / not implemented / not scientifically approved

## 1 目的と適用境界
Phase2 v0.5、横断仕様 v0.7（D61–D75）、Phase3 ES登録済みID・演算資産、Road Price Map Toolkit v0.3.0 を改変せず接続する。全体系を一つの物理DBへ移植しない。正本台帳への参照を優先し、二重台帳を作らない。

五領域：Viewer、LIT Integration（Geo Data/Knowledge/Computation）、Knowledge Graph、原単位DB管理、Tool Layer。横断のMaster Catalog/Provenance/Validationは共通機能。

## 2 資産ID・版管理
| Entity | Canonical reference | Minimum contract | Ownership |
|---|---|---|---|
| Asset | asset_id + version | type, locator, checksum, CRS, temporal_extent, access, licence, verification | DATASET/ASSET/LOCATION・専門台帳 |
| Indicator | item_id | coefficient_id, name_ja, axis, unit, denominator, spatial_scope, scientific_approval | ES INDICATOR_CATALOG |
| Coefficient definition | coefficient_id | meaning, unit, denominator, applicability, source links | ES専門台帳 |
| Coefficient value | value_id | coefficient_id, rule_id, value, unit, reference_year, region_code, applicability, limitations, status | ES COEFFICIENT_VALUE_REGISTER |
| Method | method_id + version | indicator_ids, rule_ids, coefficient_value_refs, spatial denominator, assumptions, applicability | ES計算規則・後続Method参照 |
| Computation | computation_id + version | code_asset_id, input/output schema, parameters, environment, status | COMPUTATIONAL_ASSET_REGISTER |
| Run | run_id | computation/version, inputs, coefficients, config, environment, outputs, log, checks, decision | RUN_REGISTER + run manifest |
| Tool | tool_id + version | capability, stages, permissions, supported input/output, acceptance gate | Tool contract / WORKFLOW_STAGE_MAP |
| Knowledge claim | claim_id + revision | subject, relation, object, evidence_ids, applicability, review_status | Knowledge Core専門台帳 |

注：既存の PR-03（indicator item_id）、PR-FIELD（coefficient_id）、PR03_FieldLegacy（旧計算識別子）は別の名前空間に属し、同じIDへ統合しない。表示名「露地畑作」はIDと分離。現時点のMethod IDは提案項目で、既存rule_idを強制的に置換しない。

## 3 共通参照エンベロープ（提案）
```json
{
  "schema_version": "lit.contract/0.1",
  "resource_type": "coefficient_value",
  "resource_id": "EXISTING_VALUE_ID",
  "resource_version": "source-registry-version",
  "canonical_registry": "LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv",
  "provenance": {"source_ids": [], "run_id": null},
  "scope": {"site_id": null, "region_code": null, "time": null, "crs": null},
  "quality": {"verification": "not_assessed", "scientific_approval": "not_established"},
  "access": {"visibility": "controlled", "licence_status": "unverified"}
}
```
値をエンベロープへ複写する必要はない。実体は正本から取得し、索引には参照・必要な検証状態だけを保持する。欠測はnull、未承認は未承認のまま返す。

## 4 接続契約
- Viewer → Integration API: site/selection/indicator/scenarioを送信し、評価値・units・status・lineageを受信。
- Data Core → Computation: immutable asset ref、CRS、geometry/grid resolution、time、coverage、dataset fingerprint。
- 原単位DB → Computation: value_id、rule_id、version、applicability、unit、approval/status。scenario overrideは元値を上書きしない。
- Knowledge Core ↔ 各資産: relates_to / requires / derived_from / supported_by / produced_by / validated_by 等の版付きedge。候補・承認済みを分離。
- Tool Layer → Data Core: input/output manifest、code/config/environment hash、source licence、run ID、spatial/price validation、公開可否。Toolの実行成功のみで正式データへ昇格しない。
- Computation → Run/Result: 実入力、採用係数、演算版、result checksum、validation、human decisionを保持。

## 5 再利用と安全な再計算
REUSE=同一fingerprintかつ検証済み成果が存在。UPDATE=変わった依存のみ。NEW=未実施。HOLD=入力・権利・単位・科学的承認・実体回収が不十分。係数変更がセル面積・地価面生成を必ず再実行する理由にはならない。対象分母・単位・地域・年次・定義に不整合がある場合は計算を停止または明示的な診断モードへ限定する。

## 6 段階的な処理モード
A ブラウザ即時: 承認済み/診断基準結果に対する許可された係数overrides・集計。
B ローカル軽量: 選択区域・ポリゴン単位の評価・空間集計。
C 独立Tool: 路線価作成、GeoFM、再分類など入力が重い処理。
公開ブラウザから秘匿原典や制限付きToolへ直接アクセスさせない。

## 7 最小受入試験（提案）
P6-T01 地図セル→景観→指標→原単位値→方法→実行→結果→出典の逆引き。
P6-T02 係数overrideで影響範囲のみ更新し、基準結果と正本を保持。
P6-T03 路線価Tool出力をrun・位置精度・単位・許諾・品質付きで登録し、診断価格を正式価格に自動昇格しない。
P6-T04 不一致（unit/CRS/年/分母/権限/承認）をHOLDし理由を表示。
P6-T05 同一入力・コード・config・環境の再実行を避け、fingerprintが異なる依存だけUPDATE。
P6-T06 GitHub/Private/Libraryの所在と公開範囲を区別し、秘密・原典を公開APIへ漏洩させない。
P6-T07 既存Phase2・ES-M02の結果と登録IDを不変に維持。

## 8 状態・未決事項
承認済み：5領域＋横断Tool Layer、疎結合、基準シナリオ＋オンザフライ、既存再利用。
草案：契約エンベロープ、API詳細、Method追加参照、上記試験。
未実施：API実装、実ブラウザ統合、知識グラフ実行、係数適用ルールの網羅的検査、Road Price Tool製品化。
科学的未承認：ES原単位・診断価格面の多く。PR03表示名のみHD17決定を尊重する。

## 9 次工程
P6-02 原単位DBの値選択・改訂・承認ワークフロー、P6-03最小Knowledge Graph、P6-04Viewer統合、P6-05 Tool接続。P6-01の正式承認まで既存仕様・台帳・計算値を更新しない。

## 参照
- LIT Master Catalog README.md / MANAGEMENT_POLICY.md
- specifications/LIT_Cross_Phase_Specification_v0.7.md
- noteリポジトリ Phase2 Technical Specification v0.5
- LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv
- LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/tool/TOOL_CONTRACT.md
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/INTERPRETATION_ADDENDUM_v1.0.1.md
