# LIT Knowledge Core / Computation Core：Trigger & Incremental Recalculation Design v0.1

2026-12-26｜設計段階・研究責任者検収HOLD｜既存DB・評価値・Viewerへの変更なし

## 1. 要旨
G2-04のAE-PCA-NDVI検証と原単位知能の研究判断を受け、固定値・関数型原単位の双方を同じ評価基盤で扱うための**変更検知、依存解決、必要範囲の再計算、結果採否、出典系譜**を定義する。すでに連結されている既存データ・Script・Run・評価結果・検証・判断を継承する設計であり、系譜をゼロから構築するものではない。

## 2. 確認済み既存構造と実装境界
- LIT-ES公式系譜：`evaluation_items → coefficient_definitions → coefficient_values / calculation_rules → coefficient_lineage → source_observations → source_artifacts → data_sources`、および`applicability_rules`。
- 統合検索カタログ：12指標、45件の登録値、249件の研究候補、12地域移転プロファイルを保持。ただし登録は科学的承認ではない。
- R06：合成データによる増分再計算・依存契約試験はPASSした先行実装が存在。正式A05実評価値の`value_id・rule_id・run_id`、Mac原SQLiteとの接続、実GIS差分・実Viewerの全面検収は残課題。合成試験と本番接続を混同しない。
- G2-04：M2a `NDVI ~ PC2+PC5+PC10` はNDVI説明モデル。EN01炭素係数そのものではない。EC01は路線価由来の相対空間価格面をREUSEし地価回帰を追加しない。交通立地に伴うモビリティ由来CO₂は今回の調整区域主体の地域評価に適用しない。

## 3. 役割分担
|領域|責務|不実施事項|
|---|---|---|
|Data Core|入力資産版、空間被覆、CRS・解像度、実体SHA|科学的承認|
|Knowledge Core|指標と変数の役割、Formula Registry、適用条件、依存グラフ、根拠、判断状態|本番計算の暗黙実行|
|Computation Core|Trigger受領、依存展開、影響範囲、キャッシュ再利用、Run出力|未承認式による既存値置換|
|Viewer|オンザフライの一時シナリオ要求、比較、系譜の表示|正式DBの直接上書き|
|Master Catalog|物理的資産所在、版、保存・監査、複数拠点の所在|モデル意味論の唯一の保管先と誤認しない|

## 4. トリガー分類と最小再計算
|トリガー|イベント識別子例|必要処理|REUSEできるもの|停止条件|
|---|---|---|---|---|
|NDVI入力更新|DATA_VERSION_CHANGED|そのNDVIを参照するモデルと影響セルの係数・評価|AE Fine15、他指標の固定値、影響外セル|格子不一致、測定年の不整合|
|AE-PCA版更新|FEATURE_VERSION_CHANGED|参照PCを使うモデルのみ|非PCモデル、既存集計境界|PCの順序・軸符号・再学習版を未確定|
|式・パラメータ改訂|FORMULA_VERSION_CHANGED|当該式IDと適用対象の係数→評価|他式、影響外クラス・セル|未承認式の正式結果への昇格|
|適用景観条件改訂|APPLICABILITY_CHANGED|変更条件に該当するセルの式選択→係数・評価|適用外景観|複数式競合、適用0件の未説明|
|土地利用・GH被覆更新|AREA_CHANGED|影響セルの対象数量、関連評価と集計|変化しない係数面|面積分母・重複・時点不一致|
|Z03・ポリゴン境界更新|AGGREGATION_GEOMETRY_CHANGED|セル評価を再利用して集計のみ更新|原単位推計とセル評価|セル分母かマスク自体が変わる場合は再判定|
|Viewer操作|SCENARIO_REQUESTED|一時Runの影響部分のみ計算・比較|正式Run/承認済み資産|数値範囲・権限・計算負荷超過|
|研究判断・承認状態変更|EVIDENCE_STATUS_CHANGED|系譜・採否・公開可否のみ更新。必要時別Run申請|数値計算と原入力|承認の自動数値置換|
|原典メタデータ更新|SOURCE_METADATA_CHANGED|影響する式の再審査・警告、原則数値変更なし|既存計算結果|出典改訂が値・式に影響すると確認された場合のみ明示再計算|

