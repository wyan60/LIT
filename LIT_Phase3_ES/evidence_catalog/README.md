# LIT-ES — 指標・原単位・原典の統合管理（実数値を含む）

**基準日：2026-12-21｜対象：12指標（EC 2、PR 6、EN 4）**

このディレクトリは、単なるメタ情報ではなく、**指標定義 → 原単位の実数値 → 計算方法・原典・検証履歴**を再現可能なIDで結ぶためのカタログです。

## 1. 指標定義・分母・適用用途

- [INDICATOR_CATALOG.csv](catalog/INDICATOR_CATALOG.csv) — 12指標の `item_id`、`coefficient_id`、分母、単位、空間範囲。
- [個別の整備経緯](indicators/) — それぞれの達成点と未解決課題。

## 2. 原単位DB・実数値台帳

- **[正式版DB登録値45件](catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv)** — `value_id, coefficient_id, rule_id, value, unit, reference_year, status` など。LIT-ES v1.0-rc1のSQLite登録値を棚卸しした実体。**DBへの登録は学術的承認ではない**。
- **[K18u研究候補249行](catalog/COEFFICIENT_REGISTRY_K18U_RESEARCH_CANDIDATES.csv)** — `coefficient_id, sector, use_label, area_class, metric, sample_n, q1, median, q3, status` など。**研究候補であり、正式版45件に自動統合・置換しない**。
- **K18候補の指標対応**：`sector=nonresidential` → `EN-04`、`sector=residential_household` および `residential_multiunit` → `EN-03`。住宅と非住宅の値は分母と範囲を検証してから適用。
- **標本数不足の行**：公開CSVには不足状態のみを記録。欠測・非該当と消費量ゼロを混同しない。

## ローカルで統合SQLiteを生成する

リポジトリを取得後、次のコマンドで原単位値を含む**新規SQLite**を生成できます。元のv1.0-rc1 DBには触れません。

```bash
python3 LIT_Phase3_ES/evidence_catalog/tools/build_integrated_registry.py
```

生成先：`LIT_Phase3_ES/evidence_catalog/local_build/lit_es_coefficient_catalog.sqlite`（**Git管理対象外にしてください**）。

- `indicators`：12定義
- `baseline_values`：45件の登録値
- `research_candidates`：249件の研究候補
- `sources`：原典16件
- `baseline_with_indicators`、`research_with_indicators`、`all_numeric_values`：横断検索用ビュー

**注意**：生成SQLiteは研究資料の統合検索用です。LIT本体が実際に参照する既存DBを置換するものではありません。原典の行単位lineageと計算規則の全移植は未解決です。

## 地域依存性・他地域への移転（暫定）

- [12指標の地域移転プロファイル](catalog/INDICATOR_TRANSFER_PROFILES.csv)：A/B/C、条件変数、移転時に必要な地域データ、推奨再推定方法。
- [地域移転の判定・保守規約](maintenance/REGIONAL_TRANSFER_POLICY.md)：原単位の値・計算規則・対象地域データを別々に管理。
- 生成DBの `indicator_transfer_profiles`（12件）、`baseline_transfer_review`（45件）、`candidate_transfer_review`（249件）で、各係数の適用範囲を**未審査のまま**検索できます。
- **数値の更新や移転承認は行っていません。** ほかの地域で使う場合は原典条件・用途・気候・基準年・分母を別途検証します。

すでにローカルDBを作った場合、新しいファイル名を指定して生成してください。

```bash
python3 LIT_Phase3_ES/evidence_catalog/tools/build_integrated_registry.py \
  --output LIT_Phase3_ES/evidence_catalog/local_build/lit_es_coefficient_catalog_transfer_v01.sqlite
```

## 3. 原典・検証・改訂履歴

- [正式版DBの原典索引](catalog/SOURCE_REGISTER_BASELINE.csv) — `source_id`。
- [制限付き出典を含む公開用参照](catalog/SOURCE_REGISTER_PUBLIC.csv) — 実データは含まない。
- [工程監査台帳](maintenance/STAGE_REGISTER_AUDIT.csv) — ファイル所在、再計算、判定の状態。
- [整備工程の叙述履歴](maintenance/STAGE_REGISTER.md) と [研究判断](maintenance/DECISION_LOG.md)。
- [未解決課題](maintenance/OPEN_ISSUES.md)。
- [更新・再現性の共通規約](maintenance/RESEARCH_RECORD_SKILL.md)。
- [公開審査状況](maintenance/RELEASE_REVIEW.md)。

