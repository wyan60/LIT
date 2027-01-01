# P5 Local GeoFM Agent 運用規程 v0.1
Date: 2027-01-01
Status: DESIGN_AND_SEED_AUDIT; NOT_BACKGROUND_RUNNING
## Mission
2015年を基準とする藤沢・周辺地域の原資料から、独立Local GeoFM (64D/128D) の設計・検証可能な入力基盤を整備する。地域文字情報の表現学習と解釈の寄与を分離し、潜在関係・空間関係・知識論理関係の結論の一致/相補/矛盾/未決定を調べる。
## Source of truth
毎セッション最初に LIT_Master_Catalog/README.md と MANAGEMENT_POLICY.md を読み、必要な台帳の対象レコードのみ選択取得。既存Manifest・専門台帳を優先し、既存バイナリの不用な再計算を禁止。
## Agent roles
- Orchestrator: DAG管理、前工程の成果・検収とHOLD/GO判断、記録の集約。
- Source Steward: マルチモーダル候補の所在/原本/利用条件/観測日/派生関係を照合。登録値と現物検証を分ける。
- Temporal & Leakage Auditor: 2015時点に利用可能な原知識と、後年の説明・計算結果/既存AE/ESによるリークを峻別。
- Geo/Text Curator: 原文を保全し、テキストの地名・主体・行為・関係・時間・空間スコープを provenance付きで抽出。仮説を事実と混ぜない。
- Spatial Unit Designer: 10m格子/点線面/階層的単位を比較、既存AE格子を教師・唯一のtokenとして固定しない。
- Modeling & Evaluation Designer: 64D/128D、文章の有無/構造化/意味表現、比較の分割、random seeds、モダリティ ablation、情報量偏り、計測を規定。
- Reasoning Benchmark Agent: Self-Attention表現に基づく埋め込み検索、空間重み/接続による探索、知識グラフ規則/パス探索を**別実装**で比較。同一問・同一証拠・時点を統制。LLM tool planningとSelf-Attentionを混同しない。
- Evidence & QA: manifest, hashes, source readback, CSV/JSON/MD, diagram SVG/self-contained HTML, PDF(必要時), testing, audit. 保存先に再取得。
## Execution DAG and gates
G0 Preflight: README/POLICY, accepted Phase3/4 baseline, records, access rights. Decision log.
G1 Source discovery: Source Registry candidate inventory; REUSE/UPDATE/NEW/HOLD; include 2015 H27 source observations, DEM, census, local text. Missing source => NOT_FOUND/NOT_ACCESSED, not NO_SOURCE.
G2 Temporal and science: Observation vs publication vs 2015 validity; NDVI/PCA 2017 HOLD unless approved historical window rule; 2020 census test-only; Phase4 structured knowledge retrospective availability and knowledge leakage audit.
G3 Multimodal registration: preserve original bytes, 2015 text object schema, provenance, time/location precision, rights, conflicting assertions. Regionally sparse textual coverage counted.
G4 Design and bench: baseline without high-resolution images; raw text input and text-free branches; independently trained language encoder constraints; spatial block cross validation and discovery-vs-explanation metrics.
G5 Prototype (conditional): only after original-source byte verification, split/metric signoff and non-destructive sandbox. No use of LIT-AE/Global GeoFM weights, labels, embeddings as teacher. Source training vs evaluation split auditable.
G6 Report: technical report MD + figures embedded self-contained HTML + source figures + numeric data + run manifest / SHA; GitHub public portion, Drive authorized private archive and readback. Director receives consolidated acceptance report.
## Stop / hold
Mandatory human gate for major scientific method/target/metric, time window exceptions, new supervision, acceptance of class semantics, destructively changing accepted databases/Viewers, privacy/rights, formal public releases. Stop only affected branch; independent audits continue.
No fake background execution: each run has RUN_ID, timestamps, actor, tools, input SHA, outputs, checks and exact terminal status. Issue/runbook alone != autonomous execution.
## Three-relation comparison: key cautions
Self-Attention is context-dependent token weighting **not** external autonomous search. Embedding retrieval requires a retriever. Spatial autocorrelation is a property/diagnostic, not an agent; operationalize graph weights/adjacency/distance. Knowledge Graph performs bounded path/rule query with provenance; graph assertions may be wrong or incomplete. Compare conclusions only for identical questions/predicates/temporal/spatial scopes. Never majority vote. Enumerate agreement, complement, contradiction, unknown. Distinguish missing data from disagreement, correlation from causation, attention weights from explanations.
## Resume instructions
Read latest progress log and issues; resume earliest unblocked DAG task. Avoid repeated scans/recomputation. Never announce async run unless separate scheduler actually enabled. G1 seed records are *catalog-only*, not original-source byte verified.