## 5. 依存グラフとフィンガープリント
モデルを`input_asset_version → formula_version → coefficient_surface → evaluation_cell → aggregation_geometry → displayed_result`として有向関係で記録。研究の改善循環は過去Run→検証→新版候補としてリンクするが、一回の数値計算は非循環とする。

`fingerprint = SHA256(canonical_json({input_sha, grid_id, mask_id, formula_id/version, parameter_set, applicability_id/version, code_sha, runtime_contract, target_unit, denominator}))`

空間的な差分がなくfingerprintが既存の検証済みRunと同じなら、原則REUSE。変数値更新では変更セルのspatial footprintを受け取り依存モデルへ伝播する。差分や原資産の信頼性が確認できなければHOLDし、全件再計算を自動実行しない。

## 6. 具体的3例
**EN01：NDVIが改訂された場合。** 当該NDVIを参照する候補原単位モデルだけを再評価し、当該モデルが適用される景観・セルに限定して差分評価。G2-04のM2aが直接炭素量を求めるわけではないため、較正済み炭素式の登録がなければEN01再計算はHOLD。旧EN01を置換しない。

**EC01：Z03境界が改訂された場合。** 路線価統合済みの10m代理地価面を再利用し、地域別集計のみを更新する。地価形成の回帰や路線価の査定は行わない。

**Viewer：研究用パラメータを動かした場合。** 対象式・景観・空間単位のみの仮Runを生成し、元の値とのデルタと係数IDを表示。正式な原単位DB・データ面は不変。

## 7. 最小レジストリ案（既存DBへの非破壊追加）
- `variables(variable_id, meaning, unit, scale, time_basis, data_asset_id)`：役割は固定せず、`model_io(model_id, variable_id, role, order)`がINPUT/OUTPUT/TARGET/INTERMEDIATEを保持。
- `formulas(formula_id, version, expression, function_family, output_unit, parameter_schema, status)`。
- `formula_applicability(formula_id, version, class_system, class_code, region, time, denominator, precedence, fallback)`。
- `formula_assets(formula_id, version, variable_id, asset_id, asset_version, sha256, grid_id)`。
- `dependencies(parent_node, child_node, change_kind, scope_rule)`；計算グラフの循環を拒否。
- `trigger_events(event_id, kind, old_ref, new_ref, spatial_footprint, actor, time)`。
- `run_plans(run_plan_id, impacted_nodes, impacted_units, reuse_refs, holds, approval_gate)`。
- `run_outputs(run_id, plan_id, input_fingerprint, result_asset_id, output_sha, validation_status)`。
- `decision_records(decision_id, scope, rationale, evidence_ids, reviewer, status, time)`。

固定値原単位は`formula_type=CONSTANT`相当の既存`value_id`参照として共存し、移行後も旧`value_id/rule_id/run_id`の参照を失わせない。実SQLiteスキーマ案は元Mac DB読取確認後に確定する。

## 8. 検証契約と研究責任者ゲート
最低限、(a)同一入力でゼロ再計算、(b)単一PC/NDVI差分で限定更新、(c)境界のみ変更時は再集計、(d)候補式の未承認結果は正式値と分離、(e)循環依存と欠測はHOLD、(f)旧結果復元可能、(g)Z03・ポリゴンの総量保存、(h)input/code/config/SHA/Runを回読、(i)Viewer差分を数値・出典付きで可視化、を合格条件とする。

**本段階の判定：設計記録作成。コード実装・実Mac DB接続・科学的原単位承認・G4 Viewer統合は未実施、すべてHOLD。研究責任者の設計検収後に進む。**

## 9. 参照資料
- LIT Master Catalog README / MANAGEMENT_POLICY（2026-12-26回読）。
- LIT-ES evidence_catalog README（指標12・係数45・候補249、系譜定義）。
- R06関連OPEN_ISSUES（合成試験PASS、本番A05/SQLite/ViewerはHOLD）。
- G2-04閉鎖判断・関数型原単位・EC01研究範囲訂正記録。