## 連結キーと再現性

正式版SQLite（Mac側マスター、原版は改変しない）の関係：
```text
evaluation_items.item_id
  └─ coefficient_definitions.item_id → coefficient_definitions.coefficient_id
       ├─ coefficient_values.coefficient_id → coefficient_values.value_id
       │    ├─ coefficient_values.rule_id → calculation_rules.rule_id
       │    └─ coefficient_lineage.value_id → source_observations.observation_id
       │         → source_artifacts.artifact_id → data_sources.source_id
       └─ applicability_rules.coefficient_id → classification_system + class_code
```
K18uは**拡張の別系列**であり、ID体系が正式DBとは異なります。正式値の `value_id` とK18uの `coefficient_id` は直接結合しません。対応は `sector` と `metric`、用途・規模・対象年等の審査後にバージョン付きの明示的クロスウォークで管理します。

## ES-K19：既存45係数の出典系譜監査

[ES-K19監査計画・Mac実行手順](maintenance/ES-K19_LINEAGE_AUDIT_PLAN.md) と [読み取り専用監査スクリプト](tools/audit_reference_lineage.py) を追加しました。数値・規則ID・系譜リンクを45件ごとに検証し、欠損は未確認のまま記録します。**現時点では正式版SQLiteとの比較結果は未取得です。**

## 既知の保留事項

1. 45件のDB登録値は正式版への収録状況であって、すべて承認されたとは限らない。
2. K18uの研究用統計は一部で初期集計と値が異なる。計算条件の差分を解消するまで適用承認しない。
3. DECCの原CSV・個票と限定公開資料はGitHubに含めない。
4. Macの所在監査32件の検出は資料の網羅性を示さない。既存`LIT_ES_MASTER`保管庫との継続照合が必要。
5. 原典と係数値の行単位完全トレーサビリティは**SQLite内のlineage・source観測・計算規則の移植検証が未完了**。ここを次の作業とする。


## ES-M02：土地利用景観区分図を基盤とする二系列並列評価（設計採用、2026-12-21）

[正式アーキテクチャ](maintenance/ES-M02_SPATIAL_EVALUATION_ARCHITECTURE.md)。

GeoFM景観区分と土地利用区分の対応・部分対応・不一致を整理し、施設農業等は施設情報で補正。**10m土地利用景観区分図**を共通基盤に、Z03地域カルテ（32ゾーン）と同質土地利用景観ポリゴン（Z03境界で分割しない）を**並列に生成・評価**。2つは異なる目的の評価結果であり、相互に加算しない。

これは正式に採用した設計であり、**二系列の実データ生成・計算エンジン一般化・Viewer接続は未実装**。元の景観区分・土地利用区分は保持し、16区分の正式な対応表・確定ラスタから作業する。

## ES-M01：Zone×土地利用景観×指標の評価プレビュー（2026-12-21）

[実装と入力仕様](maintenance/ES-M01_EVALUATION_MODULE_PLAN.md)／[計算スクリプト](tools/evaluate_zone_landscape.py)／[合成契約テスト](tools/test_evaluate_zone_landscape.py)。

既存の統合SQLiteを読み取り専用で使用し、明示された`value_id`・数量・分母・地域コードから**暫定評価**を生成。適用係数・景観区分の自動推定、地域移転承認は行わない。ES-K19の未解決4係数に対応する2規則は一時ブロック。**現状は合成検証のみで、実際のZ03×16区分データ接続は未実施。**

