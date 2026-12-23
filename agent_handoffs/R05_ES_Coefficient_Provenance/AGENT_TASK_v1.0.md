# R05-A1 Agent委任指示書 v1.0：LIT-ES原単位・評価来歴の読取契約と実体照合
2026-12-23｜研究責任者R04表示・幾何PASS後｜**ASSIGNMENT_READY / NOT_EXECUTED / STOP_AT_DIRECTOR_REVIEW**

## 目的と範囲
R05全体を一括実装しない。第一小工程**R05-A1「LIT-ESで表示すべき指標・原単位・来歴のソースを実バイトで照合し、read-only Adapterの入出力契約と画面仕様・試験を確定する」**のみAgentに委任。R05-A2のUI実装、R06のScenarioOverride、新しい評価原単位の採用は開始しない。

## 既存方針
- LIT-AE/ESは独立Viewer。LIT-ESの16景観型（GH50/GH75診断未承認）とLIT-AEのAE15を混同しない。
- LIT-ES A05は12基準指標・27変種、Z03/GH50/GH75評価単位の結果・数値状態を保持。R03実ブラウザで一部検証済み、GH75切替・全状態の回帰はR10保留。
- 原単位DBへ**書込まない**。基準45件は「SQLite登録済み」であり学術承認ではない。K18u249件は**研究候補**であり、値の自動適用・上書き・候補昇格は禁止。
- 値／単位／分母／適用先／地域／基準年／指標定義／計算規則／原典／Run／検証状態／科学的承認を区別。見つからないlineageは「UNLINKED/HOLD」と明示し、推論で接続しない。

## 起動時（選択的読み取り）
1. `LIT_Master_Catalog/README.md`と`MANAGEMENT_POLICY.md`を一度読む。必要な`ASSET_REGISTER.csv`、`LOCATION_REGISTER.csv`、`DATASET_REGISTER.csv`、`REFERENCE_REGISTER.csv`、`RUN_REGISTER.csv`、`SCRIPT_REGISTER.csv`のR05該当行だけを参照。全台帳一括走査禁止。
2. `roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/STAGE_REGISTER.csv`のR05、`specifications/LIT_Cross_Phase_Specification_v0.8.md`、既存P6-02/P6-03 K1技術成果（存在する実ファイルのみ）を確認。
3. `LIT_Phase3_ES/evidence_catalog/README.md`、`catalog/INDICATOR_CATALOG.csv`（12指標）、`catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv`（45件）、`catalog/COEFFICIENT_REGISTRY_K18U_RESEARCH_CANDIDATES.csv`（249件）、`catalog/INDICATOR_TRANSFER_PROFILES.csv`（12件）と係数元原典・規則・Run所在を選択照合する。
4. R03 Private Library資産 `/LIT_R03_Private/LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip` とLIT-ES UI成功版 `/LIT_UI_Private/Accepted_MAC_Archives/LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip` の**利用可能な原バイト**を照合する。Access不可なら`NOT_ACCESSIBLE`。GitHubパブリック資料でPrivate原本の値を捏造しない。
5. `LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/tool/AGENT_HANDOFF.md`の成果回収ルールを遵守する。

## R05-A1のAgent作業
A. 12指標・27変種と係数ID、登録値・候補値、単位・分母・地域・年・status・scientific_approvalを対応付ける。明示的ID一致・適用ルール以外で断定しない。**A05に表示された診断値から係数を逆推定して「使用係数」と主張しない**。
B. 45件baseline／249件research candidatesの個別ID、NULL/非該当、出典・計算規則・適用条件・地域移転・未承認HOLDを分類し、数値は公開可能な台帳のみ使用。
C. P6-02/P6-03の原単位Mission/K1から既存に利用できる`indicator→coefficient→value→rule→source→run`の参照経路とギャップを図示する。権限外の私用原典は公開しない。
D. 読取専用Adapterの最小JSON APIを設計：選択した`unit_kind,unit_id,metric_id,variant_id,scenario`を受け、`indicator,coefficient/value candidate,unit,denominator,year,region,source,rule,run,status,limitations,approval,linkage_confidence`を返す。リンクの確証が無ければ`link_status:'UNVERIFIED'`・警告を返し、参考候補と基準登録値を分離。
E. 最小UIはLIT-ESの選択Inspectorに「原単位・根拠」read-only欄。診断値、候補、適用不可、欠測、元値と推定候補を分け、IDクリックで来歴表示。今回A1ではUIを実装しない。R05-A2の実装・受入計画だけ定義。
F. 設定/版/入力SHA・承認条件のfingerprintを記録し、既存演算のREUSE/UPDATE/NEW/HOLDを判定。値再計算なし。

## 必須納品物（成果実体）
- `R05-A1_INDICATOR_COEFFICIENT_LINK_REGISTER.csv`（12/27・link certainty）
- `R05-A1_BASELINE_CANDIDATE_AUDIT.csv`（45 baseline／249 research を明確に分離）
- `R05-A1_LINEAGE_GAPS.csv`（indicator/value/rule/source/runの欠落とHOLD）
- `R05-A1_READ_ONLY_API_CONTRACT.json` + 少数の**非機密**fixture（承認状態・NULL・不一致を含む）
- `R05-A1_API_UI_DESIGN.md`、`R05-A1_OPEN_ISSUES.md`
- `R05-A1_TECHNICAL_REPORT.md`、**図版付き`R05-A1_TECHNICAL_REPORT.html`、原図SVG**
- `RUN_MANIFEST.json`、テストログ、全成果SHA・バイト数、公開/非公開分離、入力の検査先。
- 完成ZIP/ディレクトリは資産IDを事前登録して`<ASSET_ID>_<VERSION>_<YYYYMMDD>_<PRIVATE|PUBLIC>`形式にし、元ファイルを上書きしない。

## 受入条件と停止ゲート
1. 12指標・27変種の実ID対応、45 baseline・249 research候補の数・重複・状態・分母を実ファイルで検証。
2. 係数が正式適用可能との虚偽表示がない。出典やRunが欠ける場合は正直にHOLD。
3. 変換契約・fixtureのRead-only実行試験、元DBと評価データ不変、図版とリンクが機能。
4. GitHub/Private Library/Macの正本・可視性・SHA/内容同一性を別々に報告。
5. 人間の判断が必要な科学的採否を**明示的な質問/決定表**で示す。**このAgentは自分で承認しない**。
6. **STOP_AT_DIRECTOR_REVIEW**：R05-A1実成果を親側へ渡して停止。研究責任者の検収前にR05-A2・R06・R07等へ進まない。

## 厳守
既存LIT-AE Release、R03成功版、A05既存評価ZIP、既存係数SQLite/台帳・原単位値への書込・削除禁止。科学的未承認係数を正式評価へ反映しない。AI対話・KG全体統合はR09へ延期。別の論文・過年度資料を根拠なしに原単位値へ付けない。

## 実行状態
**作業指示のみ作成。Agentの実行・成果納品・検収はまだ実施していない。**
