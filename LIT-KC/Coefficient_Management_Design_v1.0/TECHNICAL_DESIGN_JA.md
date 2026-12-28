# LIT Knowledge Core × 原単位管理：統合設計仕様 v1.0（設計候補）

**作成日**：2026年12月28日　**対象**：Phase3 C3 / K4事前設計　**状態**：DESIGN_REVIEW_CANDIDATE — 本番DB・Viewer未変更

## 1. 設計の結論

**一つの知識基盤、役割の異なる二つの利用画面**とする。既存LIT ViewerのM01〜M06はエコシステム評価・分析のための読取専用機能を維持し、「原単位管理」は別ワークスペースとして開く。データは既存Phase3 Coefficient Registry、Phase2 Knowledge Core、Design_03 Variable / Formula Registry案、既存来歴・科学判断レジストリを**重複させず、共通ID・検証済み外部キーブリッジから参照**する。新しい統合マスターDBを即時構築しない。

設計原則：①参照と編集の明確な分離、②原単位値・式・条件・根拠・判断・Runの系譜保持、③指標別の単位とストック／フローの維持、④計算結果を勝手に変更しない、⑤用途に適合する科学的判断、⑥原本と承認版の不変性、⑦探索結果は研究候補のまま保持。

## 2. 現状と新構成の境界

| 既存資産 | 現状確認 | 設計上の扱い |
|---|---|---|
| G3 Viewer rc7・C2派生 | `原単位管理`入口は旧ES ViewerのM02 `#provenance`へ誘導。M01〜M06は受入済み基準rc7。C2「全地域へ戻る」はMac GUI未検収 | Viewerは壊さず、リンク先だけ将来独立ワークスペースへ切替。M02/M06の証拠リンクは残す |
| Phase3 Coefficient Registry | `evaluation_items`、`coefficient_definitions`、`coefficient_values`、`calculation_rules`、`coefficient_lineage`、`source_observations`、`source_artifacts`、`data_sources`、`applicability_rules` | 値・ルール・根拠の参照元。既存IDを維持 |
| Phase2 Knowledge Core | 景観／指標辞書・候補関係・原典・空間ルール等（Design_03記載） | 概念・解釈・意味論の参照元。直接上書きしない |
| Design_03（7テーブル） | `kc_variable`、`kc_formula`、`kc_formula_io`、`kc_formula_applicability`、`kc_formula_asset_binding`、`kc_model_dependency`、`kc_external_key_bridge` | **既存の設計契約を再利用**。名前の一致だけでDBの統合を主張しない |
| T6互換性検査 | Design_03の7表とT5では同名3表のみ、列も不整合 | **外部参照Adapter＋versioned snapshot**を使い、schemaマッピングは別工程で実物PRAGMA後に確定 |
| A05 27変種・A07/A08 9系列 | 12指標・計36系列。NULL・NOT_APPROVEDと歴史的Value/Rule/Runの真正性HOLD | 読取専用。旧結果に新しいRun IDを捏造して付与しない |

## 3. 推奨アーキテクチャ

