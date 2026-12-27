# K1–K2 統合設計：Agent一括委任実行規程 v0.1
2026-12-27／Phase3 L2 Knowledge Core 主導／**設計・棚卸し限定。正式DB・Viewer無変更**

## 目的と設計上の帰属
- **K1**：L2 Knowledge Core（Data Coreと連携）。空間概念・対象・根拠・仮説・解釈・採否の意味関係を既存構造から整理する。
- **K2**：L2 Knowledge Core＋Computation Core＋原単位DB（Data Coreに依存）。12指標・既存36評価系列と目的変数・分母・時間・空間・計算規則・証拠の対応を整理する。
- K3（指標別景観関数型原単位の実証）、K4（L3 Viewer実装）は今回は**契約・依存関係のみ**。実装に踏み込まない。
- DM02のL1 Tool/L2 Core/L3 ViewerとG2科学的検証を維持。K1〜K4を新規システム4領域として設置しない。

## 参照・規程
最初に https://github.com/wyan60/LIT/tree/main/LIT_Master_Catalog の `README.md` と `MANAGEMENT_POLICY.md` を読み、対象のみ段階取得。以下を既存正本として再利用し、事実/提案を分離する。
1. `LIT_Master_Catalog/DM02_Interface_Contracts_v0.1/INTERFACE_MATRIX_v0.1.csv`（IC03–IC11中心）と `GATE_REGISTER_v0.1.csv`（G01–G10）。
2. `LIT-KC` Design_02/03/06/07/09/10/11/12/15/16/17 の採用済み契約・台帳・監査報告から**必要箇所**を選択回読。特にDesign03のFormula/Variable 7表の detached contract とT7の7表、Design07 identity bridge、Design09/15の実際の系列系譜を区別。
3. `LIT-KC/Design_16/TIER0_36_VARIANT_EVIDENCE_GATE_20261227.csv`（既存36系列・旧Value/Rule/RunのHOLD）と `LIT-VALID/G2-04/G2-04_INDICATOR_SPECIFIC_TARGET_VARIABLE_POLICY_20261226.md`。
4. 既存ES `INDICATOR_CATALOG.csv`・正式baseline45・K18u研究候補249・景観AE15/ES16・GH50/75・Z03・H27土地利用・検証結果・G2 Decision Record・Phase2 Knowledge Core とLIT P6-02 原単位Governanceの**該当レコードだけ**。所在不明はまずMaster Catalog → Private Library/Drive/GitHubで探索し、「未発見/未アクセス/不存在」を区別。
5. Place–Program–Peopleという既往モデル、G2-04のNDVI（中間目的変数）とAE-PCA、5連動表現「地図／図表／知識グラフ／解釈／根拠」の研究上の区分。**Programは個別食品や一律の施設名に還元せず既存定義を確認**する。

## Agentへまとめて委任する連続実行範囲（途中で承認待ちを繰り返さない）
**A. 既存資産照合と再利用判定**
- 既存のConcept/Knowledge/Formula/Variable/Coefficient/Indicator/Run/DecisionのSchema、ID、実ファイル、版、検収状態を選択調査。CSVに `entity_type,existing_id,source_ref,source_version,scope,observed_fields,design_use,verification,decision(REUSE/UPDATE/NEW/HOLD)`。
- 既存の計算・研究・検証の連結を前提にし、「最初から接続がない」と誤記しない。原本SHAや回読で実体を確認できた範囲だけPASS。

**B. K1概念・知識グラフの意味契約（提案版）**
- `Place/SpatialUnit/LandscapeClass/LandUse/Facility/Program/People/Observation/Indicator/Value/Rule/Formula/Parameter/ExecutionRun/Result/Claim/Hypothesis/Evidence/Decision`を**候補クラス**として、既存語彙との対応・同一性/非同一性・参照先を明示。
- 関係例 `located_in`, `classified_as`, `observed_at`, `evaluated_by`, `uses_value`, `uses_rule`, `produced_by_run`, `supported_by`, `validated_for_purpose` は提案。実際の既存ID・エッジに照合して採否候補を出す。
- 景観区分 ≠ 土地利用 ≠ 施設 ≠ 機能、統計観測区域 ≠ 10m/Z03/GHの適用区域。時間・分母・単位・根拠と科学的承認を必要エッジ属性に含める。
- 「実装済み／設計済み／候補／未発見／HOLD」を区別。RDF/OWLに強制転換しない。SQLite/CSV/既存JSONを優先して薄い契約にする。