ES-K19基礎監査結果は[区切り報告](maintenance/ES-K19_BASELINE_AUDIT_CLOSEOUT_20261221.md)を参照。算術一致41/45、1件不一致、3件条件保留。残件は[Issue #1](https://github.com/wyan60/LIT/issues/1)で追跡する。

## 管理方針

原典と評価用DBの正式版はMacで維持する。GitHubのCSVは公開可能な数値スナップショットと研究経緯を追跡するための管理版で、SQLite DBの代替として即時実行することは想定しない。正式採用は用途・単位・年度・版・出典・再計算を審査して明示的に承認する。
## ES-M02-A01 第1回診断実行（2026-12-22）
[進捗・再開点](maintenance/ES-M02-A01_v0.1/PROGRESS.md) · [技術報告 Markdown](maintenance/ES-M02-A01_v0.1/TECHNICAL_REPORT_JA.md) · [図版入りHTML](maintenance/ES-M02-A01_v0.1/TECHNICAL_REPORT_JA.html) · [実行マニフェスト](maintenance/ES-M02-A01_v0.1/RUN_MANIFEST.json)。10m有効167,245セル、旧藤沢界内raw診断115,833セル、正式価格割当0。Z03/Fine15二系列の診断集計を実行、正式面・本体Viewerは保留。原本・私的派生データは非公開。

## ES-M02-A01 第2回診断実行（2026-12-22、v0.2.1）
[進捗・再開点](maintenance/ES-M02-A01_v0.2/PROGRESS.md) · [技術報告 Markdown](maintenance/ES-M02-A01_v0.2/TECHNICAL_REPORT_JA.md) · [図版入りHTML](maintenance/ES-M02-A01_v0.2/TECHNICAL_REPORT_JA.html) · [実行マニフェスト](maintenance/ES-M02-A01_v0.2/RUN_MANIFEST.json)。40ユニークPNG再モザイク、公式座標変換・2026行政界、10m診断raw候補115,833、40感度条件、OCR追加評価とViewer診断。正式価格面0、旧footprint被覆採用停止。非公開原本・派生空間データはLibrary。

## ES-M02-A01 第3回診断実行・Tool化（2026-12-22、v0.3.0）
[Tool契約](maintenance/ES-M02-A01_v0.3/tool/TOOL_CONTRACT.md) · [Agent成果回収](maintenance/ES-M02-A01_v0.3/tool/AGENT_HANDOFF.md) · [進捗](maintenance/ES-M02-A01_v0.3/PROGRESS.md) · [報告MD](maintenance/ES-M02-A01_v0.3/TECHNICAL_REPORT_JA.md) · [図版HTML](maintenance/ES-M02-A01_v0.3/TECHNICAL_REPORT_JA.html) · [manifest](maintenance/ES-M02-A01_v0.3/RUN_MANIFEST.json)。旧53 Script一致、未登録1件・原コード6件を登録。新5708候補線、公式線holdout移動不採用、既存OCR371候補を再利用。価格未採用。既存資産の再処理を省略。

## ES-M02-A01 第4回診断実行（2026-12-22、v0.4.0）
藤沢3局所タイルで約466mの共通移動候補、未使用空間5,893点の転用で距離中央値15.37→0.66m。36候補線のAI目視分類、補正・道路ID・価格は未採用。 [Tool契約](maintenance/ES-M02-A01_v0.4/tool/TOOL_CONTRACT.md) · [進捗](maintenance/ES-M02-A01_v0.4/PROGRESS.md) · [報告MD](maintenance/ES-M02-A01_v0.4/TECHNICAL_REPORT_JA.md) · [図版HTML](maintenance/ES-M02-A01_v0.4/TECHNICAL_REPORT_JA.html) · [manifest](maintenance/ES-M02-A01_v0.4/RUN_MANIFEST.json)

## ES-M02-A01 v0.4.1 利用者指摘補遺（2026-12-22）
Tile 05/06の固定変位の市域別診断。06藤沢市内中央値0.661m、3m以内89.00%、市域外75.26%（茅ヶ崎）の参照資料未検証。正式補正・価格未採用。 [報告MD](maintenance/ES-M02-A01_v0.4.1/TECHNICAL_REPORT_JA.md) · [図版HTML](maintenance/ES-M02-A01_v0.4.1/TECHNICAL_REPORT_JA.html) · [Tool補遺](maintenance/ES-M02-A01_v0.4.1/tool/TOOL_CONTRACT.md) · [進捗](maintenance/ES-M02-A01_v0.4.1/PROGRESS.md)

## ES-M02-A01 v0.8.0 診断成果凍結・DM01完了（2026-12-22）
統合14,417線、10m診断167,245セル、茅ヶ崎10,037筆を凍結。v0.5〜v0.8.0の版別コード・ログ・成果の所在を回収・索引化。追加計算0。正式価格・利用条件・絶対位置・Viewer保留。[報告MD](maintenance/ES-M02-A01_DM01_closeout_v1.0/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-A01_DM01_closeout_v1.0/TECHNICAL_REPORT_JA.html)・[版別系譜](maintenance/ES-M02-A01_DM01_closeout_v1.0/VERSION_LINEAGE.csv)・[アーカイブ索引](maintenance/ES-M02-A01_DM01_closeout_v1.0/ARCHIVE_REGISTER.csv)・[実コード索引](maintenance/ES-M02-A01_DM01_closeout_v1.0/SCRIPT_MEMBER_REGISTER.csv)・[ログ索引](maintenance/ES-M02-A01_DM01_closeout_v1.0/RUN_LOG_MEMBER_REGISTER.csv)・[再利用工程](maintenance/ES-M02-A01_DM01_closeout_v1.0/WORKFLOW_STAGE_MAP_v0.8.0.json)・[凍結判断](maintenance/ES-M02-A01_DM01_closeout_v1.0/FREEZE_ACCEPTANCE.md)。

## ES-M02-A02 v0.1（2026-12-22）16景観区分・経済性の診断評価基盤
凍結v0.8.0の地価代理面・C11/Z03格子・既存C12 GH315候補形状を再利用。A01の道路・地価面再計算なし。167,245セル・面積保存、GH50/75%比較、4近傍同質ポリゴン2案7,255/7,264件、Z03×16区分352行、両系列の地価代理集計一致を確認。GHコード160・分類閾値・近傍・価格単位・収益率は未承認。 [報告MD](maintenance/ES-M02-A02_eval_base_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-A02_eval_base_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json)・[進捗](maintenance/ES-M02-A02_eval_base_v0.1/PROGRESS.md)。
## ES-M02-A03 v0.1（2026-12-22）生産性診断
A02格子・GH被覆・既存同質ポリゴンID・C11 H27参照を再利用。H27市町所属だけ新規付与。PR6指標9シナリオを条件付き実行し6経路の面積・金額代理総量一致。PR03/05/06藤沢旧係数限定、GH-A/B 3仮説は正式HOLD、GH-C未算入。異年度・売上・出荷額は合算せず、正式採用なし。A01/A02・原単位DB無変更。[報告MD](maintenance/ES-M02-A03_productivity_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-A03_productivity_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](maintenance/ES-M02-A03_productivity_v0.1/RUN_MANIFEST.json)。

## ES-M02-A04 v0.1（2026-12-22）環境性診断
既存K14/Z03とK18r/u、A02ポリゴンを再利用、森林・田の同質景観配分、EN04用途規模別延床・一次エネルギー・電力の部分感度を追加。K14旧結果を維持し、EN03再配分・K19・全燃料CO₂・正式原単位を保留。 [報告MD](maintenance/ES-M02-A04_environment_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-A04_environment_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](maintenance/ES-M02-A04_environment_v0.1/RUN_MANIFEST.json)・[進捗](maintenance/ES-M02-A04_environment_v0.1/PROGRESS.md)。

## ES-M02-A05 v0.1（2026-12-22）統合評価・検証
A02/A03/PR03訂版/A04統合、12指標27組合せ、3系列の総量保存。105技術チェック、20地点診断候補、独立Viewerロジック検証を完了。科学的採択・独立参照・実ブラウザ検証は保留。 [報告MD](maintenance/ES-M02-A05_integrated_validation_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-A05_integrated_validation_v0.1/TECHNICAL_REPORT_JA.html)・[検証計画](maintenance/ES-M02-A05_integrated_validation_v0.1/VALIDATION_PLAN.md)・[manifest](maintenance/ES-M02-A05_integrated_validation_v0.1/RUN_MANIFEST.json)・[進捗](maintenance/ES-M02-A05_integrated_validation_v0.1/PROGRESS.md)。

### A05実用性評価設計補遺（2026-12-22）
ユーザー確認の授業原則：ストック（貯金）とフロー（利息）の循環の持続可能性を評価。実装解釈、次の説明仮説、時系列検証条件を [MD](maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.1.md)・[図版HTML](maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.1.html) に記録。既存計算・係数・採否は未変更。

**A05実用性設計補遺 v0.2（履歴）**：フローの一部をストックへ還元し蓄積を増やす循環と、通常のフロー利用、過剰取り出しによるストックの消費・劣化・破壊を区別。 [MD](maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.2.md)・[図版HTML](maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.2.html)・[図版原本](maintenance/ES-M02-A05_integrated_validation_v0.1/stock_flow_cycle_v0.2.svg)。v0.1を履歴保存、計算・係数は無変更。

**A05実用性設計補遺 v0.3（現行）**：ユーザー授業図を参考に再生可能な供給力・需要・オーバーシュートの比較を追加。既存循環図・収支を保持、正式EF/BC勘定は未実施、原図は非公開。 [MD](maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.3.md)・[図版HTML](maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.3.html)・[新規模式図SVG](maintenance/ES-M02-A05_integrated_validation_v0.1/stock_flow_supply_demand_v0.3.svg)。

**A06 v0.1（2026-12-22）地域内部ストック・フロー比較**：既存A05から景観型とZ03の比較集計、分母率、GH50/75感度、20候補レビュー。204機械検証合格、独立参照検証保留。 [MD](maintenance/ES-M02-A06_stock_flow_profiles_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-A06_stock_flow_profiles_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](maintenance/ES-M02-A06_stock_flow_profiles_v0.1/RUN_MANIFEST.json)・[進捗](maintenance/ES-M02-A06_stock_flow_profiles_v0.1/PROGRESS.md)。

**A01〜A06 DM01中間棚卸し v1.0（2026-12-22）**：実施済み工程の現行版・旧版の区別・資産所在・再利用・残課題を統合。17既存成果の登録SHAと従前回読コピー一致・Library現在メタデータ一致、8 ZIP CRC PASS。再実行なし。 [MD](maintenance/ES-M02_DM01_checkpoint_v1.0/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02_DM01_checkpoint_v1.0/TECHNICAL_REPORT_JA.html)・[索引](maintenance/ES-M02_DM01_checkpoint_v1.0/ARCHIVE_INDEX.csv)・[manifest](maintenance/ES-M02_DM01_checkpoint_v1.0/RUN_MANIFEST.json)。
**A07 v0.1（2026-12-22）**：2015年市町別商業・工業候補で既存分母を増補、12系列と4バンド回読合格、候補のみ。 [MD](maintenance/ES-M02-A07_completion_preflight_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-A07_completion_preflight_v0.1/TECHNICAL_REPORT_JA.html)・[候補表](maintenance/ES-M02-A07_completion_preflight_v0.1/COEFFICIENT_CANDIDATES.csv)・[manifest](maintenance/ES-M02-A07_completion_preflight_v0.1/RUN_MANIFEST.json)。
**A08 v0.1（2026-12-22）**：EN03国勢調査小地域配分とK14全ゾーン再現、EN04電力由来条件付きCO₂, PR03原典監査（4市町施設野菜面積秘匿・残差HOLD）。 [MD](maintenance/ES-M02-A08_remaining_candidates_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-A08_remaining_candidates_v0.1/TECHNICAL_REPORT_JA.html)・[PR03監査](maintenance/ES-M02-A08_remaining_candidates_v0.1/PR03_SOURCE_AUDIT.csv)・[manifest](maintenance/ES-M02-A08_remaining_candidates_v0.1/RUN_MANIFEST.json)。

**DM01 計算結果カタログ v2.0（2026-12-22）**：A01〜A08の21計算成果＋2管理成果を非破壊棚卸し（418 ZIPメンバーSHA、12指標36シナリオ、旧81集計行）。PR05/06・EN03・EN04電力の最新候補を明示し、PR03非施設残差・EN04全燃料CO₂はNULL/HOLD。A05 Viewer/A06旧版は保持、正式採用なし。 [指標索引](maintenance/ES-M02_DM01_result_catalog_v2.0/METRIC_CATALOG.csv)・[GIS/集計索引](maintenance/ES-M02_DM01_result_catalog_v2.0/SERIES_LOCATOR.csv)・[MD](maintenance/ES-M02_DM01_result_catalog_v2.0/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02_DM01_result_catalog_v2.0/TECHNICAL_REPORT_JA.html)・[manifest](maintenance/ES-M02_DM01_result_catalog_v2.0/RUN_MANIFEST.json)。

**EV01 v0.1（2026-12-22）**：A05/A06/A07/A08既存計算からGH50/75各16型×36シナリオのプロフィール（1,152行）、機能分母、8知識候補を作成。92技術チェック合格。上流再計算なし、科学的受入・独立検証は保留。次段階EV02同型内の対照・反例分析。 [MD](maintenance/ES-M02-EV01_landscape_profiles_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-EV01_landscape_profiles_v0.1/TECHNICAL_REPORT_JA.html)・[知識候補](maintenance/ES-M02-EV01_landscape_profiles_v0.1/KNOWLEDGE_CANDIDATES.csv)・[manifest](maintenance/ES-M02-EV01_landscape_profiles_v0.1/RUN_MANIFEST.json)。

**EV02 v0.1（2026-12-22）**：既存14,519ポリゴンの同型内分布512行と対照18組（32固有ポリゴン）。85機械＋8 GIS表示チェック。景観形態と土地用途・対象機能・時点差を区別する9知識候補。対照事例は無作為標本ではなくH27は計算入力でもあるため独立検証は保留。125m・原単位・既存GIS・計算値を変更せず、EV03へ。 [MD](maintenance/ES-M02-EV02_within_class_contrasts_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-EV02_within_class_contrasts_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](maintenance/ES-M02-EV02_within_class_contrasts_v0.1/RUN_MANIFEST.json)。

**EV03 v0.1（2026-12-22）**：EV01/EV02固定資産から三軸の型間・型内関係252行、対象面積率×適用比率分解256行、7知識候補を整理。393機械チェック。負・正の相関の集計尺度依存性、共有分母、ストックとフロー、推定範囲を区別する。因果・独立精度・持続可能性判定は未確定、上流・125mを変更せず。 [MD](maintenance/ES-M02-EV03_tradeoffs_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-EV03_tradeoffs_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](maintenance/ES-M02-EV03_tradeoffs_v0.1/RUN_MANIFEST.json)。

**EV03A v0.1（2026-12-22）**：ユーザー要請により地価代理×水田・旧畑作・施設農業を比較。30地価分布、66関連、96型別行、47チェック。農業機能対象面積加重の立地地価、公式由来限定、対象面積当たり原単位を分ける。原単位一定の場合は相関未定義、旧畑作部分適用保留。農地実取引や利益・因果を推定しない。 [MD](maintenance/ES-M02-EV03A_agriculture_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-EV03A_agriculture_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](maintenance/ES-M02-EV03A_agriculture_v0.1/RUN_MANIFEST.json)。

**EV-DM01 v1.0（2026-12-22）**：EV01–EV03Aの検証方法・結果・解釈を総括。4工程の617機械＋8 GIS検証（延べ数）、28知識候補、16人間判断、10改善・次工程課題、原図版25点。今回67原本照合、Private ZIP61memberと2 Library回読一致。ユーザーは説明可能性検証を一区切りと判断、独立精度と科学採用は保留。基準シナリオ＋オンザフライのViewer方針のみ承認、EV04未着手、上流計算不変。 [MD](maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/TECHNICAL_REPORT_JA.md)・[図版HTML](maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/TECHNICAL_REPORT_JA.html)・[人間判断](maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/HUMAN_DECISIONS.csv)・[Viewer方針](maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/VIEWER_REQUIREMENTS.md)。

**PR-03 表示名 v1.0.1**：露地畑作（表示名のみ。暫定等の状態は原単位DBへ分離）。内部識別子・旧版・係数不変。[表示名ポリシー](maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/DISPLAY_LABEL_POLICY_v1.0.1.json)。
