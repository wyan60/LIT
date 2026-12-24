# R06-1 ScenarioOverride契約・非破壊保存試作 v0.1
2026-12-24｜**SYNTHETIC_CONTRACT_14_TESTS_PASS / REAL_DB_VIEWER_RUNNER_HOLD / DIRECTOR_GATE**

## 対象と参照
R06-0の研究責任者による先行検収を受け、R06-1のみ実装。Master Catalog、P6-02 Agentic Coefficient Intelligence v0.2、既存ES指標台帳12、R06-0の27変種系譜監査を選択照合。A05最終評価行の`value_id/rule_id/run_id`が27件とも未立証である制約を保持。原単位DB、A05評価、GIS、Viewerは変更しない。

## 実装内容
公開可能なソース・テスト・Runログ・成果Manifestは非公開Library内ではなく、公開可能なコードZIP `LIT-P3-R06-1-001_v0.1_20261224_PUBLIC.zip` に収録。配布権限が未確認の原資料・個別GIS・実係数DBは入れていない。

- `src/scenario_contract.py` はScenarioOverride JSONを検証する。必須条件：scenario ID、metric_key、coefficient_id、value、unit、denominator、quantity_kind、reference_year、region_code、mode、source_refs、baseline_result_ref。
- Hard gate：単位・分母・係数と指標ID・stockとflow区分、欠測/秘匿値のゼロ化、配布権限、出典の欠落、非有限値を禁止。
- Soft warnings：年次/地域差、A05実使用係数/規則/Runの未立証、学術的未承認。
- `REFERENCE/EXPLORATORY/CONDITIONAL/APPROVED_FOR_SCOPE/HOLD` モードを定義。ただし**利用者入力内のhuman_approvalは信頼しない**。正式な外部承認レジストリ未接続のため`APPROVED_FOR_SCOPE`は必ず停止。
- 決定と理由を含むパケットをcanonical JSONにし、fingerprint SHA256とbaseline来歴NULLを保存。`save_new`は指定先ディレクトリでcreate-only(`O_EXCL`)により上書きを拒否。
- 本版の`will_compute`は常にfalse。A05 baseline再演算、ScenarioOverride数値適用、Viewer UI接続は未実装。

## 実行試験
Python 14 unittest = **14/14 PASS**。単位・分母・stock/flow・欠測/秘匿・権利・参考モード、承認の自己申告遮断、年次・地域差警告、未知baseline保存、決定的SHA、create-only上書き拒否、非数値入力を検証。合成EN03 fixtureを用いた試験であり、2.6等は実原単位値や正式シナリオではない。

## 成果保管
`LIT-P3-R06-1-001_v0.1_20261224_PUBLIC.zip`: **12,260 bytes**, SHA256 `5a43b9e61fe86f9705c497367a4355a2a7aec96fdf329e11c39ac26235fcc283`。内部PACKAGE_MANIFESTの個別SHAとZIP CRC PASS、Private Library `/LIT_R05_Private/`へアップロード後、再取得byte一致PASS。ZIP内にPythonソース、14試験、TEST_RUN.log、契約JSON、Markdown技術報告、図版入りHTML、SVG原図、PACKAGE_MANIFEST。今回のZIPは公共公開できる内容のみだが、一般公開運用の許諾や科学的承認と混同しない。

## HOLD・次工程ゲート
1. 本物のMac coefficient SQLite・A05実評価に対する入力契約/読み取り結合テストは**未実施**。
2. R06-2決定的計算Runner、変更依存のみの再計算、Run manifest・数値比較は**未着手**。
3. 人間承認台帳の署名/権限検証は未接続、`APPROVED_FOR_SCOPE`に遷移させない。
4. Mac Chrome Viewer編集UI、科学的採用・一般公開権限は未承認。
5. R06-0の結果行value_id/rule_id/run_id未確認、K19の41一致/1不一致/3保留は解消していない。

**R06-1_CONTRACT_SYNTHETIC_14_PASS__REAL_INTEGRATION_HOLD__DIRECTOR_REVIEW**。研究責任者ACCEPTまでR06-2に進まない。

![R06-1 Scenario Flow](SCENARIO_FLOW.svg)