[図1：統合アーキテクチャ（SVG原本）](https://drive.google.com/file/d/1-L3zkA4VxryoXHh0u7Ns9ZqEAIcfmdIy/view)

**L3 UI**：A. ES Viewer（M01〜M06、分析主体）、B. 原単位管理（検索・比較・審査主体）、C. Knowledge Explorer（原典・概念・検証の参照）。3画面とも同じ**Read API**と共通評価指標キーを使用。原単位管理の編集機能は別の権限付き Write API／Draft Storeに限定し、ViewerのJavaScriptからはアクセスできないようにする。

**L2 Core**：①existing coefficient value/rule registry、②existing Phase2 dictionaries、③Formula/Variable Registry（Design_03の契約）、④Scientific Decision & Evidence、⑤Computation receipts + Data Lineage。統合は**物理DB統合ではなく、安定IDと読取専用の参照ビューを介した論理統合**から開始。

**L1 Tools**：GEE、Python、路線価Toolkit、GIS等は登録された処理・Runの実行元。原単位の表示や候補登録そのものは計算を起動しない。正式RunはComputation Coreの承認済み条件に限定。

## 4. 原単位管理の画面構成（ワークスペース）

[図2：管理画面ワイヤーフレーム（SVG原本）](https://drive.google.com/file/d/1i7Y_wZd1nQbQX4sYwerSoBfWd58Bq6Xj/view)

| 画面 | 主な機能 | 既定権限 |
|---|---|---|
| U01 原単位一覧 | 指標（EC/PR/EN）・景観ES16/AE参照・地域・年・ストック/フロー・単位・承認状態で検索。値／関数型・固定型を明示 | 読取専用 |
| U02 原単位詳細 | 値または式、出典、係数年、観測年、土地利用年、評価年、分母、空間単位、対象景観、データ品質、適用禁止条件を同時表示 | 読取専用 |
| U03 計算と来歴 | 指標→係数/式→入力変数→Dataset/Asset→Recipe→Run→評価結果を表示。旧Run不明は「未確認」 | 読取専用 |
| U04 候補比較 | 同じ原単位の複数年次・地域・版・シナリオを左右比較。差分理由と不確実性を表示。試算は独立sandbox | 読取専用、試算は別権限 |
| U05 審査・承認 | 根拠、用途適合性、科学的精度、権限署名、検収条件を別項目で審査。「技術PASS≠科学ADOPTED」 | 研究責任者/承認者のみ |
| U06 操作・更新履歴 | 提案→審査→承認→公開の遷移、誰が何を変更し、どの評価結果に影響するか。戻し操作は旧版参照切替 | 権限別 |

**導線**：rc7の「原単位管理」→U01（指標が選択中ならフィルタ済みU02）。M02の原単位根拠表示→U02へ深いリンク。M06 AI Q&Aは同じRead APIと出典IDを引用するのみ。管理画面からM01〜M06へ「この原単位を使う評価結果」を逆引き。**M02を原単位管理専用画面へ置き換えない。**

## 5. 1レコードの表示・検証契約

**論理フィールド**（新しいDBのDDLを確定する意味ではない）：`indicator_id` / `series_id` / `coefficient_definition_id` / `value_id` / `rule_id` / `formula_id` + `formula_version` / `input_variable_ids` / `observed_year` / `landuse_year` / `coefficient_year` / `evaluation_year` / `region_scope` / `landscape_scope` / `observed_spatial_unit` / `applied_spatial_unit` / `value_or_expression` / `value_unit` / `denominator_unit` / `stock_flow_type` / `source_id` / `asset_version_sha` / `applicability_conditions` / `uncertainty` / `evidence_status` / `science_status` / `approval_scope` / `run_id_or_null`。

- **自然キー・版**：既存の`value_id`・`rule_id`等を変えず、資料単位の版/SHAと計算適用版を別に記録。別の適用条件なら同じ値でも同一評価版とはみなさない。
- **原単位と式**：固定値、景観別表、関数型の3種類を共通コンテナで扱うが、強制的に一つの連続式へ変換しない。NDVIやPCAは入力変数であり、その用途次第で中間説明式にもなる。
- **適用先**：`indicator / region / landscape / year / denominator / scale`をすべて照合。不一致はFAIL-CLOSED。候補複数が適合したら自動で高優先度に決めずAMBIGUOUSとして停止。
- **年次**：統計観測年・土地利用年・原単位年・評価年をそれぞれ別フィールドにする。適用期間と更新推奨時期も分ける。
- **空間**：統計の観測空間単位と10m・同質景観ポリゴン・Z03・市域などの評価適用単位を分離。空間移転は補正方法と不確実性を必須とする。
- **来歴**：旧A05のvalue/rule/runが履歴的に立証できない行には`null`と理由を表示。後からもっともらしいIDを発明しない。

## 6. 権限・状態遷移・影響分析

[図3：提案から採用までのゲート（SVG原本）](https://drive.google.com/file/d/1vGYhOJIVVEDbfrew0ElcfrkUjqJLdo2V/view)

| 状態 | 意味 | 許される操作 |
|---|---|---|
| HISTORICAL / REFERENCED | 元資料や過去値を記録。正本の真正性は別 | 出典閲覧・照合 |
| CANDIDATE | 新原単位／関数／適用条件の研究候補 | 別領域で提案・試算。Viewer正式値へ不反映 |
| VERIFIED_TECHNICAL | SHA・単位・計算・再現性の技術検査を通過 | 再現試験。科学的採用とは別 |
| SCIENCE_REVIEWED | 目的適合・独立根拠・不確実性の審査結果を記録 | 研究責任者判断を要求 |
| APPROVED_FOR_SCOPE | **限定された目的・地域・年次・景観・版だけ**正式使用を許可 | 認証済み承認記録を検証後、次回正式Runから使用 |
| RETIRED / SUPERSEDED | 新版が置換、旧版は保全 | 旧結果を維持、参照可能 |

**承認ゲート**：①原典と適用条件の検証、②科学的用途適合性、③権限署名の真正性、④影響解析（どの指標・地域・計算結果が変化するか）、⑤シナリオ/診断Runとの区別、⑥研究責任者の明示承認。承認は「すべての用途に有効」を意味しない。旧A05計算結果は更新せず、正式改訂Runを**新しい結果版**に保存する。

**試算**：デフォルトOFF。権限付きsandboxで原単位を変更した場合は`SCENARIO_ONLY`の透かし・原本とのdiff・変更した条件とRun IDを残す。既存Viewerへ直ちに反映させない。

## 7. APIと接続契約（設計、未実装）

| API（概念的エンドポイント） | 戻り値と制約 |
|---|---|
| `GET /api/v1/coefficients?indicator=EN01&region=...` | 安定ID付き一覧、欠測・科学的HOLDを隠さず返す |
| `GET /api/v1/coefficients/{value_id}` | 値／式、適用条件、出典、承認、来歴、版とSHA。読取専用 |
| `GET /api/v1/lineage?series_id=...` | 系列→値/Rule/Source/Runの証拠有無を明示（推定リンク禁止） |
| `GET /api/v1/applicability?value_id=...&context=...` | `APPLICABLE / NOT_APPLICABLE / AMBIGUOUS / EVIDENCE_HOLD`。値の自動採用はしない |
| `POST /api/v1/drafts` | 別Draft Storeに提案。正式原本を変更しない。認証・権限を必須とする |
| `POST /api/v1/decisions` | 承認記録の署名・用途・根拠・影響・版を完全検証。ここでは**契約案のみ** |

APIのURLは**設計上の例**であり、現在のrc7 Viewerに動作するサービスが存在するという意味ではない。静的Viewerは最初、同じスキーマの**読取専用JSON snapshot**をロードし、将来APIへ段階移行できるAdapterを介する。秘密情報やPrivate DB原本を公開HTMLへ同梱しない。表示対象は許可されたサブセットのみ。

## 8. 初期実装の優先順位と検収

| ゲート | 実装範囲 | 完了条件 | やらないこと |
|---|---|---|---|
| D0 設計承認（今回） | UI/ID/権限・運用の設計仕様 | 研究責任者がスコープを承認 | DB書込なし |
| D1 ID・原本照合 | Phase2/Phase3原本の読取専用PRAGMA/SHAとDesign_03/T6のマッピング | 既存のIDと型の欠損・重複・スキーマ差一覧。未取得原本はHOLD | 旧ID改名なし |
| D2 Viewer読取専用プロトタイプ | rc7/C2を複製した**別版**で専用U01/U02/U03を追加。M02根拠へ戻れる双方向リンク | 12指標・36系列／NULL・未承認・説明のテスト、M01〜M06非回帰、Mac GUI受入 | 係数の編集・本番反映なし |
| D3 原単位Draft/比較 | 研究候補の提案・版比較・年次／空間適用表示 | 相互矛盾・単位・年次・優先度・欠測ゲート | 自動ADOPT禁止 |
| D4 承認＋試算境界 | 権限署名、用途範囲、影響分析、診断Run隔離 | Fail-closed/Replay/権限・SHAテスト＋研究責任者の採否 | 既存A05上書き禁止 |
| D5 本番接続 | 原本真正性、復旧試験、権限、科学的承認、G4/G5ゲート | 全条件PASS時のみ正式移行 | 未承認の一括適用禁止 |

**第一実装推奨**：D1照合の後に、**U01一覧＋U02詳細＋U03来歴を読取専用で**作る。M02内の原単位根拠は残し、独立管理画面へDeep Link。編集UIは現段階で作らない。M04の既往表示不一致とC2のMac GUI未検収は独立した保留として残す。

## 9. 関連研究の取り扱い（G2-04 / K3-05）

K3-05のPC2/5/10、C11地形、NDVIとの相関は**景観解釈**としてKnowledge Coreのエビデンスに登録する。PC10の谷戸とまとまった残存緑地のRGB対応は視覚的仮説。`NDVI ~ PC2 + PC5 + PC10`は**中間目的変数NDVIの研究モデル**であり、EN01炭素密度の最終式ではない。**NDVIによる既存炭素評価の算式・係数・EN01値は変更しない。** この区別を、原単位詳細画面で「解釈エビデンス（評価式に未適用）」と明記する。

## 10. 設計検収と未解決

**設計として確定を提案**：単一論理Knowledge Core／独立原単位管理UI／参照ビュー＋Adapter／編集と承認の隔離／失効・履歴保全／単位・時間・空間の厳密性。

**HOLD**：正式Phase2正本の直接PRAGMA/SHA、Design_03 vs T5/T6の実DB統合、認証済み承認、A05過去Runの完全真正性、新規関数・係数採用、正式G3 Viewer接続、G4/G5本番運用。検査済みの過去記録を遡及して「承認済み」と変更しない。

## 11. 出典・根拠

- Design_03 v0.1：既存KC辞書とCoefficient Registry、7 Formula/Variable tables（Google Drive保存原報告）。
- T6：既存Phase3 DB17表とDesign_03/T5の構造差、28/28技術検査。
- K1/K2統合方針：12指標36系列、旧A05 108 ID欄HOLD、Place–Program–People現行ES除外。
- G3 rc7及びC2のPrivate原本：既存入口はM02の根拠パネルへ誘導。rc7基準版、C2派生Mac GUI HOLD。
- K3-05 v1.1：画像・相関・偏相関の景観解釈のみ（NDVI炭素評価不変）。