**C. K2指標・系列・モデル契約（データ主導）**
- **12指標・36系列（A05 27＋A07/A08 9）をキーで全件一意にチェック**し、`indicator_id,metric_key,group,series_role,target_variable,target_role,unit,denominator,observation_spatial_unit,application_spatial_unit,observation_year,landuse_year,evaluation_year,model_family,formula_ref,value_rule_ref,approval,evidence_ref,missing_reason` の列を作る。既存根拠が確認できない列は `UNRESOLVED`、推測で埋めない。
- `FINAL_COEFFICIENT` と `INTERMEDIATE_OBSERVATION` を分ける。EC01の目的は地価、G2-04 `NDVI ~ PC2 + PC5 + PC10` はNDVIを目的変数にした**中間検証**であり、EN01炭素密度式とは呼ばない。指標別に目的変数・説明変数・関数形が違ってよい。
- EC土地価格・PR農林生産性・EN炭素/排出の意味、stock/flow、GH施設農業と露地畑作の二重控除禁止、K13-4残差、EN03世帯定義、EN04 DECC・電力対全燃料等の既存注意を保持。
- `candidate`、`NOT_APPROVED`、旧A05 36/36 `ROW_VERIFIED HOLD`、旧PR01数値2,622 `ROW_TRACE_CANDIDATE`、将来の34セル新規診断Runの技術PASSを**別ゲート**として維持。

**D. K1×K2統合・検収**
- 全36キー重複・欠落0、12 indicator参照の整合、式の分母と単位、時空間混同、候補式の承認誤昇格、NULLゼロ化・既存ID捏造を機械検査し、各項目のPASS/HOLDを根拠付き記録。
- 概念→モデル→原単位・Formula→実行→結果→Claim/Decision→Viewer表示を、**実体証拠がある経路と概念上の提案経路を別表示**して3本（EC・PR・EN各1）の説明可能性ウォークスルーを用意。K3・K4の将来受け渡し契約と依存条件を記録。
- 成果 `SOURCE_INVENTORY.csv`, `K1_CONCEPT_RELATION_CROSSWALK.csv`, `K2_36_SERIES_MODEL_MATRIX.csv`, `K1K2_OPEN_DECISIONS.csv`, `VALIDATION_RESULTS.csv`, `CONCEPT_GRAPH.svg`, `TECHNICAL_REPORT_JA.md`, **図版入りHTML・閲覧PDF**、検査コード・manifest・SHA256SUMS・ZIP。旧原本は同梱しない。
- 新資産IDを正規登録。GitHub公開可能資料とGoogle Drive `GeoAI Platform/C_series/LIT開発` 配下（既存の正確なフォルダを確認して別版）の私有完全版を保存。再取得・SHA・CRC・HTML図版・PDF表示検査、Master Catalog ASSET/LOCATION/AUDIT/必要なSCRIPT/RUN/WORKFLOW追加、回読。Issueに証拠リンクと未完了を記録。

## 停止・人間判断（Agentの権限外）
1. K1の概念・エッジ意味論、Program / Place–Program–Peopleとの対応の研究責任者承認。
2. K2の目的変数と適用条件、モデル族・原単位・係数、科学的採否（G2）の判断。
3. Formulaの採用、Knowledge Core正本SQLite・原単位DB・旧A05・Viewer書換、公開/権限変更。
4. K3モデル推定・K4 Viewer実装の開始、本番shadow/正式Release。

**終了ゲート：AgentはA〜Dの可能な範囲を一括遂行し、成果物の実体・ハッシュ・証拠・HOLDを提出したところで停止。** 不足資料を推測補完しない。Issue/文書作成だけではAgent起動・実行済みとはみなさない。