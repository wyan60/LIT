# LIT Master Catalog v0.1
2026-12-22 — 初期登録（所在照合段階、全資産の検証完了ではない）

## 管理原則
GitHub・Mac・Google Drive の三拠点を論理的に統合する。既存専門台帳を正本として参照し、複製しない。Downloads は登録対象外。Phase2 operations は中間レポート・検証記録・実行環境を含む保存対象であり、当面削除しない。重複のみを理由に削除しない。非公開原典・個人情報・共有権限情報は公開台帳に転記しない。

## 資産索引（初期）
| ID | 資産 | GitHub参照 | Mac/Drive所在（棚卸し報告に基づく） |
|---|---|---|---|
| LIT-ARC-C11-001 | C11/C12景観研究 | [C series](https://github.com/wyan60/note/tree/main/C_series_geofm_japan) | Drive: GeoAI Platform/C_series/C11_C12_Research_Archive |
| LIT-ARC-P1-001 | Phase1 GEE Beta | [Phase1](https://github.com/wyan60/note/tree/main/C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit) | Drive: GeoAI Platform/C_series/LIT-P1-07_Phase1_Local_Archive_v01 |
| LIT-BAK-P1-001 | Phase1 backup | Phase1 README参照 | Drive: GeoAI Platform/LIT-P1-08_Fujisawa_Backup_v01.zip |
| LIT-P2-001 | Phase2 v1.0 Local Research Edition | [Phase2](https://github.com/wyan60/note/tree/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2) | Mac: ~/LIT/LIT_Phase2_v1.0 |
| LIT-P3-ES-001 | Phase3 ES | [ES evidence catalog](../LIT_Phase3_ES/evidence_catalog/) | Mac: ~/LIT/LIT_Phase3_ES |
| LIT-SRC-ES-M02-001 | 藤沢市R8固定資産税路線価 | [source register](../LIT_Phase3_ES/evidence_catalog/catalog/ES_M02_FUJISAWA_ROSENKA_SOURCE_REGISTER_v01.csv) | 非公開原本所在は既存台帳参照。Drive移管未実施 |
| LIT-AGENT-001 | Agent infrastructure | Phase2研究記録参照 | Mac: LIT_Agent_Archive / Tools / References / Control / Workspace（役割別管理） |

## 既存専門台帳
- C11/C12: Drive 完全版 SHA256SUMS.txt（509件の既存記録）、統合ルート31件の部分台帳。全数再検証未実施。
- Phase1: Phase1 README、Asset Catalog v01、Fujisawa Manifest v12、Runbook v04。
- Phase2: Mac release/release_manifest.json, release/SHA256SUMS.txt, documentation/FORMAL_ACCEPTANCE.md, PRESERVATION_SUMMARY.json。正式承認記録を現行状態の参照元とする。
- Phase3: [既存ES台帳](../LIT_Phase3_ES/evidence_catalog/) と Mac evidence_catalog/LIT_ES_MASTER。公開台帳と非公開原典を区別する。

## DM01 監査状態
Mac全数調査報告: Phase2 48,515件、Phase3 1,267件、計49,782件、4,083,924,151 bytes、エラー0。これはメタデータ調査であり全数ハッシュ検証ではない。
GitHubのnoteとLITを別リポジトリとして扱う。MacのLIT_GitHubはnoteの作業コピーでありLITリポジトリではない。
Driveの既存台帳は部分的に確認済み。三拠点の内容一致・最新版・正本の判定は継続課題。

## 次工程
ASSET_REGISTER、LOCATION_REGISTER、CATALOG_REGISTER、DEPENDENCY_REGISTER、OPEN_ISSUES、AUDIT_LOGを整備する。所在確認と内容検証を別ステータスで管理する。新規成果は生成→検証→正式保存→台帳登録→検索確認を完了条件とする。

## 必須入口
LIT開発開始・継続・資料探索前に [管理規程](MANAGEMENT_POLICY.md) を必ず参照する。[データセット台帳](DATASET_REGISTER.csv) と [研究原典台帳](REFERENCE_REGISTER.csv) を用途に応じて検索する。

## 起動時の入口
新規LITチャットでは本READMEと[管理規程](MANAGEMENT_POLICY.md)のみを初回参照し、必要な台帳へ選択的に進む。全件走査不要。[データセット台帳](DATASET_REGISTER.csv)・[研究原典台帳](REFERENCE_REGISTER.csv)。

## 横断設計
[DM01技術報告](../reports/DM01_Asset_Knowledge_Computation_Report_v1.0.md)・[横断仕様v0.6補遺](../specifications/LIT_Cross_Phase_Specification_v0.6.md)。

## 現行横断設計・演算再現性
[報告v1.1](../reports/DM01_Asset_Knowledge_Computation_Report_v1.1.md)・[仕様v0.7](../specifications/LIT_Cross_Phase_Specification_v0.7.md)。[Script](SCRIPT_REGISTER.csv)、[Run](RUN_REGISTER.csv)、[Workflow](WORKFLOW_REGISTER.csv)、[Computation](COMPUTATIONAL_ASSET_REGISTER.csv) は初期空台帳。必要時のみ参照する。

## DM01完了（2026-12-22）
管理基盤初期整備を完了。上記初期整備予定の台帳は作成済み。F01–F03の結果と残課題は[最終報告v1.2](../reports/DM01_Asset_Knowledge_Computation_Report_v1.2.md)を参照。知識・演算管理を今後のES開発で強化する。全資産監査・演算再現性は未完了。

技術報告は図版入りHTML版を必須とする（管理規程参照）。[DM01 HTML版](../reports/DM01_Asset_Knowledge_Computation_Report_v1.2.html)・[図版原本](../reports/DM01_figures/)。

## 再利用Tool・Agent計算Asset（2026-12-22）
[LIT Road Price Map Toolkit v0.3.0](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/tool/TOOL_CONTRACT.md)を開発版として登録。取得Viewerから評価までのScript IDを工程マップで連結し、既存実行はREUSE、新規・変更依存のみ処理する。[Agent成果回収契約](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/tool/AGENT_HANDOFF.md)を管理規程に追加。検証済み実体の回収・登録を完了条件とする。

## ES-M02-A01 現行成果とTool凍結（2026-12-22）
計算成果v0.8.0を凍結しDM01補完棚卸しを実施。追加地理計算なし。[報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/TECHNICAL_REPORT_JA.html)・[凍結判断](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/FREEZE_ACCEPTANCE.md)・[演算索引](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/SCRIPT_MEMBER_REGISTER.csv)・[再利用工程](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/WORKFLOW_STAGE_MAP_v0.8.0.json)・[補完保存照合](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/RECOVERY_RECEIPT.json)。50実コードの版・SHA・保存ZIPメンバーを索引化（旧43件追補）、15中間成果のみ補完。今後は当該版の検証済み既存資産を最優先でREUSEし、明確な再開・依存変更がなければ再処理しない。診断価格単位等の未承認は維持。

## ES-M02-A02 v0.1（2026-12-22）16景観区分・経済性の診断評価基盤
凍結v0.8.0の地価代理面・C11/Z03格子・既存C12 GH315候補形状を再利用。A01の道路・地価面再計算なし。167,245セル・面積保存、GH50/75%比較、4近傍同質ポリゴン2案7,255/7,264件、Z03×16区分352行、両系列の地価代理集計一致を確認。GHコード160・分類閾値・近傍・価格単位・収益率は未承認。[報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json)・[進捗](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/PROGRESS.md)。
## ES-M02-A03 v0.1（2026-12-22）生産性診断
A02格子・GH被覆・既存同質ポリゴンID・C11 H27参照を再利用。H27市町所属だけ新規付与。PR6指標9シナリオを条件付き実行し6経路の面積・金額代理総量一致。PR03/05/06藤沢旧係数限定、GH-A/B 3仮説は正式HOLD、GH-C未算入。異年度・売上・出荷額は合算せず、正式採用なし。A01/A02・原単位DB無変更。[報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_productivity_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_productivity_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_productivity_v0.1/RUN_MANIFEST.json)。

## ES-M02-A04 v0.1（2026-12-22）環境性診断
ES-K14既存Z03・K18r/u・A02格子と同質景観IDを再利用し、EN01/02の新規ポリゴン配分、EN04用途規模別延床・条件付き部分エネルギーを診断。EN03細分・K19不一致・全燃料CO₂と原単位正式承認は保留。6集計経路・GIS回読・Library回読一致。 [報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/RUN_MANIFEST.json)。

## ES-M02-A05 v0.1（2026-12-22）統合・検証
12指標・27指標/シナリオ、Z03とGH50/75の並列評価を統合。105技術確認は合格、20地点を目視候補として選択、科学的検証はこれから。独立Viewerの実機確認は保留。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/TECHNICAL_REPORT_JA.html)・[計画](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/VALIDATION_PLAN.md)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/RUN_MANIFEST.json)・[進捗](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/PROGRESS.md)。

## ES-M02-A06 v0.1（2026-12-22）地域内部プロフィール
既存A05から64グループ×27指標、面積クロス表、GH分類感度、20レビュー候補を生成。204機械確認合格、独立検証・実ブラウザは保留。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A06_stock_flow_profiles_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A06_stock_flow_profiles_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A06_stock_flow_profiles_v0.1/RUN_MANIFEST.json)・[進捗](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A06_stock_flow_profiles_v0.1/PROGRESS.md)。

## ES-M02 A01〜A06 中間棚卸し v1.0（2026-12-22）
現行17件（8 ZIP、9 HTML）の登録SHAと従前回読コピーの現時点照合・Library現在メタデータ・ZIP CRC合格。新規GIS処理なし。174 Script版行、141 Run行、27 Workflow行、51演算行（履歴含む）。診断実行と科学的受入を区別。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_checkpoint_v1.0/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_checkpoint_v1.0/TECHNICAL_REPORT_JA.html)・[索引](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_checkpoint_v1.0/ARCHIVE_INDEX.csv)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_checkpoint_v1.0/RUN_MANIFEST.json)。
## ES-M02-A07 v0.1（2026-12-22）
既存A03分母を固定したPR05/06市町別候補の欠測補完。12系列・4バンド回読PASS。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A07_completion_preflight_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A07_completion_preflight_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A07_completion_preflight_v0.1/RUN_MANIFEST.json)。PR03/EN03/EN04は継続。
## ES-M02-A08 v0.1（2026-12-22）
EN03の国勢調査原典回収・細分配分（K14全31ゾーン一致）、EN04電力由来のみ換算、PR03の2015原典監査（施設分離HOLD）。6系列・6バンド回読PASS。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A08_remaining_candidates_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A08_remaining_candidates_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A08_remaining_candidates_v0.1/RUN_MANIFEST.json)。正式採用と独立検証保留。

**DM01 計算結果カタログ v2.0（2026-12-22）**：A01〜A08の21計算成果＋2管理成果を非破壊棚卸し（418 ZIPメンバーSHA、12指標36シナリオ、旧81集計行）。PR05/06・EN03・EN04電力の最新候補を明示し、PR03非施設残差・EN04全燃料CO₂はNULL/HOLD。A05 Viewer/A06旧版は保持、正式採用なし。 [指標索引](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_result_catalog_v2.0/METRIC_CATALOG.csv)・[GIS/集計索引](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_result_catalog_v2.0/SERIES_LOCATOR.csv)・[MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_result_catalog_v2.0/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_result_catalog_v2.0/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_result_catalog_v2.0/RUN_MANIFEST.json)。

**EV01 v0.1（2026-12-22）**：A05/A06/A07/A08既存計算からGH50/75各16型×36シナリオのプロフィール（1,152行）、機能分母、8知識候補を作成。92技術チェック合格。上流再計算なし、科学的受入・独立検証は保留。次段階EV02同型内の対照・反例分析。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/TECHNICAL_REPORT_JA.html)・[知識候補](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/KNOWLEDGE_CANDIDATES.csv)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/RUN_MANIFEST.json)。

**EV02 v0.1（2026-12-22）**：既存14,519ポリゴンの同型内分布512行と対照18組（32固有ポリゴン）。85機械＋8 GIS表示チェック。景観形態と土地用途・対象機能・時点差を区別する9知識候補。対照事例は無作為標本ではなくH27は計算入力でもあるため独立検証は保留。125m・原単位・既存GIS・計算値を変更せず、EV03へ。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV02_within_class_contrasts_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV02_within_class_contrasts_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV02_within_class_contrasts_v0.1/RUN_MANIFEST.json)。

**EV03 v0.1（2026-12-22）**：EV01/EV02固定資産から三軸の型間・型内関係252行、対象面積率×適用比率分解256行、7知識候補を整理。393機械チェック。負・正の相関の集計尺度依存性、共有分母、ストックとフロー、推定範囲を区別する。因果・独立精度・持続可能性判定は未確定、上流・125mを変更せず。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03_tradeoffs_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03_tradeoffs_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03_tradeoffs_v0.1/RUN_MANIFEST.json)。

**EV03A v0.1（2026-12-22）**：ユーザー要請により地価代理×水田・旧畑作・施設農業を比較。30地価分布、66関連、96型別行、47チェック。農業機能対象面積加重の立地地価、公式由来限定、対象面積当たり原単位を分ける。原単位一定の場合は相関未定義、旧畑作部分適用保留。農地実取引や利益・因果を推定しない。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03A_agriculture_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03A_agriculture_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03A_agriculture_v0.1/RUN_MANIFEST.json)。

**EV-DM01 v1.0（2026-12-22）**：EV01–EV03Aの検証方法・結果・解釈を総括。4工程の617機械＋8 GIS検証（延べ数）、28知識候補、16人間判断、10改善・次工程課題、原図版25点。今回67原本照合、Private ZIP61memberと2 Library回読一致。ユーザーは説明可能性検証を一区切りと判断、独立精度と科学採用は保留。基準シナリオ＋オンザフライのViewer方針のみ承認、EV04未着手、上流計算不変。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/TECHNICAL_REPORT_JA.html)・[工程索引](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/STAGE_INDEX.csv)・[人間判断](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/HUMAN_DECISIONS.csv)・[改善候補](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/IMPROVEMENT_QUEUE.csv)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/RUN_MANIFEST.json)。

**EV-DM01 表示名追記 v1.0.1**：PR-03「露地畑作」、原単位の状態は係数DBで管理。[人間判断・ポリシー](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/INTERPRETATION_ADDENDUM_v1.0.1.md)。

## DM02-1 三層アーキテクチャ・資産対応（2026-12-22）
ユーザー承認: L1 Tool（GEE、Python/GDAL、Road Price Toolkit）、L2 Core（Data、Knowledge、原単位DB、Computation）、L3 Application（Viewer、ES、将来Nexus）。既存Phase2仕様を置換しない横断的整理。13対象の初期棚卸しを登録。GEE Asset Catalogの歴史的参照を確認、GEEライブ資産・Phase2の実コード全数は未検証。 [対応CSV](DM02_Architecture_v0.1/ARCHITECTURE_ASSET_MATRIX.csv)・[報告MD](DM02_Architecture_v0.1/TECHNICAL_REPORT_JA.md)・[図版入りHTML](DM02_Architecture_v0.1/TECHNICAL_REPORT_JA.html)・[構成図](DM02_Architecture_v0.1/LIT_3L_ARCHITECTURE.svg)。次工程DM02-2は計算資産の選択的監査。


## DM02-2 計算資産コード所在棚卸し（2026-12-22）
Phase1 GEE・補助スクリプト64、Phase2ローカル工程Shell36、合計100件のGitHubソース所在・Git blob SHAを登録。これはScript候補の所在確認であって、GEE/ Mac実行、入力/出力Run、科学的再現性の検証完了ではない。 [CSV](DM02_Computational_Inventory_v0.1/CODE_LOCATOR_REGISTER.csv)・[技術MD](DM02_Computational_Inventory_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](DM02_Computational_Inventory_v0.1/TECHNICAL_REPORT_JA.html)・[図版](DM02_Computational_Inventory_v0.1/DM02_2_CODE_INVENTORY.svg)。次は代表工程のScript→Run→Workflow→Computation照合。



### DM02-2 v0.2 代表計算工程6件の実コード照合（2026-12-22）
Phase1 03e/04d1/04d2とPhase2 ENV-07e1/07e6/07f1のコード・既存監査報告を選択的照合。GEEとローカルの同種演算を、方法・実装・Runに分離して管理する方針。GEEライブ、Mac本体、現行再現性は未検証。[ギャップCSV](DM02_Computational_Inventory_v0.1/REPRESENTATIVE_LINEAGE_GAPS.csv)・[報告MD](DM02_Computational_Inventory_v0.1/REPRESENTATIVE_LINEAGE_REPORT_v0.2.md)・[図版HTML](DM02_Computational_Inventory_v0.1/REPRESENTATIVE_LINEAGE_REPORT_v0.2.html)・[SVG](DM02_Computational_Inventory_v0.1/REPRESENTATIVE_LINEAGE_DIAGRAM_v0.2.svg)。


### DM02-2 v0.3 再現性証跡の選択照合（2026-12-22）
代表6工程のソース・過去Run証拠・保存結果・残課題を照合。Phase2 Technical Report III v1.1の07e1–07e4では過去の96,624行／1,792,075属性比較、不一致0。07e1の生成Python・ログ・summary・入力ハッシュ参照を回読。P2-07f1の2026-12-18利用者ブラウザPASS記録も確認。これは新規の実機再実行・GEE Asset現存確認を意味しない。[6工程証跡CSV](DM02_Computational_Inventory_v0.1/REPRODUCIBILITY_EVIDENCE_MATRIX_v0.3.csv)・[MD](DM02_Computational_Inventory_v0.1/REPRODUCIBILITY_EVIDENCE_REPORT_v0.3.md)・[図版HTML](DM02_Computational_Inventory_v0.1/REPRODUCIBILITY_EVIDENCE_REPORT_v0.3.html)・[SVG](DM02_Computational_Inventory_v0.1/REPRODUCIBILITY_EVIDENCE_DIAGRAM_v0.3.svg)。


### DM02-3 共通Methodと実装の対応設計（2026-12-22）
既存Script/Run/Workflow/Computation台帳のPhase1/2代表工程との重複を選択照合。Method候補4件とViewer Workflow候補1件、Implementation関連7行を整理。GEE版とローカル版の同種演算を方法IDで接続し、実装・Runは個別維持。科学的方法とViewer buildを分離。候補段階であり、正式4演算台帳の無断変更なし。[Method候補](DM02_Computational_Inventory_v0.1/METHOD_CANDIDATES_v0.1.csv)・[実装関係](DM02_Computational_Inventory_v0.1/METHOD_IMPLEMENTATION_LINKS_v0.1.csv)・[技術報告](DM02_Computational_Inventory_v0.1/METHOD_ARCHITECTURE_REPORT_v0.1.md)・[図版HTML](DM02_Computational_Inventory_v0.1/METHOD_ARCHITECTURE_REPORT_v0.1.html)・[SVG](DM02_Computational_Inventory_v0.1/DM02_3_METHOD_IMPLEMENTATION.svg)。


### DM02-3 v0.2 Phase間の役割境界（2026-12-22）
ユーザー判断：Phase3 ESの評価計算とPhase2の景観・空間基盤では研究目的が異なり、計算Methodの重複が少ないのは正常。Method統合を強制せず、資産・入力・出力・空間単位・根拠の接続を優先する。 [Phase境界表](DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_MATRIX_v0.2.csv)・[技術報告MD](DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_REPORT_v0.2.md)・[図版HTML](DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_REPORT_v0.2.html)・[図原本](DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_DIAGRAM_v0.2.svg)。正式既存計算台帳と凍結成果は不変。

## DM02-4 共通インターフェース契約 v0.1（2026-12-22）
3層（L1 Tool・L2 Core・L3 Application）間の13インターフェースと10検証ゲートを設計案として登録。Phase固有Methodを維持し共通ID・空間時間単位・原単位・Run系譜・検証状態で接続。GEE/路線価ToolからData Core、原単位DBからES専用Computation、Viewerの基準＋オンザフライシナリオを区別。API実装・科学承認は未実施。[Interface CSV](DM02_Interface_Contracts_v0.1/INTERFACE_MATRIX_v0.1.csv)・[Gate CSV](DM02_Interface_Contracts_v0.1/GATE_REGISTER_v0.1.csv)・[MD](DM02_Interface_Contracts_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](DM02_Interface_Contracts_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](DM02_Interface_Contracts_v0.1/DM02_4_INTERFACE_ARCHITECTURE.svg)。


## DM02 知識主導のAI対話設計原則（2026-12-22）
ユーザー承認：LITは結果表示だけのViewerではなく、ボトムアップのGeoFM表現学習とトップダウンの地理的経験学習を相互媒介する、人間とAIの地理的知識形成・検証・更新プラットフォーム。Knowledge Coreは事後説明装置ではなく問題設定・方法探索・解読・知識更新の中心。AI Dialogue Engineと永続Knowledge Coreを区別する。 [設計原則MD](DM02_Knowledge_Dialogue_Principles_v0.1/DESIGN_PRINCIPLE.md)・[図版HTML](DM02_Knowledge_Dialogue_Principles_v0.1/DESIGN_PRINCIPLE.html)・[概念図](DM02_Knowledge_Dialogue_Principles_v0.1/DUAL_LEARNING_DIALOGUE.svg)。実装は今後。


## DM02-5 最小AI対話アーキテクチャ（2026-12-22）
複雑なAgent基盤を導入せず、既存MapLibre ViewerとData/Knowledge/Computation/原単位DBを薄いDialogue Adapterで接続する設計案。地図選択と質問、既存資産の検索・根拠付き分析、研究者が選択した知識の保存という3機能に限定。6対話契約と7受入試験を登録。 [契約CSV](DM02_AI_Dialogue_Minimal_v0.1/MINIMAL_DIALOGUE_CONTRACT_v0.1.csv)・[受入計画](DM02_AI_Dialogue_Minimal_v0.1/ACCEPTANCE_PLAN_v0.1.csv)・[報告MD](DM02_AI_Dialogue_Minimal_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](DM02_AI_Dialogue_Minimal_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](DM02_AI_Dialogue_Minimal_v0.1/MINIMAL_DIALOGUE_ARCHITECTURE.svg)。実装・実機試験未実施。


### DM02-5 Pilot A：地図選択から対話Contextへの非破壊試作（2026-12-22）
既存Phase2 07f1 Viewerの`cellAt`・クリック処理、07c5 Knowledge照会制約、07c1分類・指標台帳を実コードで選択確認。セル選択を版付きContextに変換し、未承認の知識下書きだけ作る独立ESMを新設。既存Viewer・Data/Knowledge/ES・正式Runの変更なし。 [コード](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/dialogue_context.mjs)・[試験](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/test_dialogue_context.mjs)・[MD](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/CONTEXT_FLOW.svg)。現行Viewer統合/Node実行/実ブラウザ/AI接続は未検証。


### DM02-5 Pilot B｜Knowledge Core読み取り専用検索（2026-12-22）
既存07c1 SQLiteの分類辞書・指標定義・未検証関係候補を、Pilot Aの選択Contextから固定SQLで参照する独立Pythonアダプタを登録。元DB変更、AI自動推論、Claim承認は行わない。[コード](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/knowledge_lookup.py)・[一時DBテスト](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/test_knowledge_lookup.py)・[MD](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/KNOWLEDGE_LOOKUP_FLOW.svg)。実DB・Viewerへの統合、テスト実行は未完了。


### DM02-5 Pilot C｜根拠付き説明パケット v0.1（2026-12-22）
Pilot A/Bの選択ContextとKnowledge辞書に基づき、分類情報・出典付き観測候補・追加検証・人間判断待ちを分離する独立Pythonモジュールを登録。実証用合成fixtureで5試験PASS（現在のMac実DB・Viewer・AI接続は未実施）。分類ラベルだけで施設農業や因果を断定しない。[コード](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/explanation_packet.py)・[試験](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/test_explanation_packet.py)・[報告MD](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/EXPLANATION_GATE.svg)。既存資産変更なし。


### DM02-5 Pilot D｜縦断契約試験（2026-12-22）
スマートフォン対話中のためMac正本・Viewer実機試験を保留。既存Mac Knowledge DB所在と過去SHAを照合、合成Context→一時SQLite Lookup→根拠保留Packetの結合試験スクリプトおよび報告を保存。 [runner](DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/vertical_pilot.py)・[MD](DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/VERTICAL_FLOW.svg)。実DB読込・JS→Python接続・実AI対話はHOLD。既存データ上書きなし。


## DM02-6 対話型研究Viewer UX v0.1（2026-12-22）
既存MapLibre地図＋選択Inspector＋開閉式AI対話の3領域に具体化。見る・選ぶ→問う→調べる→判断するの4操作。スマートフォンでは地図を優先し対話を下部シート化。Pilot A-Dを再利用し、Agent群や新規DBを追加しない。[仕様MD](DM02_Conversational_Viewer_UX_v0.1/UX_SPEC_JA.md)・[図版HTML](DM02_Conversational_Viewer_UX_v0.1/UX_REPORT_JA.html)・[画面原図](DM02_Conversational_Viewer_UX_v0.1/VIEWER_DIALOGUE_WIREFRAME.svg)。画面概念設計のみ、実ブラウザ未試験。


DM02-6 AI対話UX補足（2026-12-22）：AI対話は単一の機能群。A〜Dは選択可能な質問ヒントで、自由質問を常時認める。内部Pilot A〜DとUIヒントA〜Dは別概念。 [UX仕様](DM02_Conversational_Viewer_UX_v0.1/UX_SPEC_JA.md)。

## DM02 5つの連動表現・共通研究Context（2026-12-22、ユーザー承認）
LITの基本表現構成を①地図、②図表、③知識グラフ、④解釈、⑤根拠・履歴の相互連動とし、共通研究Contextにより同期。KGはKnowledge Coreの正本・意味関係の検索と、Viewerの部分グラフ描画を分離。自由質問・任意の質問ヒントは単一AI対話機能群から利用。 [設計決定MD](DM02_Linked_Representation_v0.1/DESIGN_DECISION_JA.md)・[図版HTML](DM02_Linked_Representation_v0.1/DESIGN_REPORT_JA.html)・[SVG](DM02_Linked_Representation_v0.1/FIVE_LINKED_REPRESENTATIONS.svg)。実画面の連動・科学的受入は未実施。


## Phase3-6 P6-01 共通契約草案（2026-12-23）
5領域（Viewer・LIT統合・知識グラフ・原単位DB・Tool Layer）の接続境界、既存ID維持、係数の非破壊シナリオ変更、Tool成果の受入gate、P6-T01〜07試験案を整理した設計草案。既存実装・係数・計算値は変更しない。DM02の5つの連動表現と共通研究Contextの決定に反しないよう、次版でContextインターフェースを明示する。[仕様MD](../specifications/LIT_Phase3_P6-01_Common_Contract_v0.1.md)・[図版HTML](../specifications/LIT_Phase3_P6-01_Common_Contract_v0.1.html)。実装・受入試験は未実施。


## P6-01 v0.2 多主題・多尺度Data Core（2026-12-23）
Data CoreをES専用でなく多主題・多尺度（景観、人口・世帯、経済、地価、地形、インフラ、評価結果）の基盤とする設計草案。Spatial Unit / Dataset / Crosswalk / Derived Datasetの4契約とDM02共通研究Context連携、P6-T08〜12を追加。2015/2020の125m人口・世帯国勢調査原資料は既に登録・CRC/SHA確認済み（LIT-SRC-ES-M02-EN03-MESH125-001、-D01/-D02）だが、共通GIS派生層は未作成・HOLD。既存EN03・EV01/A08は無変更。 [MD](../specifications/LIT_Phase3_P6-01_Common_Contract_v0.2.md)・[図版HTML](../specifications/LIT_Phase3_P6-01_Common_Contract_v0.2.html)。実装・科学的受入未実施。v0.1保持。


## Phase3-6 P6-02 原単位DB管理設計 v0.1（2026-12-23）
既存LIT-ES 12指標・既存DB登録45値・K18u研究候補249件・地域移転12プロファイルを正本として、登録／検証／用途別人間承認／移転／シナリオoverride／版履歴の6機能を設計。由来・検証・採否・公開権限を独立管理し、登録済みを科学的承認と混同しない。P6-C01〜C12受入試験は提案・未実施。既存SQLite/係数/EV成果変更なし。[設計MD](../specifications/LIT_Phase3_P6-02_Coefficient_Governance_v0.1/TECHNICAL_DESIGN_JA.md)・[図版HTML](../specifications/LIT_Phase3_P6-02_Coefficient_Governance_v0.1/TECHNICAL_DESIGN_JA.html)・[図版原本SVG](../specifications/LIT_Phase3_P6-02_Coefficient_Governance_v0.1/COEFFICIENT_GOVERNANCE_FLOW.svg)。


## P6-02 v0.2 Agentic Coefficient Intelligence（2026-12-23）
ユーザー承認：原単位にMission・意味・適用条件・根拠・制約・改善方針を持たせ、共通AI Agentで探索・照合・候補比較・地域移転提案。過度な一律HOLDを避け、hard gate（次元整合・権利・秘匿等）とsoft gate（年次・地域・代表性）を分離。REFERENCE/EXPLORATORY/CONDITIONAL/APPROVED_FOR_SCOPE/HOLDの運用モード案。ES12指標を初期実証、FEW Nexus拡張に備える。原DB・既存値・計算成果は未変更、実装・科学採用は未実施。[設計MD](../specifications/LIT_Phase3_P6-02_Coefficient_Governance_v0.2/DESIGN_JA.md)・[HTML](../specifications/LIT_Phase3_P6-02_Coefficient_Governance_v0.2/DESIGN_JA.html)・[SVG](../specifications/LIT_Phase3_P6-02_Coefficient_Governance_v0.2/FLEXIBLE_AGENTIC_GATES.svg)。v0.1保持。


## Phase3-6 P6-03 Mission-aware Knowledge Graph v0.1（2026-12-23）
P6-02 Agentic Coefficient IntelligenceとDM02共通研究Contextを接続する意味関係・根拠・適用判定の最小KG設計草案。既存IDを維持し、意味的関係と正式利用可能性を分離。EN03、EN04、PR03/04をPilot候補とし、時空間不整合は説明・条件付き診断、権利・次元・秘匿はhard gate。既存Knowledge Core、class_indicator_candidate 1275候補は自動承認しない。[設計MD](../specifications/LIT_Phase3_P6-03_Knowledge_Graph_v0.1/DESIGN_JA.md)・[図版HTML](../specifications/LIT_Phase3_P6-03_Knowledge_Graph_v0.1/DESIGN_JA.html)・[SVG原図](../specifications/LIT_Phase3_P6-03_Knowledge_Graph_v0.1/KNOWLEDGE_GRAPH_ARCHITECTURE.svg)。設計のみ、実DB・Viewer試験未実施。


## P6-03 Pilot K1：EN-03原単位・KG構造照合（2026-12-23）
EN03 2.38 t-CO₂/世帯/年（2023関東甲信）と2015小地域・2015/2020 125m原資料の時空間・母集団不整合を既存登録から照合。読取専用構造確認10/10 PASS、正式適用・125m派生・AI/Viewer連動はHOLD。新規原単位計算なし。 [技術報告MD](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.1/TECHNICAL_REPORT_JA.md)・[図版入りHTML](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.1/EN03_KG_FLOW.svg)・[判定JSON](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.1/CHECK_RESULT.json)。


## P6-03 EN03 Pilot K1 v0.2（2026-12-23）
EN03原単位Missionと2015/2020 125m候補の柔軟な参照・警告・HOLDをJSONパケットで返す読取専用Python CLIと隔離テスト11件を保存。GitHub回読・静的11チェックはPASS、実Pythonテストは環境のraw GitHub DNS障害で未実行/HOLD。Mac Knowledge DB・Viewer・AI・GIS再計算なし。[コード](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.2/en03_mission_packet.py)・[試験コード](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.2/test_en03_mission_packet.py)・[MD](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.2/TECHNICAL_REPORT_JA.md)・[HTML図版](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.2/TECHNICAL_REPORT_JA.html)・[検証結果](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.2/CHECK_RESULT.json)。


### P6-03 EN03 K1 v0.2 Python隔離実行追補（2026-12-23）
本体ソースのGit blob SHA一致を確認した再配置コードに対し、合成fixtureを用いたPython11/11テストPASS。テストスクリプトは再構成した同等版でありGitHub原本とのバイト一致は未確認。Mac Knowledge SQLite、実CSV/JSON入力によるCLI、実Viewer/AIの接続はHOLD。[実行受領](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.2/PYTHON_EXECUTION_RECEIPT_v0.2.json)。旧CHECK_RESULT.jsonは実行前の履歴として維持。


## P6-03 EN03 Pilot K1 v0.3（2026-12-23）
DM02 Knowledge Coreの読み取り結果とP6-03 EN03 Mission Packetを共通研究Contextで結ぶ薄いAdapterを新規開発。景観型とEN03の未確定機能関係はnot_establishedとして保持し、Z03・site・格子・分類版、承認禁止、125m Crosswalk未検証を検査。隔離Python合成fixtureと注入スタブの11/11テストPASS、GitHubコード・テストのGit blob SHAを現物と一致確認。Mac実Knowledge SQLite、既存DM02 B/C関数実ロード、Viewer連動、AI・科学承認は未実施。[コード](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.3/k1_adapter.py)・[テスト](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.3/test_k1_adapter.py)・[報告MD](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.3/TECHNICAL_REPORT_JA.md)・[図版HTML](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.3/TECHNICAL_REPORT_JA.html)・[実行記録](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.3/RUN_RECEIPT.json)。


## P6-03 EN03 K1 v0.4 実関数縦断検証（2026-12-23）
Git blob SHA一致を確認したDM02 Pilot B/C、EN03 v0.2、K1 v0.3の実Python関数を、隔離合成Knowledge SQLite・CSV・JSONで接続して11/11 PASS（スタブなし）。実Mac DB、フル原単位CSV、実Viewer、AIモデル、科学的受入は未実施。図版入り報告と実行記録を保存。[MD](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.4/TECHNICAL_REPORT_JA.md)・[HTML](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.4/TECHNICAL_REPORT_JA.html)・[SVG](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.4/REAL_FUNCTION_TEST_FLOW.svg)・[Run](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.4/RUN_RECEIPT.json)。


## P6-03 EN03 K1 v0.5（2026-12-23）
Mac正本Knowledge SQLiteと実ES原単位台帳・実選択Contextを読み取り専用で照合する受入ランナーを保存。隔離fixtureでランナー同等ローカル版6/6テストPASS。Macの正本SQLiteはこの環境から直接アクセス不能、GitHub保存ランナーとのバイト単位一致・実Mac実行は未確認/HOLD。旧DB歴史SHAの検査と版変更時の診断モードを実装。既存値・HOLD・係数・計算成果を変更しない。[コード](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/k1_mac_acceptance.py)・[MD](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/TECHNICAL_REPORT_JA.md)・[図版HTML](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/TECHNICAL_REPORT_JA.html)・[Run](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/RUN_RECEIPT.json)。


### P6-03 K1 v0.5 Mac利用者実機SHA照合（2026-12-23）
ユーザーのMacターミナル結果により既存Knowledge SQLite（208K、12/17 20:45）のSHA256が過去登録値`6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`と完全一致。独立バイト取得ではなくユーザー出力に基づく所在・整合確認。内部スキーマ、Pilot B実照会、EN03縦断試験は未実施。[受領記録](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_USER_SHA_ATTESTATION_20261223.json)。


### P6-03 K1 v0.5 Mac SQLite内部検証（2026-12-23）
ユーザーMac実機結果：integrity_check=ok、class_dictionary 30、indicator_dictionary 85、class_indicator_candidate 1275、source_document 4、読取前後SHA不変。既存関係候補は承認済みとみなさない。実DM02 Pilot B関数による検索は次工程。[受領JSON](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_USER_SQLITE_SCHEMA_ATTESTATION_20261223.json)。


### P6-03 K1 v0.5 Mac実Knowledge Core検索（2026-12-23）
ユーザーMac実機でGit blob照合済みDM02 Pilot B `knowledge_lookup.py` がKnowledge Core正本SQLiteをread-only検索。AE景観大3→中2→細22、候補8件すべてunverified_candidate、source_document=4、前後DB SHA不変、status=registry_lookup_only。診断Contextに実地点座標・Z03を含まないためViewer/ES16分類/EN03への接続は未受入。[照合記録](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_REAL_LOOKUP_ACCEPTANCE_20261223.json)。


### P6-03 K1 v0.5 実Mac縦断接続合格（2026-12-23）
ユーザーがMac実機でGitHubの既存実関数をsparse cloneし、実Knowledge SQLiteとES原単位台帳を診断Contextで接続。`PASS_READ_ONLY_CONTEXT`、AE大3→中2→細22、関係候補8件、EN03 2.38 t-CO₂/世帯/年、5種警告、cross_model_relation=not_established、SHA不変、knowledge_write=false、ai_called=false。実Viewer選択・AE15/ES16 Crosswalk・125m GIS・科学採用はHOLD。[受領JSON](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_REAL_INTEGRATION_ACCEPTANCE_20261223.json)・[補遺MD](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_INTEGRATION_ADDENDUM_20261223.md)・[図版入りHTML](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_INTEGRATION_ADDENDUM_20261223.html)・[SVG原図](../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_INTEGRATION_FLOW_20261223.svg)。


## 分類体系の正式な区別（2026-12-23 ユーザー判断）
**LIT 1：AE景観区分15区分** と **LIT-ES：土地利用景観区分16区分** は別目的・別定義の独立分類体系。旧版/新版の関係ではない。両者を固有のclassification_system_id・version・codeで管理し、必要な対応は根拠付きCrosswalkで示す。従前P6-01 v0.2・P6-03 v0.1にある「16景観型」等の曖昧表記は本決定を優先して解釈し、既存版は履歴保存する。Mac K1の15細分類はLIT 1用であり、ES16の接続承認を意味しない。[決定MD](../specifications/LIT_Phase3_Classification_System_Decision_v1.0.md)・[図版入りHTML](../specifications/LIT_Phase3_Classification_System_Decision_v1.0.html)・[SVG図版](../specifications/LIT_Phase3_Classification_System_Decision_v1.0.svg)。


## P6-04 Viewer共通研究Context v0.1（2026-12-23）
DM02既決の5連動表現を再利用。LIT 1のAE景観15区分とLIT-ESの土地利用景観16区分を独立classification_system_idで共通Contextへ保持し、実Viewerでの選択・クリック位置と格子中心・時点・根拠・原単位・シナリオを接続する設計草案。別分類間の変換は明示的Crosswalkに限り、未知関係はnot_established。実Viewer統合は未実施。[MD](../specifications/LIT_Phase3_P6-04_Viewer_Context_v0.1.md)・[図版入りHTML](../specifications/LIT_Phase3_P6-04_Viewer_Context_v0.1.html)・[原図SVG](../specifications/LIT_Phase3_P6-04_Viewer_Context_v0.1.svg)。


## P6-04 Selection Context Adapter v0.1（2026-12-23）
既存Phase2 MapLibre Viewer v1.1（note repository, ENV-07f1）のクリック→cellAt→select経路を照合し、10mセル選択から共通研究Contextを作るpure JS Moduleを新規作成。クリック点とセル中心を分離、AE15はLIT 1用と明記、ES16の無根拠な自動変換を禁止。Node.js合成15/15 PASS、GitHub source/test blob SHA照合。実Viewer組込み・ブラウザクリック・ES16 Crosswalk・5連動表現は未実施。[コード](../specifications/LIT_Phase3_P6-04_Selection_Adapter_v0.1/selection_context.mjs)・[テスト](../specifications/LIT_Phase3_P6-04_Selection_Adapter_v0.1/test_selection_context.mjs)・[MD](../specifications/LIT_Phase3_P6-04_Selection_Adapter_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../specifications/LIT_Phase3_P6-04_Selection_Adapter_v0.1/TECHNICAL_REPORT_JA.html)・[受入記録](../specifications/LIT_Phase3_P6-04_Selection_Adapter_v0.1/RUN_RECEIPT.json)。


## P6-04 二Viewer構成 v0.2（2026-12-23 ユーザー承認）
**LIT 1 ViewerはAE景観15区分を基盤とした既存Viewerをそのまま継承、LIT-ES Viewerは土地利用景観16区分を基盤とした独立Viewerとして追加。** 一画面統合・常時同期は必要ない。Data/Knowledge/Computation、Catalog/Run、Context契約などの共通機能は必要範囲のみ共有し、応用固有の分類・UI・係数・評価規則は分離する。以前のP6-04 Context v0.1の単一Viewer前提を本決定で改訂、旧版保持。P6-04 Selection Adapter v0.1は任意互換部品とし既存LIT 1 Viewerへの必須組込ではない。[決定MD](../specifications/LIT_Phase3_P6-04_Two_Viewer_Architecture_v0.2.md)・[図版HTML](../specifications/LIT_Phase3_P6-04_Two_Viewer_Architecture_v0.2.html)・[SVG原図](../specifications/LIT_Phase3_P6-04_Two_Viewer_Architecture_v0.2.svg)。実ES Viewer組込・実ブラウザ試験は未実施。


## P6-04 LIT-ES Viewer既存資産再利用監査 v0.1（2026-12-23）
ES-M02-A02〜A06、A05統合評価ViewerテンプレートとRUN_MANIFEST、Master CatalogのASSET/DATASET/LOCATION登録を選択照合。A05は独立Canvas HTML Viewer（Z03/GH50/GH75・12指標27変種・クリック・診断状態）で、GitHub実コード参照確認。既存私有HTMLは過去のバイト一致登録あり、今回のPrivate Libraryバイト再取得とMac実ブラウザ描画は未実施。**LIT 1 Viewerの変更不要。LIT-ES専用ViewerへA05を第一REUSE候補**、原単位変更・シナリオUIはNEW、科学的承認はHOLD。[監査MD](../specifications/LIT_Phase3_P6-04_ES_Viewer_Reuse_Audit_v0.1.md)・[図版HTML](../specifications/LIT_Phase3_P6-04_ES_Viewer_Reuse_Audit_v0.1.html)・[SVG](../specifications/LIT_Phase3_P6-04_ES_Viewer_Reuse_Audit_v0.1.svg)。


## P6-04 LIT-ES Viewer 地図基盤設計 v0.3（2026-12-23）
ユーザー判断：**LIT-ES ViewerはLIT 1の既存MapLibre Viewer機能（地図操作・クリック・Z03・Inspector等）をほぼ継承、基底地図はES土地利用景観16区分**。LIT 1のAE景観15区分はそのまま維持。A05 Canvas Viewerは主地図の土台ではなく12指標・比較・欠測など評価機能の参照実装に変更。先のA05第一Viewerベース提案を訂正（履歴保存）。A02のGH50/GH75は診断候補で未承認のまま、元GIS/係数/Viewerを不変。設計のみ、ブラウザ実装未実施。[MD](../specifications/LIT_Phase3_P6-04_ES_MapLibre_Inheritance_v0.3.md)・[図版HTML](../specifications/LIT_Phase3_P6-04_ES_MapLibre_Inheritance_v0.3.html)・[SVG](../specifications/LIT_Phase3_P6-04_ES_MapLibre_Inheritance_v0.3.svg)。


## P6-04 LIT 1全機能棚卸し × LIT-ES比較 v0.1（2026-12-23）
Phase2の正式Release承認、07f1 MapLibre実コード/ブラウザ受入、Reports II–IVのデータ・知識・演算実測、A02/A05/A06のES実行マニフェストを選択照合。**53機能をコード・演算・Viewer実装・構想に区別して**REUSE / RECOVER / UPDATE / NEW / HOLDで比較。LIT-ESはMapLibreを継承して土地利用景観16区分を基底地図にし、A05 Canvas版は評価部品のみ回収。07f2/07f3最終UI・Phase2 release API・Private A02/A05実体は未直接回読＝RECOVER優先。実Viewer実装は未着手。[図版HTML比較](../specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/LIT1_ES_FUNCTION_AUDIT_v0.1.html)・[詳細MD](../specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/LIT1_ES_FUNCTION_AUDIT_v0.1.md)・[53機能CSV](../specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/FUNCTION_COMPARISON_REGISTER_v0.1.csv)・[SVG](../specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/FUNCTION_ARCHITECTURE.svg)。


## P6-04 F54 GEEレポート機能の回収（2026-12-23）
ユーザーの現行LIT 1画面確認から、GEE版小地域レポート機能の継承漏れ候補が判明。GEE Explorer β v13実コードで`buildReportWorkspace`、Z03レポート生成・CSV出力を確認。独立PDF印刷用HTML v04も存在、ただしExplorer統合は延期の記録あり。Phase2 07f1 MapLibreソースには同等UI未確認、07f2/07f3/正式Release本体は実コード未回読ゆえ完全欠落の断定は保留。**機能比較CSVは53→54件（F54 RECOVER追加）**。[補遺MD](../specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/REPORT_FEATURE_F54_ADDENDUM_v0.1.md)・[図版HTML](../specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/REPORT_FEATURE_F54_ADDENDUM_v0.1.html)。


### P6-04 F54/F55 分離（2026-12-23）
研究責任者の追加確認：GEE版ではPDFを作れず保留にした。小地域レポート生成・CSVとは別機能としてF55 PDF出力（NEW_HOLD）を追加。F54レポート・CSV（RECOVER）と分離し**比較台帳55件**。印刷HTML v04は独立部品、統合・成功は未確認。[比較台帳](../specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/FUNCTION_COMPARISON_REGISTER_v0.1.csv)。


## LIT Phase3-6 次期開発工程表 v1.0（2026-12-23）
LIT 1既存MapLibre/AE景観15を保全、LIT-ES独立MapLibre/土地利用景観16を実装する二系統開発を55機能台帳で統括。工程R00〜R11（12工程）、優先順位P0→P3、依存・成果・受入ゲートを管理。最優先R00はPhase2正式Release 07f2/07f3/実APIとPrivate Library A02 GIS/A05 Viewerの回収・照合。ES初期実動作M1=R00→R01→R02→R03、LIT1 GEE Z03レポート/CSV回復R04は並行。A05 Canvasは評価部品、GEE PDFはF55として別ゲート、科学/分類/係数HOLD尊重。工程と工期は提案であり開始/完了していない。[詳細MD](../roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/ROADMAP_v1.0.md)・[図版入りHTML](../roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/ROADMAP_v1.0.html)・[工程CSV](../roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/STAGE_REGISTER.csv)・[依存図SVG](../roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/ROADMAP_DEPENDENCIES.svg)。


## P6-04 共通シェル正式採用と LIT-AE 名称（2026-12-23）
研究責任者判断：第4案「LIT共通シェル＋独立Viewer」を採用。旧LIT 1の表示名称は**LIT-AE（AE景観15区分）**。LIT-ESは土地利用景観16区分の独立Viewer。初期ナビゲーションは通常URL遷移とし、地図Canvas・各シナリオ状態は独立。旧Phase1/2資産ID・パス・ファイルは改名しない。工程表にR02N（共通シェル・二Viewer切替）を追加し、13工程。実装未着手。[設計MD](../specifications/LIT_Phase3_P6-04_Shared_Shell_and_Naming_v1.0.md)・[図版HTML](../specifications/LIT_Phase3_P6-04_Shared_Shell_and_Naming_v1.0.html)・[SVG原図](../specifications/LIT_Phase3_P6-04_Shared_Shell_and_Naming_v1.0.svg)・[工程CSV](../roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/STAGE_REGISTER.csv)。


## 横断システム開発仕様 v0.8（2026-12-23 正式構成反映）
ユーザー採用方針を仕様化：共通LITシェル＋独立LIT-AE（旧LIT 1、AE景観15区分）/LIT-ES（土地利用景観16区分）Viewer、MapLibre機能継承・A05評価UI再利用、部分的Core共有、分類Crosswalkゲート、GEEレポート/CSV回収とPDF保留の分離。D76–D89・追加受入P6-T13–20をv0.7のD61–D75に追補。55機能/13工程の正式設計入口、実装未着手。既存Phase2・原DB・専門台帳の歴史版は無変更。[仕様v0.8 MD](../specifications/LIT_Cross_Phase_Specification_v0.8.md)・[図版入りHTML](../specifications/LIT_Cross_Phase_Specification_v0.8.html)・[SVG原図](../specifications/LIT_Cross_Phase_Specification_v0.8_architecture.svg)。今後の設計ではv0.8を優先参照。


## Agent工程別検収ゲート（2026-12-23 確定）
Agentへ全工程を一括委任しない。工程ごとに成果実体・コード・ログ・SHA・図版HTMLを回収・検証し、**研究責任者の明示的ACCEPTまで次工程に移らない**。REVISE/HOLD/REJECTは停止し、原本不変。R00は未起動。[運用規程](../roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/AGENT_STAGE_GATE_v1.0.md)・[図版HTML](../roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/AGENT_STAGE_GATE_v1.0.html)。


## R00 資産回収・読取専用第1次実査（2026-12-23）
研究責任者承認でR00に着手。GitHub実装・RUN_MANIFESTを参照し、**ChatGPT LibraryのA05完成Viewer HTMLとA02評価レポートHTMLの現在の原バイトをmaterializeし、各既存RUN_MANIFESTのSHA-256と完全一致**を確認。実ブラウザは未受入。Mac上のPhase2正式Release/07f2・07f3/APIとPrivate Library A02 GIS/A05計算ZIPの実体照合は未了でHOLD。R00は部分PASS・検収ゲート待ち、R01未着手。外部Agentは起動していない。[R00図版HTML](../reports/R00_Asset_Recovery_Preflight_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R00_Asset_Recovery_Preflight_v0.1/TECHNICAL_REPORT_JA.md)・[原図](../reports/R00_Asset_Recovery_Preflight_v0.1/R00_REUSE_FLOW.svg)・[receipt](../reports/R00_Asset_Recovery_Preflight_v0.1/READBACK_RECEIPT.json)。工程台帳R00=PARTIAL_READBACK_PASS__REVIEW_GATE_HOLD。


## R00第2次資産回収（2026-12-23）
Library原バイトでPhase2 07f2/07f3技術報告ZIP（159/882 member CRC PASS）、ES-A02 GIS ZIP（SHA 702a79f3...、46 member CRC PASS）、A05評価ZIP（SHA 79c3ff76...、39 member CRC PASS）を検査。ES2件はRUN_MANIFESTと実SHA一致。07f2地域カルテViewerのmain.js、07f3の任意領域描画・FastAPI 4 endpointソースを回収。A02 ES16 431×402 EPSG:32654 10m 有効167245、GH50=2121セル、GH75=1502セルを実ラスタで確認。A05 JSON 27変種/default12/3 series実読。Mac正式Release実体は未照合、R00全体は検収保留・R01未着手。[第2次MD](../reports/R00_Asset_Recovery_Readback_v0.2/TECHNICAL_REPORT_JA.md)・[図版HTML](../reports/R00_Asset_Recovery_Readback_v0.2/TECHNICAL_REPORT_JA.html)・[SVG](../reports/R00_Asset_Recovery_Readback_v0.2/R00_ARCHIVE_STATUS.svg)。


### R00 Mac正式Release読取専用監査の準備（2026-12-23）
R00を継続し、Mac正式Releaseを元ファイル改変なしで確認する監査コード/手順を保存。629 SHA台帳・630 release実ファイル・Viewer/API/GEEレポート実装を回収確認する。現環境からMac実行は不可のため実行結果はHOLD。R01未着手。[Python監査](../reports/R00_Asset_Recovery_Readback_v0.2/R00_MAC_RELEASE_READONLY_AUDIT.py)・[Mac手順](../reports/R00_Asset_Recovery_Readback_v0.2/R00_MAC_RELEASE_READONLY_RUNBOOK.md)。


### R00 Mac正式Release検証PASS（2026-12-23、研究責任者端末ログ）
保存済みread-only監査スクリプトを実Macで実行。R00 verdict PASS、正式manifest一致、630ファイル、629 SHA件照合失敗0、Viewer候補23、API候補14、レポート候補0。ユーザー提示の端末ログに基づく技術確認で、生成JSON全文の直接回読は未実施。R00は研究責任者最終検収待ち、R01未着手。[R00第2次報告](../reports/R00_Asset_Recovery_Readback_v0.2/TECHNICAL_REPORT_JA.md)。


## R01 LIT-ES ES16 MapLibre用診断地図データ v0.1.2（2026-12-23）
R00検収後、既存ES-M02-A02 16区分GH50/75ラスタとA05 Z03を再利用し、LIT-ESの10m分類属性（431×402 uint16）・Web Mercator表示PNG（1073×1007）・16型凡例・地図契約・108地点試験値を再計算なしで構築。施設農業候補160=GH50 2121セル/GH75 1502セル、差619セル、16型全部`UNAPPROVED_16_CLASS`。非公開ZIPはLibrary `/LIT_R01_Private/LIT_ES_R01_ES16_diagnostic_map_v0.1.2_PRIVATE.zip`、336994 byte、SHA `f7818fc14f429540cdf021c5b59d0bfe5c9d0e3b4f34d028ecc6d9bb84eb2009`、再読バイト一致。資産ID `LIT-P3-ES-R01-MAP-001`、ASSET/LOCATION/DATASET登録済。**R01静的PASS、実ブラウザと科学的採用はHOLD、R02未着手、検収待ち**。[R01 MD](../reports/R01_ES16_Map_Delivery_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../reports/R01_ES16_Map_Delivery_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](../reports/R01_ES16_Map_Delivery_v0.1/R01_MAP_DATA_ARCHITECTURE.svg)。


## R02 LIT-ES独立Viewer試作 v0.1（2026-12-23）
研究責任者がR01を検収しR02着手。R01の土地利用景観16区分（GH50/GH75未承認）を接続した独立LIT-ES Viewerソースを作成。MapLibre GL JS 6.22.0参照、10m元属性による選択、Z03グリッド境界ON/OFF、16型凡例、2シナリオ切替、Inspector・座標・不透明度・fit、通信不能時の縮退画像表示を実装。Node 11 UTM対照/1716格子・108サンプルとデータ集計合格。ZIP 379339 bytes SHA `f140775ae05a757c30afb0ca665e033a2eddd4dc64a8e1dcbc3cf3585683f61c`、Library `/LIT_R02_Private/LIT_ES_R02_Viewer_v0.1_PRIVATE.zip`でbyte一致再読。資産ID `LIT-P3-ES-R02-VIEWER-001`を登録。**実ブラウザMapLibreの描画はChromium管理制限でHOLD、R02検収待ち。R03未着手。** [R02図版入りHTML](../reports/R02_LIT_ES_MapLibre_Prototype_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R02_LIT_ES_MapLibre_Prototype_v0.1/TECHNICAL_REPORT_JA.md)・[図版SVG](../reports/R02_LIT_ES_MapLibre_Prototype_v0.1/R02_VIEWER_ACCEPTANCE.svg)。


## R02 v0.2 MapLibre ESM修正（2026-12-23）
R02 v0.1 のMapLibre 6.22.0の旧UMD URLが誤りと判明し、v6 ESM/worker/CSSのローカル参照に変更したv0.2 BOOTSTRAPを作成。元Viewer・分類原本・Phase2正式Releaseは無変更。Node/分類/108地点等既存回帰PASS。非公開ZIP `LIT_ES_R02_Viewer_v0.2_BOOTSTRAP_PRIVATE.zip`（Library `/LIT_R02_Private/`、382168byte、SHA `d7217b4b817fd33788e1c7cc426c1fe54d972e7be52e0d3c8c55e9cca3c87f45`）の回読完全一致。npmアクセス不可のため配布ZIPにMapLibre本体は**未同梱**。Mac上でnpm packにより固定版を取得する別手順を同梱。Mac実ブラウザHOLD、R02検収待ち、R03未着手。[v0.2報告](../reports/R02_LIT_ES_MapLibre_Prototype_v0.2/TECHNICAL_REPORT_JA.html)。


### R02 v0.2.1 インストーラ不具合修正（2026-12-23）
Macでv0.2の`Path + str`バグをユーザー実測、tarball一時SHAバグも発見。v0.2.1を独立版で保存：Library `/LIT_R02_Private/LIT_ES_R02_Viewer_v0.2.1_BOOTSTRAP_PRIVATE.zip`、382311 bytes SHA 837ebd57afd88cbe49b7f6a1443903f1109c8bd6ea09eaa976900e32a114225e。模擬npm pack実行・上書き拒否・既存分類テスト合格。本物のMapLibre npm導入と実ブラウザはHOLD、R03未着手。[報告](../reports/R02_LIT_ES_MapLibre_Prototype_v0.2.1/TECHNICAL_REPORT_JA.html)。


### R02 v0.2.1 Mac Chrome実描画確認（2026-12-23）
ユーザー提示スクリーンショットで「MapLibre GL JS 6.22.0・ローカル同梱・地図操作有効」、ES16地図、Z03境界、セルInspector（code21・row146/col222・Z03=7）を確認。前回の静的地図fallbackから復旧。ズーム/パン・GH75切替等の操作回帰は未確認、科学承認HOLD。R02工程状態は`V021_MAC_MAPLIBRE_RENDER_PASS__INTERACTION_REGRESSION_PENDING__DIRECTOR_GATE`。R02N/R03未着手。[検証報告](../reports/R02_LIT_ES_MapLibre_Prototype_v0.2.1/TECHNICAL_REPORT_JA.md)。


## R02N 共通LITシェル・独立Viewer切替（2026-12-23）
R02N v0.1を別版で構築：入口LIT→既存LIT-AE(旧LIT1 AE景観15、HTTP別起動)／同梱LIT-ES(土地利用景観16診断)、ESから入口へ戻るリンク。通常URL/ブラウザ履歴、AE Release原本無変更、暗黙Crosswalk・状態同期なし。静的Node試験/7 URL HTTP200/28ファイルSHA/ZIP CRC PASS。Private Library `/LIT_R02N_Private/LIT_R02N_Shared_Shell_v0.1_PRIVATE.zip` 390922 bytes SHA `23d3157c28874f2183c2262a27f0ee927cc7d6aa43b6de9daf6e1de0a6d1669c`、再取得バイト一致。ES内のMapLibreローカルvendorは別途コピー/導入必要。AE入口は既定127.0.0.1:8765で実ポート要確認。**Mac ChromeでのAE/ES実切替・戻る/進む/再読込は未受入、R03未着手、研究責任者検収待ち。** [R02N MD](../reports/R02N_Shared_Shell_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../reports/R02N_Shared_Shell_v0.1/TECHNICAL_REPORT_JA.html)・[原図SVG](../reports/R02N_Shared_Shell_v0.1/R02N_NAVIGATION_ARCHITECTURE.svg)。


### R02N Mac Chrome 3画面の検証（2026-12-23）
共通LIT入口 `127.0.0.1:8767`、共通シェル同梱ES `127.0.0.1:8767/lit-es-viewer/`、元の独立ES `127.0.0.1:8766`がMac Chromeで表示された。MapLibreローカル起動・ES16地図・Z03・入口2カード・ES内LIT戻りリンクを視認。AE 8765実起動と戻る進む/再読込は未確認。R02N工程台帳を`MAC_SHELL_ES_RENDER_PASS__AE_LINK_AND_HISTORY_PENDING__DIRECTOR_GATE`に更新。R03未着手。[R02N報告](../reports/R02N_Shared_Shell_v0.1/TECHNICAL_REPORT_JA.md)。


## R03 A05 12指標・27変種をLIT-ES地図選択へ接続（2026-12-23）
R02Nを土台に、A05元`viewer_payload_PRIVATE.json`（27変種、default12、Z03/GH50/GH75 3系列）をgzipでローカル同梱した独立Viewer v0.1。地図上10mセル→Z03かGH候補polygonの評価単位ID→A05原数値/元状態/適用率/出典を表示。Z03の173262格子全件R02と一致、GH両案polygonの173262格子全件A02元TIFFと一致。Node A05 pure lookup、12/27/81、31/7255/7264、R02座標11/1716/108、HTTP 8 URL、ZIP CRC・内部34 SHA PASS。Private Library `/LIT_R03_Private/LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip` 1949846 bytes SHA `500456a7981d913674b9dd6db6b7ac510f32dcdb4d1a33e07f7cecf3fd5a4c9a`、再取得バイト一致。**Browser UI未検収、原単位・景観分類は未承認、R03検収待ち。** [R03 MD](../reports/R03_A05_Evaluation_Integration_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../reports/R03_A05_Evaluation_Integration_v0.1/TECHNICAL_REPORT_JA.html)・[SVG](../reports/R03_A05_Evaluation_Integration_v0.1/R03_MAP_TO_EVALUATION_FLOW.svg)。


## R04 GEE Z03レポート・CSV原典回収仕様（2026-12-23）
R03は研究責任者「go」による技術検収（GH75原本データ照合PASS、GH75ブラウザ切替はR10回帰）で次工程へ進行。R04でGEE Explorer β v13の実コード`buildReportWorkspace()`と独立Print HTML v04を回読し、Z03/AE5・10・15景観、85指標、6 CSV系列の構造・旧検証条件を整理。**仕様回収のみPASS、LIT-AEへの新規実装は未着手、PDF F55はHOLD**。Phase2正式Release無変更。[R04 MD](../reports/R04_GEE_Z03_Report_Recovery_v0.1/R04_RECOVERY_SPEC.md)・[図版HTML](../reports/R04_GEE_Z03_Report_Recovery_v0.1/R04_RECOVERY_SPEC.html)・[図原本](../reports/R04_GEE_Z03_Report_Recovery_v0.1/R04_REPORT_FLOW.svg)。


## R03-UI-01 両Viewerの操作配置改善（2026-12-23）
研究責任者の画面指示を反映。LIT-AEは左上表示名LIT→LIT-AE、全域に戻るを「景観地図」直下へ。LIT-ESも全域に戻るを「地図設定」直下へ移し、GH案/Z03/透明度を凡例より上に配置。**元AE正式Release/元R03 Viewerは変更せず別派生版**。新規ZIP `LIT_R03_UI_Layout_and_AE_Brand_v0.1_PRIVATE.zip` 1,948,230bytes SHA `0f5975657b9e84163f8dd6178e24ef3ed308f165978c11ba410487bb9f2ac127` をLibrary `/LIT_UI_Private/`へ保存し、再取得バイト一致。Node座標11/格子1716、分類108、A05 27/12/81、34ファイルSHA・ZIP CRC PASS。ブラウザ受入HOLD、R04は独立継続。[図版HTML](../reports/R03_UI_Layout_Polish_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R03_UI_Layout_Polish_v0.1/TECHNICAL_REPORT_JA.md)・[SVG](../reports/R03_UI_Layout_Polish_v0.1/UI_LAYOUT_BEFORE_AFTER.svg)。


## 今後のZIP・展開フォルダのコード命名（2026-12-23）
研究責任者判断により**次に新しく作成する成果から**安定資産ID、版、作成日、公開区分を名前に含める。例：`LIT-P3-UI-001_v0.2_20261223_PRIVATE.zip`と同名展開ディレクトリ。旧R02/R03ファイルとSHA・正式Phase2 Releaseは改名しない。資産IDはASSET_REGISTERを参照、実名と所在はLOCATION/manifestへ。[ARTIFACT_NAMING_POLICY_v1.0.md](ARTIFACT_NAMING_POLICY_v1.0.md)。


### 2026-12-23 LIT-AE UI派生版 v0.3 Mac画面確認
ユーザーのChrome実画面 `127.0.0.1:8774` により左上表示 **LIT-AE**、左パネル「景観地図」の直下「全域に戻る」、AE5分類地図・地域カルテ・Z03表示を確認。前回v0.1/v0.2は表示変更が反映されず、v0.3で派生コピーのindex.html書込み権限を修正して動作。ES UI配置のChrome表示も別途PASS。両Viewerの**UI配置の目視検収合格**。fitクリックの戻り動作は別途未検証。Phase2正式Releaseは別のまま保管、今回画面上では改変の証拠なし。報告は[UI検証記録](../reports/R03_UI_Layout_Polish_v0.1/TECHNICAL_REPORT_JA.md)。


### LIT-AE v0.3成功版：Mac実体アーカイブ作成PASS（2026-12-23）
研究責任者Macで`~/Downloads/archive_verified_ui.py`を実行し`UI_ARCHIVE_READBACK_PASS`を確認。**47ファイル**の成功版を`~/LIT/LIT_Archives/LIT-P3-UI-001_v0.3_20261223_PRIVATE.zip`へ保存。ZIP SHA-256 `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe`、別置き`.sha256`あり。元ソースフォルダは前後ハッシュ一致。ASSET/LOCATION台帳へユーザー実機検査として登録。**Library/Driveへの複製・回読は未完**。実体確認なしに別拠点保存済みとしない。LIT-ES成功版Macスナップショットの同等検証も別途必要。


### 実働UIの別拠点保全・第2段階（2026-12-23）
AE v0.3 47ファイルMac ZIP SHA `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe` はMacでPASS済み。ただしこのチャット/LibraryへZIP実バイトがまだ届いていないため、遠隔SHA/Library保存は保留。ES実働版のアーカイブ用読み取り専用スクリプト `archive_working_lit_es_ui.py` を準備し、保存済ソースfixtureでZIP/内部SHA/元フォルダ不変の模擬PASS。現Mac実行未了。新資産ID `LIT-P3-UI-ES-001` を割当、ES archiveの実名は `LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip`。実体確認後にLOCATION登録。古い成功版削除禁止。


### LIT-AE v0.3 成功版の非公開Library複製・原バイト再検証PASS（2026-12-23）
Mac成功版ZIP `LIT-P3-UI-001_v0.3_20261223_PRIVATE.zip`（47ファイル、ZIP内48エントリ、3,469,290 bytes）をユーザーから受領。Mac terminal SHA記録との一致、ZIP CRC、manifest 47ファイル個別size/SHA一致を確認。ChatGPT Private Library `/LIT_UI_Private/Accepted_MAC_Archives/` に保存し、再取得ZIPとの完全byte一致、SHA `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe` を実検証した。**LIT-AE v0.3のMac＋Private Library二拠点保存はPASS**。元Phase2正式Releaseを変更しない。LIT-ES実稼働UIのMac ZIPは別途回収中。


### LIT-ES UI成功版MacアーカイブPASS（2026-12-23）
ユーザーMacで、`~/LIT/LIT-ES/LIT_R03_UI_Layout_and_AE_Brand_v0.1_PRIVATE/lit-shell` の実働成果**37ファイル**を読取専用でZIP化し、`ES_ARCHIVE_READBACK_PASS`。保存先 `~/LIT/LIT_Archives/LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip`、SHA `5c475f9744526236136050c8d73d4a79a08415d07cace7ee9b6297c954a095be`、元フォルダ前後SHA一致。ASSET/LOCATION登録済み。**Mac内アーカイブ合格、Library/Driveへの別拠点コピー・原バイト回読は未了**。LIT-AE成功版は既にMacとPrivate Libraryの二拠点PASS。


### LIT-AE・LIT-ES UI実働版の二拠点バックアップ完了（2026-12-23）
ユーザーがMacで作成したLIT-ES成功版`LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip`を実バイト回収（2,421,958 bytes、37収録ファイル＋manifest、38 ZIP member）。ユーザーの`.sha256`と一致する`5c475f9744526236136050c8d73d4a79a08415d07cace7ee9b6297c954a095be`を再計算し、ZIP CRC・manifest全37件のサイズと個別SHAがPASS。非公開Library`/LIT_UI_Private/Accepted_MAC_Archives/`へ保存し、再取得の完全バイト一致・SHA・CRCを再確認。**LIT-AE（47ファイル）とLIT-ES（37ファイル）双方ともMacおよびPrivate Libraryの二拠点保存・回読PASS。** 今回の保存は研究用UI動作状態の保全であり、すべてのブラウザ操作・科学的指標値の最終承認ではない。旧Phase2 Release・既存ローカルフォルダは不変更。


## R04-A1 GEE Z03レポート既存データ実査（2026-12-23）
R04-A1の工程限定調査を現チャットで実行。LIT-AE成功版47ファイルZIP（Private Library SHA `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe`）の`data/regions/Z03_1..32.json`を直接読み、**32地域×6系列の行数・元GEE期待列すべて一致**。85指標84320行の`N_valid+N_missing=N_class`は不一致0。Z03=3有効格子0を保持。再計算せず既存JSONでR04-A2の薄いレポートAdapterが可能と判定。公開可能な監査パッケージ`LIT-P3-R04-A1-001_v0.1_20261223_PUBLIC.zip`（19711 byte、SHA `47e6867a34a51b7661daf5fd5e7861e6672964b42fbe974b7c9071bbe26ffdb3`）をLibrary `/LIT_R04_Private/`に保存・バイト再読・ZIP CRC/内部SHA PASS。GitHubに[Markdown](../reports/R04_A1_Existing_Asset_Diff_v0.1/REVIEW.md)・[図版HTML](../reports/R04_A1_Existing_Asset_Diff_v0.1/REVIEW.html)・[原図SVG](../reports/R04_A1_Existing_Asset_Diff_v0.1/R04-A1_DATA_REUSE_FLOW.svg)。**R04-A2実装、CSVブラウザ生成、PDF未実施。研究責任者検収待ち**。実際に独立Agentを起動したものではなく現在チャットのツールで監査実行。


## R04-A2 LIT-AE Z03レポート・6CSV派生Viewer v0.1（2026-12-23）
R04-A1（32地区×6系列・84,320行整合PASS）の既存JSONを再利用し、LIT-AE実働成功版v0.3から46ファイル完全byte同一保全、派生indexにレポート・出力リンクだけ追加。Z03選択・AE5/10/15切替・地域概要/構成/構造/85指標・Z03位置図と全域参考地図・6CSV（元GEE列順）を別報告UIに実装。Node32地区/6系列/84320metric・CSVエスケープ・JS構文、ZIP CRC55項目と内部54 SHA PASS。非公開ZIP `LIT-P3-R04-A2-001_v0.1_20261223_PRIVATE.zip`（3,481,474 bytes、SHA `975f465880eb9f4ed6c4664381168b12c9c646548b0008b2553cd54979cbdf79`）をLibrary `/LIT_R04_Private/Accepted_Prototypes/`に保存・再取得byte一致。**本環境HTTP/Chromium制限のため実ブラウザ表示とCSV実ダウンロードは未検証、Mac検収待ち**。選択地区の景観マスク詳細図とPDFは未実装・独立HOLD。Phase2正式Release不変。[R04-A2報告](../reports/R04_A2_AE_Z03_Report_Viewer_v0.1/TECHNICAL_REPORT_JA.html)。


## R04-A3 LIT-AE内レポート・出力モジュール（2026-12-23）
R04-A2既存Z03/6CSVレポートを別ページではなく**LIT-AE内の同一HTMLでモジュール切替**に統合。地図のZ03とAE5/10/15選択をレポートへ引継ぎ、hash #map/#report・戻る/進む用コード、レポートCSSの独立スコープを追加。R04-A2から48ファイルbyte一致、Nodeモジュール/CSV 32地区84320指標PASS、JS構文・HTML ID検査、ZIP CRC/内部57 SHA PASS。非公開ZIP`LIT-P3-R04-A3-001_v0.1_20261223_PRIVATE.zip`（3,446,166 bytes SHA `d49611e145ecaf803eb2f00cac7157d9a79928446be2cb92d701cb2ae4851a0c`）をLibrary `/LIT_R04_Private/Accepted_Prototypes/`へ保存後に再取得・完全バイト一致。**Mac Chromeの画面切替・地図復帰・6CSV実保存は未受入**、PDFはF55 HOLD。正式Phase2 Release・AE成功v0.3・R04-A2原本を変更せず。[R04-A3報告](../reports/R04_A3_AE_InViewer_Report_Module_v0.1/TECHNICAL_REPORT_JA.html)。


## R04-A3 v0.2 右側地域カルテの「レポート」タブ（2026-12-23）
ユーザーのUI設計判断により、地図はLIT-AEのメイン機能として維持し、最上部の「地図・景観探索／レポート・出力」二択を削除。「レポート」の名称で、右側地域カルテの概要・景観構成・隣接構造・パッチ・地域特性と同列に追加。元R04-A3 v0.1、AE正式Release、AE成功版UIは保全。既存レポート85指標/6CSV・32地区の元JSONは改変なし。NodeのHTML構造・レポートソース・CSV整合PASS。private ZIP `LIT-P3-R04-A3-001_v0.2_20261223_PRIVATE.zip` (3,490,801bytes SHA `6f216f298f9f08ac9238290b570053ae2e8788fae4669458f5b18a2430b0a145`)、ZIP CRC/57ファイルSHA・Library再取得byte一致PASS。Macで実際の右パネル切替、レポート内CSV、地図/カルテへの復帰は未検収。[図版入り技術報告](../reports/R04_A3_AE_InViewer_Report_Module_v0.2/TECHNICAL_REPORT_JA.html)。


## R04-A3 v0.3 レポート別タブ表示（2026-12-23）
ユーザー実画面で右カルテの「レポート」タブ表示PASS。研究責任者判断により、**レポート詳細は右パネル内ではなく別ブラウザタブ/ウィンドウ**で開くよう修正。既存地図とInspectorは元タブで保持、現在Z03・AE5/10/15選択を`./report/?zone=..&level=..&autoload=1`経由で新タブに渡す。元の6CSVと85指標Adapterを再利用。R04-A3 v0.2、AE成功v0.3、Phase2正式Release不変。Node検査2件/CSV 32地区×6系列84320指標、ESM構文・ZIP CRC/内部57SHA PASS。成果`LIT-P3-R04-A3-001_v0.3_20261223_PRIVATE.zip` 3490093 bytes SHA `4036c58eace135c6e687984afc9b0cbde276f35deb11d58835d2e67da4adec90`をPrivate Libraryへ保存・再取得byte一致。**Mac実ブラウザの別タブ起動とCSV実保存は未検収、R05未着手**。[R04-A3 v0.3報告](../reports/R04_A3_AE_InViewer_Report_Module_v0.3/TECHNICAL_REPORT_JA.html)。


## R04-A3 v0.4 レポートのPDF印刷UI（2026-12-23）
研究責任者の「レポートを作成」→「PDF印刷」要望を反映。LIT-AE右カルテの「レポート」を押すと別タブを開き、選択Z03/AE分類のレポートを自動生成。ボタンからChromeのwindow.print()を呼び、ユーザーが「PDFに保存」を選択する。印刷前に85指標の全6分野を展開し、A4縦CSSでサイドバーを非印刷。CSV6系列と原JSON不変。R04-A3 v0.3の非変更53ファイルbyte一致。Nodeテスト3種・JS構文・ZIP内部58ファイルSHA/CRC PASS。非公開ZIP `LIT-P3-R04-A3-001_v0.4_20261223_PRIVATE.zip` (3,491,983 bytes、SHA `331981cf8d4d5e5868a16d4efb3d95c4d412ac43948bab6b90cf41eafeac08e6`)をPrivate Library `/LIT_R04_Private/Accepted_Prototypes/`へ保存・再取得の完全バイト一致。**実Chrome印刷と生成PDFのページ検収は未了**。ブラウザ手動PDF保存は今回の対象、バックエンド自動PDF生成のF55全体は独立HOLD。[HTML技術報告](../reports/R04_A3_AE_InViewer_Report_Module_v0.4/TECHNICAL_REPORT_JA.html)。


## R04-A3 v0.5 Z03焦点景観図・A案（2026-12-23）
研究責任者採用：Z03小地域レポートの右景観区分図は選択地区を中央に置き、ROI内有効景観セルのみAE景観色で表示し、外側は薄灰＋既存Z03境界線。OSM/外部タイルは使用しない。既存AE分類PNGと10m格子のZ03からEPSG3857表示専用mask 8011 bytesを新規派生、全32地区/3分類で共用。元GIS・85指標・6CSV・正式Phase2 Release・R04-A3 v0.4は不変。マスク400ピクセルの元10m格子逆投影一致、Node既存回帰・ZIP63ファイルCRC/個別SHA PASS。非公開ZIP `LIT-P3-R04-A3-001_v0.5_20261223_PRIVATE.zip`（3506302byte SHA `ea97597c8f5cbd6b84a846e87caccdbaed914599150aa46e17bb73638bc6789e`）をLibrary `/LIT_R04_Private/Accepted_Prototypes/`に保存して再取得完全byte一致。**Mac実地図・PDF印刷検収待ち、R05未着手。** [図版報告](../reports/R04_A3_AE_InViewer_Report_Module_v0.5/TECHNICAL_REPORT_JA.html)。


## R04-A3 v0.6：Z03周辺景観のグレースケール表示（2026-12-23）
ユーザーの希望に従い、右Z03焦点図の対象内部はAE景観元色、外側は**同じ既存AE PNGを低コントラストのグレースケール**に変換し、周辺Z03境界線と対象地区輪郭を残した。別背景やOSMは増やさない。既存10m Z03マスク・景観PNG・85指標・6CSVとPDF印刷ロジックは不変。Node4種PASS。元PNGとZ03表示マスクを使った画像ピクセル実測ではZ03-7内部142205画素のRGBA完全保持、外側866909画素R=G=B、全アルファ一致。Chromiumは管理制限でlocalhost遮断、Mac実画面/PDFはHOLD。ZIP `LIT-P3-R04-A3-001_v0.6_20261223_PRIVATE.zip`（3506344 bytes、SHA `caa9b7b59d4f7bc2d321221656fb8bf8c7ba9adf2a20b2888eb4edf402d3f133`）はPrivate Library `/LIT_R04_Private/Accepted_Prototypes/`へ保存・再取得原バイト一致/63件manifest SHA/CRC PASS。[図版入り報告](../reports/R04_A3_AE_InViewer_Report_Module_v0.6/TECHNICAL_REPORT_JA.html)。


## R04-A3 v0.7 修正：周辺景観グレーの階調が薄すぎる問題（2026-12-23）
研究責任者Mac Chrome画像ではv0.6周辺がほぼ白に見える。実ピクセル解析で旧変換がRGB 228〜244（標準偏差6.1）に集中、周辺の景観有効ピクセルは十分存在しておりデータ欠落ではないと判定。v0.7を別版として作成、元AE分類色を輝度順にRGB160〜224のカテゴリ別グレー（AE5/10/15の5/10/15階調）へ表示変換。選択Z03内RGBA・透明度不変。9組の元PNG/マスクPythonピクセル検査、Node4件、ZIP65ファイルSHA/CRC PASS。非公開ZIP`LIT-P3-R04-A3-001_v0.7_20261223_PRIVATE.zip` 3,541,135bytes SHA `b319c0e784456f6c62186f78d9f154abc74a2a94dab548436315e2dad2768448`をPrivate Library `/LIT_R04_Private/Accepted_Prototypes/`へ保存して原バイト再取得一致。Z03-7診断PNGでは周辺景観の濃淡を視認。**Mac実ブラウザ・PDF印刷の検収待ち、R05未着手**。[図版報告](../reports/R04_A3_AE_InViewer_Report_Module_v0.7/TECHNICAL_REPORT_JA.html)。


## R04-A3幾何照合：投影方向差・Z03境界（2026-12-23）
研究責任者の境界の傾きに関する質問を元AE正式解析資産R04-A3 v0.7で読取専用実査。UTM54 10m矩形の四隅をWeb Mercatorへ変換した結果、東西方向の傾きは**0.9204°**。表示画像はWeb Mercatorの水平外枠であり、見た目の角度差は正常な座標系方向差と説明できる。Z03-6/7/9/15の各20,000画素で元表示マスクとZ03ベクトルポリゴンを照合し、境界外0.335〜0.595%、距離最大6.805m。10m基底セルと約5m表示画素の離散化に整合し、大きな位置ずれは認めず**描画を回転させない**。カラーテーブルはユーザー指示により追加しない。元分類・CSV・PDFコード不変更。読取専用監査ZIP `LIT-P3-R04-GEOM-001_v0.1_20261223_PUBLIC.zip` SHA `f787a1dfe73310583a91c4b28e6e5f7d5e167a42b135b8c0c0fb90d8ccca5015` をLibrary `/LIT_R04_Private/Geometry_Audits/`へ保存・再取得原バイト一致/CRC PASS。[図版HTML](../reports/R04_A3_Geometry_Alignment_Audit_v0.1/TECHNICAL_REPORT_JA.html)。


### R04-A3 v0.7 表示・座標系の検収PASS（2026-12-23）
研究責任者が現状維持を明示的に承認。AE景観内部カラー・周辺グレーのレポート表示、EPSG:32654の10m分析格子とEPSG:3857の画像表示による約0.9204°の方向差を正常として受入。**変更なし**（EPSG:2451への変更・画像回転・セル追加・カラーテーブル追加なし）。工程台帳はA3_V07_DIRECTOR_ACCEPTED__GEOMETRY_ACCEPTEDとし、印刷・CSVの全件回帰はR10へ継承。科学的承認とは区別。


## R05-A1原単位・評価来歴第一段階監査（2026-12-23）
研究責任者のgoを受けR05-A1の源泉監査を実行。GitHub指標12、登録原単位45（candidate38/legacy7）、研究候補249（通常研究候補164/標本不足68/年次差5/定義未確認12）、移転プロファイル12を実ファイルから照合。元Private A05 payload ZIP SHA `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`を実読みし、27変種/12基準/3系列/全域81を確認。EN-04に直接対応するbaseline値0件。**指標ID接続のみPASS、具体的な使用value_id/rule/source/runは未立証でHOLD**、R05-A2は未開始。監査ZIP `LIT-P3-R05-A1-001_v0.1_20261223_PUBLIC.zip`（SHA `31abe7f180d4034ff649ad4be2427b2a6ed9f77a66f21d736fdcc89bea64987f`）をPrivate Library `/LIT_R05_Private/`へ保存・再取得byte一致。GitHub [図版入り監査報告](../reports/R05_A1_Coefficient_Provenance_Audit_v0.1/TECHNICAL_REPORT_JA.html)。独立Agentの外部起動ではなく当チャットの読取専用調査として実行、研究責任者ゲートで停止。


## R05-A1 v0.2：K19既存lineage再利用・A03明示ID照合（2026-12-23）
既存[ES-K19基礎監査](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-K19_BASELINE_AUDIT_CLOSEOUT_20261221.md)に、baseline45/45規則対応、DB内来歴312/312、元資料23/23 SHA、算術MATCH41/MISMATCH1/BLOCKED3のMac検査結果が記録されていることを回収（今回元DBを再実行していない）。新たにA03の実設定に記載された9シナリオの15明示`value_id`を登録45台帳と照合し15/15存在PASS。ただしA05はPR03を訂正版へ置換しており、その他のA05各変種も実使用係数の個別Run/行単位継承は未証明。K18uをbaselineへ昇格しない。成果`LIT-P3-R05-A1-001_v0.2_20261223_PUBLIC.zip` 7784byte SHA `d8bf0dcf09dac840057a012b98fd7d0ee1341785b83e0e4ea6f67996e912bedd`をPrivate Library`/LIT_R05_Private/`へ保存・回読、GitHub [技術報告](../reports/R05_A1_Coefficient_Provenance_Audit_v0.2/TECHNICAL_REPORT_JA.html)。R05-A2未着手。


## R05-A1 v0.3：A05全27変種の上流計算経路監査（2026-12-23）
既存Private A05元アーカイブSHA `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`の`workflow/integrate.py`を直接調査し、**27変種の上流ソースA02=5・A03=8・PR03訂正版=1・A04環境=3・K14再利用=3・A04 K18u候補=7**を確認。A05は旧PR03を除外し訂正版v0.1.1に置換。A03設定9シナリオ/15明示値ID、既存K19登録45・312来歴リンク再利用（算術41一致/1不一致/3保留）。ただしA05最終出力行に個別`value_id/rule_id/run_id`が残っていないため、**実使用係数の行単位系譜はHOLD**。成果ZIP`LIT-P3-R05-A1-001_v0.3_20261223_PUBLIC.zip`（19011bytes SHA`e001eea57b6c855a41514ed4cf3464f50f48db328ab18cc1feb91a703e4aa771`）、Private Library`/LIT_R05_Private/`保存・raw取得と完全byte一致/CRC/内部SHA PASS。GitHub [図版HTML](../reports/R05_A1_Coefficient_Provenance_Audit_v0.3/TECHNICAL_REPORT_JA.html) と[27変種台帳](../reports/R05_A1_Coefficient_Provenance_Audit_v0.3/R05_A1_27_VARIANT_SOURCE_SUMMARY.csv)。元原単位・GIS・A05評価値不変、R05-A2未着手、研究責任者検収待ち。


## R05-A2 v0.1：LIT-ES原単位・根拠read-only Viewer（2026-12-23）
研究責任者によるR05-A1上流経路監査の技術検収を受け、成功版LIT-ES Viewerから**別派生版**として「原単位・根拠（読取専用）」をA05評価パネル内に実装。12指標/27変種のcoefficient_id、係数単位と評価量分母、出典・元規則リンク、上流source・個別value_id候補、scientific approvalを区別し、**A05で実使用したvalue_idは27変種全てUNVERIFIED**と表示。原単位登録45のうち7件のみ表示例、他はGitHubの登録台帳にリンク（全行の局所表示は未実装）。EN04 baseline0、K18u249研究候補、PR03訂正版を誤って正式採用しない。元評価gzip・基底地図データはbyte不変。Node新テスト/既存A05/地図/座標4種PASS、元構成32ファイルbyte一致、ZIP44実ファイル＋manifest CRC/SHA PASS。私有ZIP `LIT-P3-R05-A2-001_v0.1_20261223_PRIVATE.zip` 2438124bytes SHA `1da9f7f6194e0b7a69eb52b492a4968ab45000d7b2c20aede5944d8e284e3e53`をPrivate Library `/LIT_R05_Private/Accepted_Prototypes/`へ保存・再取得完全byte一致。**Macブラウザでの係数警告・GH切替・リンクの検収待ち**。正式Release不変更。R06開始なし。[図版報告](../reports/R05_A2_ReadOnly_Coefficient_Viewer_v0.1/TECHNICAL_REPORT_JA.html)。独立Agent起動ではなく現在チャットで作成した成果。


## 表示名称辞書 v0.1（2026-12-23、横断設計採用）
研究責任者が、開発用の内部変数・研究管理名と利用者向け画面表示名を分離する方式を採用。正本`LIT_Master_Catalog/DISPLAY_NAME_REGISTER_v0.1.csv`へ**12指標と27変種＝39の表示名称案**を初期登録。全て`name_review_status=proposal`で名称自体は採否未決、LIT-AE/ESの内部IDや元計算成果は変更なし。規程`DISPLAY_NAMING_POLICY_v0.1.md`。今〜R06は辞書内容の収集・レビュー、R07部分PoC、**R08に全Viewer/レポート一括適用、R10統合検収**。AE5/10/15とES16は原分類を検証後に別登録、旧表現の無条件置換は禁ずる。進捗は[Issue #3](https://github.com/wyan60/LIT/issues/3)で管理。


### 2026-12-23 LIT-ES 6モジュールとGH50/GH75の画面整理案
ユーザーが表示名辞書の工程予定、GH50/GH75二択の主画面過密、将来の`ES概要／ES構成／ES地域特性／ES地域比較／レポート／AIに聞く`構成を議題とした。A02実測はGH50 2121セル(21.21ha)、GH75 1502セル(15.02ha)、差619セル(6.19ha)=全167245格子0.37%、ただしGH50施設農業格子約29.2%。形態ポリゴン7255/7264の差9。UIでGH50を代表表示候補としGH75を詳細設定・感度分析に移すが、分類閾値の科学的採用は保留、二系統のデータ・Run保存。R07にES構成・特性・比較を既存A06/EVから接続し、R08で辞書全面適用とESレポート、R09根拠付きAI、R10総合検収を計画。設計[MD](../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.1/DESIGN_NOTE.md)/[図版HTML](../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.1/DESIGN_NOTE.html)、[Issue #4](https://github.com/wyan60/LIT/issues/4)。既存Viewerを変更していない。


### LIT-ES Z03地域選択はLIT-AE方式を継承（2026-12-23）
LIT-ESメイン画面の地域選択はLIT-AE既存の固定地域（全域Z00/Z03）、地図fit・地域カルテ同期・全域復帰の操作と同じ仕組みを採用。R07冒頭で実コードのイベント契約を確認後、ES独立のZ03評価状態・6モジュールContextに接続する。GH感度・正式採否は別管理。仕様[MD](../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.2/DESIGN_NOTE.md)/[図版HTML](../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.2/DESIGN_NOTE.html)、Issue #4。設計登録のみで元Viewerは不変更。


### 2026-12-23 Knowledge Coreの横断利用とES相関・比較（設計v0.3）
知識基盤を`AIに聞く`だけに限定せず、**ES地域特性・ES相関／比較・AIに聞く**へ同じevidence-backed Knowledge Coreとして接続する方針。EV03既存252関連/256分母分解/7知識候補、EV03Aの66関連と各種検証を再利用。相関は因果・科学承認を意味しない。地図Z03選択は両Viewer既存方式を踏襲。6モジュールの第4を「ES相関・比較」とする設計候補で、地域比較はその中に保持。R07で根拠付き構造化知見・相関、R09でAI対話、R10で同一根拠検収。仕様[MD](../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.3/DESIGN_NOTE.md)/[図版HTML](../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.3/DESIGN_NOTE.html)。既存Viewer不変。


### Phase3-6 Master Catalog棚卸し v0.1（2026-12-23）
[棚卸し監査の図版入りHTML](../reports/P6_Catalog_Inventory_Audit_20261223_v0.1/AUDIT_REPORT.html)・[Markdown](../reports/P6_Catalog_Inventory_Audit_20261223_v0.1/AUDIT_REPORT.md)を保存。R04-A3 v0.7表示/幾何PASS、R05-A2 PR05実Mac表示PASS（GH75等はHOLD）、R02N AE命名PASS・履歴回帰HOLD、R10依存にR02N/R04、ES情報設計v0.2/v0.3のAsset/Location版別登録を確認・修正。39表示名は提案段階、GH50科学的閾値未承認。カタログ登録段階の版別資産行64・固有ID54、所在141、課題56、工程13。監査報告自身の登録後は各資産・所在が+1。DM02の11資産IDには個別Location行がなく、`P6-CATALOG-I01`で所在の段階的照合を保留。Mac・Driveの全実体SHAを今回再実行したものではない。


### LIT-AE/ES共通「地図レイヤ」管理 v0.1（2026-12-24）
研究責任者が両ViewerのZ03境界単独チェックを「地図レイヤ」折畳み＋主題1種類選択＋重ね合わせ複数ON/OFF＋不透明度へ拡張する設計を採用。GEE P1-06b Explorer β v13実ソースに12主題・Z03境界、分類修正、Z01/Z03差の3重ね合わせとopacityを確認。ただしローカルに12レイヤ全部が既存するとは未確認。R07-L0資産/権利/原座標/版監査→R07-L1 AE/ES派生共通UI→R07-L2参照レイヤ段階追加。R08報告・R10ブラウザ検収。Z03地域選択とレイヤ表示は別機能、GH50/GH75は分類シナリオなので単なるlayer checkboxにしない。元AE R04-A3 v0.7、ES R05-A2、Phase2 Release、原単位と解析値は変更せず。仕様[MD](../specifications/LIT_Phase3_P6_Common_Map_Layer_Control_v0.1/SPECIFICATION.md)・[図版HTML](../specifications/LIT_Phase3_P6_Common_Map_Layer_Control_v0.1/SPECIFICATION.html)、[Issue #5](https://github.com/wyan60/LIT/issues/5)。**仕様・工程登録のみ、未実装**。


### 2026-12-24 R07-L0 地図レイヤ資産監査実施
共通地図レイヤ管理の先行工程R07-L0を実行。GEE β v13の主題12種・overlay3種を、前日Library保全済LIT-AE R04-A3 v0.7とLIT-ES R05-A2 v0.1の**ZIP実体**に照合。AEの景観PNG3枚、元10m i32のOriginalFine15/GISFine15/Z01_Z03_mismatch/Z03、ESのES16 GH50/75画像とZ03境界を確認。AE/ESのZ03チェック・主題opacityは既存。H27土地利用・地形・相対LST・制度系の表示画像は両Viewer ZIPにないため、GEE元アセットをそのまま移植済みとせずHOLD。公開可能監査ZIP`LIT-P6-MAP-LAYERS-001_v0.2_20261224_PUBLIC.zip`（10488 bytes SHA `719c9e0afb0867a6924eafc4c618a3efb7ddac4a69f0d7c20602b1540990e608`）の16レイヤ台帳・入力SHA/静的検査・図版報告をLibrary `/LIT_R07_Private/`へ保存し、再取得原バイト一致。GitHub [図版技術報告](../reports/R07_L0_Common_Map_Layer_Asset_Audit_v0.1/TECHNICAL_REPORT_JA.html)。**L0監査PASS／L1共通UI・L2参照追加は未着手**。現行Viewer/原データ不変更。


### R07-L0追加：Phase3生成地価・ESレイヤ（2026-12-24）
前回のGEE12主題/3overlayの監査に、地価・生産性・環境性など**Phase3生成レイヤ15候補**を追加。A01 v0.8.0（統合道路14,417線・10m地価代理面167,245セル・距離と由来・地番照合）、A02（Z03×16区分経済評価/施設GH）、A03/A07生産GIS、A04/A08環境GIS、A05評価単位、A06プロフィール、EV03相関を各Runと既存DATASET台帳から照合。価格は市場取引値ではなく路線価由来の条件付き代理で、単位・出典・利用許諾・科学的採用・Mac実画面はHOLD。EV03相関は地図overlayではなくES相関・比較モジュールに配置する。[15候補台帳](../reports/R07_L0_Common_Map_Layer_Asset_Audit_v0.2/PHASE3_LAYER_CANDIDATES.csv)・[図版HTML報告](../reports/R07_L0_Common_Map_Layer_Asset_Audit_v0.2/TECHNICAL_REPORT_JA.html)。R07-L1/L2未着手、原本・計算値不変更。


### R07地図レイヤ：ベクトル原本ネイティブ表示の方針（2026-12-24）
路線価道路・Z03/行政境界・GH同質景観ポリゴン・施設/筆界などは元ベクトルを保持しMapLibreのGeoJSON/ベクトルタイルで扱う。景観・地価10mサーフェイス・DEM/LSTはラスタを維持。両者を一律変換せず元geometry/ID/CRS/属性/権利と表示派生物を分離。道路元価格と地価代理面は別レイヤ。R07-L0bの形式・利用可否の台帳追加とR07-L2の属性照会・重畳検収に組込み。[共通レイヤ仕様](../specifications/LIT_Phase3_P6_Common_Map_Layer_Control_v0.1/SPECIFICATION.md)。


### 2026-12-24 R07-L0bレイヤ台帳31件・R07-L1共通パネル試作
GEE由来16候補とPhase3生成15候補を統合した`LIT_Master_Catalog/LAYER_REGISTER_v0.1.csv`（31件）を作成。source_asset_id、形式、元CRS（未検証はVERIFY）、ネイティブvector/raster、アーカイブmember、科学的状態、利用条件HOLDを別列で管理。元GISベクトルはvector・地価代理/解析10mはraster。原バイト・権利・実ブラウザの完全検収ではない。[図版監査報告](../reports/R07_L0b_Layer_Registry_Audit_v0.1/TECHNICAL_REPORT_JA.html)。
この辞書を踏まえ、受入保管済みAE R04-A3 v0.7とES R05-A2 v0.1を**変更せず別派生版**`LIT-P6-MAP-LAYERS-001_v0.5_20261224_PRIVATE.zip`（5,927,796bytes、SHA `2d0eba81560abe090c98d7b36b6f1360c58679bf9c4b0894b66f3ab4f3b84b57`）へ複製。各ViewerのZ03チェック/主題opacityを折畳み地図レイヤパネルへ移設し、AEは5/10/15主題セレクトを既存ラジオのchangeへ中継、ESは現存する景観16区分を主題選択候補として登録。元のGIS/評価データはバイト不変、ES Node回帰4件/AE新JS構文/ZIP CRCとLibrary再読バイト一致PASS。派生ビルドスクリプト`LIT-P6-MAP-LAYERS-001_v0.5_build_l1.py`（Library保存・SHA `8a14718fa62ed8db90d429eb2a0cd1e066a99dbb8e2ad045ca1570d0427954be`）も回収。ただし**Mac ChromeでのUI動作・AEレポート・ESセル選択は未確認HOLD**、現行正式版として採用しない。[R07-L1図版報告](../reports/R07_L1_Common_Layer_Panel_Prototype_v0.1/TECHNICAL_REPORT_JA.html)。R07-L2の地価元GIS/DEM等は未着手。


### 2026-12-24 R07-L2 v0.6 地価ベクトル・代理面の表示試作
レイヤ辞書`LAYER_REGISTER_v0.2.csv`（31件）は、元のv0.1履歴を維持した上でA01 GPKGの**実CRS EPSG:32654**・道路14,417件、地価代理TIF 10m/5band/167245有効セルを実査反映。非公開A01 v0.8.0 ZIP SHA `2b75ef8fce624408651db9bbc41dad5c346b7df0d77c43eaf7b620cf3a202fdd`、A02 ZIP SHA `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9`をLibraryから原バイト取得・SHA照合し、元GISを変更せずES用派生試作`LIT-P6-MAP-LAYERS-001_v0.6_20261224_PRIVATE.zip`（6359991bytes、SHA `92d0fba0f141c80a3745bf25aef7d7bba3d6bb9e7c2193381749994b130cec47`）を生成。ROI＋200mに交差する道路**2413 MultiLineString**を全線形状/seg_idxを保ってWGS84 GeoJSONへ、地価代理10mをEPSG3857の1073×1007 PNGへ表示専用変換し、両方を地図レイヤの独立チェックへ接続。元AE v0.5ディレクトリ、ES A05/分類/地理セル・データはSHA不変。Node元4種、新GIS/NULL/manifest検査PASS。Private Library`/LIT_R07_Private/Prototypes/`にZIPとビルド/検証Pythonを保存しraw再取得byte一致。**Mac Chromeでの新道路表示・クリック・透明度は未検収**。地価は固定資産税路線価由来の条件付き診断代理、単位/公開許諾/科学的承認はHOLD。公開GitHubに生GISや個別価格値は置かない。[図版入り監査報告](../reports/R07_L2_Price_Vector_Raster_Prototype_v0.1/TECHNICAL_REPORT_JA.html)。R07-L2の他の土地利用/地形/環境層は今後。


### R07-L2 v0.6地価クリック照会の訂正と延期（2026-12-24）
研究責任者の最新実機報告で、**道路セグメントと地価代理面は地図クリックに反応しない**と判明。過去にクリックまで「PASS」と記載した監査は過大判定のため、最新R07工程状態を**地図表示/重ね合わせ/opacityはPASS、地価レイヤ個別クリック属性照会は未接続・HOLD**へ修正。表示と解析の既存機能は維持。アクティブレイヤの選択とヒットテストは将来の独立課題`P6-MAP-LAYERS-I03`として延期し、R07-L2 v0.6を即時修正しない。地価の科学的価格単位・再配布許諾も引き続きHOLD。


### 2026-12-24 R07-L2 v0.7：既存GIS解析レイヤ14種の一括追加
研究責任者の「登録できるレイヤをリストして一度入れる」提案を受け、既存A01/A02/A03/A04/A07/A08のPrivate原ZIPを再取得・SHA照合し、表示可能な14バンド（地価距離・出典、GH A/B・C候補、森林/水田/GH生産対象面積、商業/工業のA07更新候補、炭素ストック/年間吸収/EN04一次エネルギー、A08住宅/非住宅CO₂候補）を**一括で独立LIT-ES派生Viewer v0.7へ追加**。一度に主題1種類だけ選び、追加レイヤ専用opacityを調整。クリックで個別GIS値を出す機能は過去の見送り決定を維持。地図レイヤ操作以外は元v0.6のAE/ESデータ・評価・GH50/75が全バイト不変。14レイヤはEPSG32654原ラスタ→表示専用EPSG3857 1073×1007 RGBA、元NoDataと0をGISでは区別し画面では透明扱い。**EN02 NID吸収は元値が負**で、濃淡のため絶対値を使うが原値は不変更。A07/A08候補はA05へ自動適用しない。6原ZIP SHA・新画像SHA・元データSHA・ES Node4・ZIP manifest CRC PASS。Library `/LIT_R07_Private/Prototypes/LIT-P6-MAP-LAYERS-001_v0.7_20261224_PRIVATE.zip` **6,692,074bytes SHA `1e502ca1a6bbe9ceeb5628c071d477c827e7bc81352cf4443177d551671370cb`**、再取得byte一致PASS。Master Catalog`LAYER_REGISTER_v0.3.csv`は31候補＋14派生バンド＝45行（旧v0.2ヘッダ不整合は新v0.3で修正）。[図版入り報告](../reports/R07_L2_Batch_14_Layers_v0.1/TECHNICAL_REPORT_JA.html)。**Mac Chrome実表示・科学的承認・配布許諾はHOLD**。GEE参照の土地利用・DEM・LST等は元GeoTIFF未取得のため今回の14に含まず。


### 2026-12-24 R07-L2 v0.9：GEE方式のベクトル／ラスタ操作分離
ユーザーが「道路ベクトルはほかのベクトルレイヤとまとめて一つのグループ」「GEEレイヤUIを参考」と決定。v0.8中間版の道路をラスタSelectから外し、**ベクトルレイヤにZ03境界＋道路価格線の独立2チェック**、ラスタSelectに元14解析バンド＋地価代理面＝**15主題候補**を配置。GEE Explorerβ v13に倣って主題一つ＋重ね合わせ複数ON/OFF。不透明度も主景観・追加ラスタで独立。ベクトルクリックによる属性照会は従前の延期判断を維持。既存AE/ESデータ29実ファイルSHA不変、ES Node既存4件/新イベントテスト、JS構文・ZIP CRC PASS。派生試作`LIT-P6-MAP-LAYERS-001_v0.9_20261224_PRIVATE.zip` 6692832 bytes SHA `bc35b41bb8a1b4add19fb065f0df49c049587ce0ae5ad61dac20f4fc02cf934e`とbuild/testコードをPrivate Library`/LIT_R07_Private/Prototypes/`に保存、raw再取得完全一致。[図版入り仕様・監査報告](../reports/R07_L2_GEE_Style_Vector_Raster_UI_v0.1/TECHNICAL_REPORT_JA.html)。**Mac実ブラウザのv0.9表示は未検収**。旧v0.8は履歴保存、元A05・地価GIS・正式Releaseは不変更。


### 2026-12-24 R07 v0.9実画面確認・新規レイヤ自動発見の次工程
研究責任者がGEE式vector checklist＋15 raster SelectをMac画面で確認し「OK」。Z03・道路ベクトル同時表示と解析ラスタの選択状態は**v0.9画面構成のMAC_VISUAL_PASS**。道路や地価面の個別属性クリックは旧決定どおり未動作・延期HOLD。今後新しいVector/Rasterが登録された時に両Viewerの相応しいレイヤグループへ現れることを将来契約として採用。ただしv0.9は静的メニューで、**登録するだけでは自動反映しない**。
- R07-L3でLayer Registry→元SHA・権限・表示データ・科学的状態を確認したmanifestを生成し、チェック式ベクトル・選択式ラスタのメニューを動的構成。登録IDと正式表示名を分離し、許諾未確認レイヤは表示可扱いにしない。仕様[MD](../specifications/LIT_Phase3_P6_Layer_Auto_Discovery_v0.1.md)、[図版HTML](../specifications/LIT_Phase3_P6_Layer_Auto_Discovery_v0.1.html)。資産`LIT-P6-MAP-AUTO-001`・課題`P6-MAP-LAYERS-I04`。元Viewer/計算値不変。


### 2026-12-24 茅ヶ崎生成道路の北偏位・南側欠落：位置精度HOLD
研究責任者がv0.9ベクトル線を再確認し、藤沢公式R8は概ね合う一方、画像由来の茅ヶ崎道路線が北へずれ南側が欠けると指摘。A01 v0.7.3の相対画像位置合わせ`[-285.202762m East,+368.226355m North]`、合計**465.758804m**を原`summary.json`から実査。これは画像と抽出線の**相対一致**で、道路線のGIS絶対位置の承認ではない。A01 v0.8は画像由来線を市町界で先にclip、R07のv0.6表示用ビルドはROI周辺200mをBBox filterするため、位置ずれと線欠落の両要因を診断対象とする。現v0.9で道路は表示されるという**UI表示PASSは維持**するが、生成線の正確な地理位置・網羅率、派生地価面の位置由来精度はHOLD。藤沢公式道路を一律平行移動しない。切断前生成候補を照合する独立課題`P6-MAP-LAYERS-I05`を登録。[図版HTML監査](../reports/R07_L2_Road_Vector_Alignment_Audit_v0.1/TECHNICAL_REPORT_JA.html)。元GIS・Viewer/A05は不変。

## 2026-12-24 Phase3-6 全工程棚卸し v0.2・R07-L3検収反映
研究責任者Macで GitHub `LAYER_REGISTER_v0.3.csv` 全45行×14列の実台帳検査PASS、LIT-AE/ES両画面表示PASS、R07-L3 v0.4の合成TESTラスタ＋ベクトルをOFF→ON→OFFで追加・削除・消失するChrome E2E PASS。研究責任者の限定ACCEPTを取得。**これはR07-L3のManifest増分発見機能だけの技術受入**であり、R07全体・AE汎用overlay・科学的承認・公開許諾とは区別する。[受入記録](../reports/R07_L3_Chrome_E2E_Test_v0.4/DIRECTOR_GATE_DECISION_20261224.md)。

[13工程統合監査（図版HTML）](../reports/P6_Master_Catalog_Stage_Review_20261224_v0.2/TECHNICAL_REPORT_JA.html)・[Markdown](../reports/P6_Master_Catalog_Stage_Review_20261224_v0.2/TECHNICAL_REPORT_JA.md)・[工程別状態CSV](../reports/P6_Master_Catalog_Stage_Review_20261224_v0.2/STAGE_STATUS_SNAPSHOT.csv)。監査時点の登録件数はASSET版別83行/固有59 ID、LOCATION177行、OPEN_ISSUES62件、LAYER45行、STAGE13工程（報告自身の登録前）。`STAGE_REGISTER.csv` R07をL3受入＋R07残工程HOLDに訂正、`OPEN_ISSUES.csv` I04をE2E受入済みに更新。**R06/R08/R09/R10は未着手、R11将来HOLD**。R07のES地域選択・地域プロフィール・Knowledge Core連携、AE汎用overlayなどは未完。茅ヶ崎格子追加はIssue #6で延期し地価GIS不変。後続工程は研究責任者が別途承認する。

## 2026-12-24 R06-0 計算・原単位・評価来歴の読取専用監査
研究責任者の着手承認によりR06の最初の小工程R06-0だけを実施。既存ES原単位45登録値、K19過去監査312 lineage/41 MATCH/1 MISMATCH/3 BLOCKED、A03/A04/A05/A07/A08のconfig・Run Manifest、MasterのScript32/Run32/Computation19選択記録を照合。A05の**27変種は6つの上流系列へ全件接続**でき、A03の9シナリオ計15参照value_idは登録45値に存在。最新DM01結果索引36変種はA05旧27＋A07/A08追加9であり旧Baselineを無断上書きしない。**ただしA05最終結果行の個別value_id/rule_id/run_idは27件全て未立証**、K19未解決4件と科学的採否・権限HOLDを維持。今回Private ZIP現物の独立SHA再取得やMac DB再実行は未実施、過去検証と区別。原GIS・DB・係数・Viewerは不変更。R06-1 ScenarioOverrideは未着手、研究責任者検収ゲートで停止。
[27変種系譜CSV](../reports/R06_0_Provenance_Audit_v0.1/A05_27_LINEAGE_MATRIX.csv)・[構造検証JSON](../reports/R06_0_Provenance_Audit_v0.1/SOURCE_CHECKS.json)・[図版入り技術報告](../reports/R06_0_Provenance_Audit_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_0_Provenance_Audit_v0.1/TECHNICAL_REPORT_JA.md)。Issue #8に工程を登録。STAGE_REGISTERのR06状態はR06-0だけ部分PASSに更新。

## R06-1 ScenarioOverride契約の非破壊試作（2026-12-24）
R06-0の後続としてR06-1だけを着手。原単位と評価の正式DBを書き換えず、別JSONのScenarioOverrideに対する単位/分母/stock-flow/欠測/秘匿/根拠/権限のhard gateと時点/地域/来歴不足のsoft warningを独立Pythonで実装。合成EN03 fixtureの14/14試験PASS。入力にhuman_approvalと書いても信頼できる承認台帳未接続なら正式モード拒否。create-onlyによる同名上書き防止とSHA fingerprintもPASS。既存A05 27行の個別value_id/rule_id/run_idは未立証のまま。R06-2計算Runner・Mac実DB接続・Viewerは未着手。
[図版入りHTML](../reports/R06_1_Scenario_Override_Contract_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_1_Scenario_Override_Contract_v0.1/TECHNICAL_REPORT_JA.md)。コード・14試験・ログ・図版付き非破壊ZIP `LIT-P3-R06-1-001_v0.1_20261224_PUBLIC.zip`（SHA `5a43b9e61fe86f9705c497367a4355a2a7aec96fdf329e11c39ac26235fcc283`）をPrivate Library `/LIT_R05_Private/`へ保存し再取得完全byte一致PASS。資産・所在・工程状態とIssue #9を登録、研究責任者検収ゲートで停止。


## R06-2 最小診断計算Runner v0.1（2026-12-24）
研究責任者のR06-1了承後、R06-2単独工程に着手。R06-1 ScenarioOverride契約をREUSEし、活動量×係数をDecimalで計算して入力fingerprint・出典SHA・結果SHA・警告を別Run JSONへcreate-only保存する合成fixture専用Runnerを実装。Python19/19 PASS、元SQLite/A05/GIS/Viewer不変更。A05最終27行の係数/Run未立証によりA05厳密Baseline再現はHOLD、実データresolver/権限が未接続のため本Runnerは実データを受け付けない。数値・差分は仮想試験のみ。研究責任者ACCEPTまでR06-3を開始しない。[図版HTML](../reports/R06_2_Diagnostic_Runner_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_2_Diagnostic_Runner_v0.1/TECHNICAL_REPORT_JA.md)。コード・19試験・Runログ同梱ZIP `LIT-P3-R06-2-001_v0.1_20261224_PUBLIC.zip`（SHA `2c246e44ff4f04c3f890884417aa2ea702b066ed15a1f5b074b395fcd4329df9`）をPrivate Library `/LIT_R05_Private/`に保存し原バイト回読PASS。Issue #10、ASSET/LOCATION/OPEN_ISSUES、工程表へ登録。


## 2026-12-24 R06-3 Viewerシナリオ操作UI独立派生 v0.1
R06-2限定技術検収後、R06-3を単独実施。既存R07-L3 v0.4のLIT-AE/ES Viewerを上書きせずPrivate別派生し、LIT-ES右A05評価パネル末尾に**TEST明記の架空シナリオ操作UI**を追加。世帯数・係数のBigInt十進計算・差分・入力拒否・リセット、地図セル/GH/metric_keyの参照表示を実装。地図の実A05評価・係数DBを演算に投入せず、R06-2 Python Runnerとも未接続、Run保存なし。JS構文と既存Node5＋新規Node1検証PASS、元Viewer3ファイルだけ変更し他はbyte一致。コンテナChromiumのlocalhost試験は管理者ブロック、**Mac Chrome実機HOLD**。Private ZIP `LIT-P3-R06-3-001_v0.1_20261224_PRIVATE.zip`、6777736bytes SHA `4124b7849562e10d2ad6bd308409d1b54034bfbc27e3a802190d6d5a43ce826c` をLibrary `/LIT_R07_Private/Prototypes/`に保存・raw再読byte一致。 [図版技術報告](../reports/R06_3_Scenario_UI_Prototype_v0.1/TECHNICAL_REPORT_JA.html)、[MD](../reports/R06_3_Scenario_UI_Prototype_v0.1/TECHNICAL_REPORT_JA.md)。Issue #11で検収管理、R06-4自動着手なし。


### 2026-12-24 R06-3 Mac Chrome限定検収
研究責任者提示の`127.0.0.1:8790/lit-es-viewer/#evaluate`スクリーンショットと「ok」により、TESTシナリオ欄の**画面表示・既定仮想計算（1000×2.38=2380、1000×2.60=2600、差220）をMac visual PASS**として受領。[受入記録](../reports/R06_3_Scenario_UI_Prototype_v0.1/MAC_CHROME_VISUAL_ACCEPTANCE_20261224.md)。負数拒否・係数変更・リセット・GH切替の実操作はこの画像では未検収HOLD。実A05・R06-2 Python Runnerとの接続、Run生成・科学的採用は未実装。R06-4への自動着手なし。


### 2026-12-24 R06-3 Mac Chrome操作試験PASS追補
研究責任者提示の追加Mac画面で、係数変更に対する正負差分（GH75: 2800→3200 +400、GH50: 2800→2000 -800）、入力`-1`への`VALUE_FORMAT_OR_NEGATIVE`拒否、初期値復帰（1000・2.38・2.60、2380/2600/+220）を確認。**R06-3架空JS操作UIのMac操作試験PASS**。前回「負値入力拒否を判読できない」とした判断を訂正。既存A05全数値回帰・実A05/Python Runner接続・正式Run・科学的承認はHOLD。 [Mac検収追補](../reports/R06_3_Scenario_UI_Prototype_v0.1/MAC_CHROME_INTERACTION_CLOSEOUT_20261224.md)。R06-4未着手。


### 2026-12-24 R06-4 Agent工程限定委任契約（未実行）
研究責任者の指示により、R06-4は**合成fixtureに限定した依存グラフ・変更影響範囲・増分再計算・SHA不変性・再現性**の独立Agent検証として切り出した。実A05/係数DB/GIS/正式Viewerの変更・再実行禁止、A05最終27行のvalue_id/rule_id/run_id未立証を保持、旧Runnerの優先REUSE、元コード・入力・Run・テスト・図版HTML・台帳回読の回収と研究責任者検収停止を指示。[R06-4 Agent handoff Issue #12](https://github.com/wyan60/LIT/issues/12)。**Issue登録はAgentの起動・実行完了を意味しない。**


## 2026-12-24 R06-4 合成増分再計算・再現性検証 v0.1
研究責任者の着手指示「始めてください」を受け、Issue #12の**合成データ限定作業**をこのチャットの同期実行として完了。独立Work Agentを起動したものではない。R06-2元ZIPのSHA `2c246e44ff4f04c3f890884417aa2ea702b066ed15a1f5b074b395fcd4329df9`を検査し、契約・診断Runnerの2コードをバイト不変で再利用。新規DAG＋dirty-set合成fixtureで旧19＋新21＝40テストPASS、変更A→AB→TOTALだけ3/5再実行、B/Cは結果値とSHA不変。全量/増分出力fingerprint一致、独立4JSON再実行SHA一致。初回テスト4失敗（previous引数をRun全体として渡したテスト誤り）を記録し修正後PASS。**実A05/GIS/係数DB/Viewerは計算・変更していない**。Private Library `/LIT_R05_Private/LIT-P3-R06-4-001_v0.1_20261224_PUBLIC.zip`、28,031bytes SHA `4be154f84e99df344926d5be0d1a6359e52c2e2b264d7d0c014afca59ff91f80`、Library再取得原バイト一致。Script/Run/Workflow/Computation各台帳へ実体所在を登録。 [図版HTML](../reports/R06_4_Synthetic_Incremental_Validation_v0.1/TECHNICAL_REPORT_JA.html)、[MD](../reports/R06_4_Synthetic_Incremental_Validation_v0.1/TECHNICAL_REPORT_JA.md)。**合成技術試験PASS、実データ/HOLD、研究責任者検収待ち**、次工程自動着手なし。


## 2026-12-24 R06-4限定検収・R06-5実データ接続preflight（読取専用）
研究責任者がR06-4合成40/40・dirty-set値/出力SHA・独立再実行PASS、実A05/GIS未検証を了承し「はい、進めましょう」と指示。**R06-4合成計算技術だけ限定ACCEPT**。実データ計算は未承認。R06-5としてMaster Catalog README/規程、係数登録45レコード、DM01 METRIC_CATALOG36レコード、R06-0 A05 27マトリクス、A05 RUN_MANIFESTを選択回読。45固有value_id、A05旧27＋A07/A08後続9を構造照合。実A05元Private ZIPおよびMac元係数SQLiteの直接SHA/スキーマ照合は今回できておらず**アクセス検証HOLD**。過去A05 392877評価行/105チェックのManifest情報を今回の再実行結果と混同しない。実A05/GIS/SQLite/Viewerは不変更・再計算なし。
[図版HTML事前監査](../reports/R06_5_Real_Data_ReadOnly_Preflight_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_5_Real_Data_ReadOnly_Preflight_v0.1/TECHNICAL_REPORT_JA.md)・[36接続ゲート](../reports/R06_5_Real_Data_ReadOnly_Preflight_v0.1/METRIC_CONNECTION_GATE_36.csv)・[検証JSON](../reports/R06_5_Real_Data_ReadOnly_Preflight_v0.1/SOURCE_CHECKS.json)、Issue #13。資産・所在・OPEN_ISSUES I06・STAGE_REGISTERを更新。次工程は元Private A05 ZIP/SQLiteのread-only直接照合を先行し、信頼できる実データresolverと権利検証までは計算に入れない。


## 2026-12-24 R06-6 原本読取専用監査 v0.1
研究責任者「次へ進む」を受け、実データ再計算は禁止したままR06-6を実施。Private LibraryのR03派生原ZIP `LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip` 1,949,846 bytesを直接取得し、SHA `500456a7981d913674b9dd6db6b7ac510f32dcdb4d1a33e07f7cecf3fd5a4c9a`一致、35メンバーCRC PASS、内部Manifest記載34ファイルSHA/サイズ34/34 PASS。gzip評価payloadの27変種/3系列/81集計、Z03 32・GH50 7255・GH75 7264の構造を直接確認。一方、**元A05統合ZIPとMac原係数SQLiteは今回実体取得・直接SHA照合できていない**。派生ZIPの合格を原本認証と混同せずHOLD。Mac専用read-only検証スクリプトを作成し、当環境実行ではR03 PASS・A05/SQLite NOT_ACCESSIBLEでexit2（安全停止）。PUBLICコード・図版付き報告ZIP `LIT-P3-R06-6-001_v0.1_20261224_PUBLIC.zip` 7350 bytes SHA `d638d8eb5e0c8e86873f98f69a834e2cc0afc3db11566721dcbcb3b8b1fa75d2`をLibrary `/LIT_R05_Private/`に保存・raw readback byte一致。[図版HTML](../reports/R06_6_Original_ReadOnly_Audit_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_6_Original_ReadOnly_Audit_v0.1/TECHNICAL_REPORT_JA.md)。元DB/GIS/A05/Viewerは不変更。R06-6は研究責任者ゲートで停止。


## 2026-12-24 R06-7 Trusted Resolver合成専用ゲート v0.1
研究責任者の指示「Macでの検収は後にして、先へ進められることがありますか」「そうしてくください」により、**R06-7単独工程だけ**実施。既存R06-4 ZIPのSHA `4be154f84e99df344926d5be0d1a6359e52c2e2b264d7d0c014afca59ff91f80`を実読みし、契約・診断Runner・増分グラフ3モジュールのコードバイトを不変REUSE。合成専用Trusted Resolverを新実装し、ID/版/ZIPメンバー/サイズ/SHA256、地域/年/分母/単位/stock-flow、権限・出典、公開禁止・承認自己申告・実データ指定のfail-closedを検査。**旧40＋新27＝67テストPASS、2回実行**。ZIPは26,653bytes SHA `44dafd3af79db4361cfb533086fa0a69793a0240aeed53c668c1e24392356cb5`、Private Library `/LIT_R05_Private/`保存・raw byte一致・CRC/22個別SHA PASS。コード・テスト・Runログ2回・manifest・図版HTML/MD/SVGを保持。[GitHub図版HTML](../reports/R06_7_Trusted_Resolver_Synthetic_v0.1/TECHNICAL_REPORT_JA.html)、[技術報告MD](../reports/R06_7_Trusted_Resolver_Synthetic_v0.1/TECHNICAL_REPORT_JA.md)、[Issue #15](https://github.com/wyan60/LIT/issues/15)。Asset/Location/Script2/Run2/Workflow1/Computation1/Issuesを登録。**合成Catalogは正式な署名付き独立証拠Catalogではない**ため、元A05 ZIP・Mac SQLiteの真正性・公開許諾・科学的承認・実データ計算は引き続きHOLD。R06-8は未着手、研究責任者検収ゲートで停止。


## 2026-12-24 R06-8 合成DAG版付き依存契約・増分計算影響範囲の検証
研究責任者の「次に行けることがあれば行きましょう」に基づきR06-7合成機能の限定技術検収を前提に**R06-8だけ**着手。R06-7 ZIP原SHA `44dafd3af79db4361cfb533086fa0a69793a0240aeed53c668c1e24392356cb5`照合、従前のcontract/Runner/DAG/Resolverは元バイトREUSE。新規の版付き`dependency_contract.py`はgraph_id/version、ノード種別・依存・入力/証拠SHA、Method、コード/Policy SHAを保持し、未申告変更・依存循環・版再利用・コード変更・自己承認等を拒否。
旧67＋新25＝**92/92 PASS**。初回は1試験でValueErrorの例外変換漏れを確認し`DependencyHold`へ修正、失敗・修正履歴を保全。合成ノードA/AB/TOTALだけ再計算、B/Cの値・SHA不変。全量/増分結果一致、別Pythonプロセスで7つの成果JSONのSHA完全一致。実A05/係数DB/GISの演算・Viewer更新なし。
資産ZIP `LIT-P3-R06-8-001_v0.1_20261224_PUBLIC.zip` 86,229bytes、SHA `d6a23a8efcba67e8590dc87148f30f05a9f4d4d6c7f04ebb94921e81337feb3d`、Private Library `/LIT_R05_Private/`へ保存してraw再取得完全byte一致、内部44ファイルSHA/CRC PASS。Script2/Run2/Workflow1/Computation1及びASSET/LOCATION/OPEN_ISSUES I09へ登録。[図版HTML](../reports/R06_8_Dependency_Contract_Synthetic_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_8_Dependency_Contract_Synthetic_v0.1/TECHNICAL_REPORT_JA.md)・[Issue #16](https://github.com/wyan60/LIT/issues/16)。**合成仕様PASS、実A05/SQLite/科学的承認HOLD、研究責任者検収待ち**。次工程未着手。


## 2026-12-24 A05統合原本ZIP再発見・現物SHA/CRC検証（R06-6追補）
Google Driveの`04_LIT開発`/`LIT開発`および主要LIT関連サブフォルダを調査、接続ChatGPT Space一覧は0件。一方、ChatGPT Private Library**ルートをページング**して`ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`を取得。ファイルサイズ**16,727,397 bytes**、実SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f` がA05 Run Manifestの旧登録値と完全一致。ZIP全39メンバーCRC PASS、内部`ARCHIVE_MANIFEST.json`記載38個の個別SHA・サイズ38/38 PASS。
**原A05 ZIPの実体取得・SHA・CRCのHOLDは解消。** Mac原単位SQLiteについてはユーザーが`/Users/w.yan16/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite`の所在を確認済みだが、当環境で直接SHA・SQLite `quick_check`やスキーマを検証していないためHOLD。A05結果行の`value_id/rule_id/run_id`個別lineageもHOLD。原ZIPの評価実値は公開せず、実データ再計算は行わない。
[追補図版HTML](../reports/R06_6_Original_ReadOnly_Audit_v0.1/A05_ARCHIVE_RECOVERY_20261224.html)・[MD](../reports/R06_6_Original_ReadOnly_Audit_v0.1/A05_ARCHIVE_RECOVERY_20261224.md)、Issue #14。今後はMacへの中間ZIP一括ダウンロードに依存せず、GitHub/Private Library/Google Driveの既存資産直接取得を優先。


## 2026-12-24 ユーザー指示：横断資産管理・Macダウンロード最小化（恒久規程）
LIT資産はGitHub・Google Drive・ChatGPT Private Library／アクセス可能なGPT Space・Macに分散。研究責任者は**Master Catalogを唯一の横断索引として厳格に管理し、AIが接続先から直接既存ファイルを探索・回収・SHA検査すること**を正式指示。ユーザーの手動ダウンロードはMac GUI/実機検収・Mac固有未接続原本等、直接取得不可能で人間の確認が必須の場合に限定。通常のZIPダウンロードや再アップロードを当然視しない。探索時は登録済み所在・フォルダ・ルートの選択的ページングを用い、未発見・アクセス不能・不存在を区別。各Assetの保存先・版・SHA・真正性検査・科学的承認/秘匿区分・Run/Workflowの根拠を更新して再取得照合。詳細は[管理規程の2026-12-24追補](MANAGEMENT_POLICY.md#横断的な所在管理と手動ダウンロードの最小化2026-12-24ユーザー正式指示)。原本A05 ZIP復旧実例にも適用。既存の「三拠点」は正本の従来整理であり、**探索対象を三拠点に限定しない**。


## 2026-12-24 R06-7・R06-8研究責任者の限定技術ACCEPT／R06-9合成Python–Viewer API実装
研究責任者は「6-7, 6-8はパスですね」と明示。R06-7（67件）とR06-8（92件・独立7 JSON SHA再現）を**合成fixture範囲限定で正式技術検収ACCEPT**として記録。実A05、Mac元係数SQLite、A05最終27行の行単位value_id/rule_id/run_idと科学的採用は引き続きHOLD。
R06-9は既存R06-8 ZIP SHA `d6a23a8efcba67e8590dc87148f30f05a9f4d4d6c7f04ebb94921e81337feb3d`を再利用し、pure Python合成API `src/presentation_api.py` と独立JS `viewer_adapter.mjs`を開発。旧92＋新24＝**Python116/116 PASS**、JS7/7 PASS。別Pythonプロセスで116/116再実行PASS、プレビュー2 JSONのバイトSHA再現一致。合成A基準2380→2600・差220、dirty A/AB/TOTAL、再利用B/C、TOTAL8130→8350。**実Viewer配線・HTTPサーバ・Run正式保存・元A05/GIS/SQLiteへの書込み・実データ計算はなし**。
成果 `LIT-P3-R06-9-001_v0.1_20261224_PUBLIC.zip` 39,249bytes SHA `62f00726e50b3ea28560581c0dfe8937f88c36883581b5c7a06b4be5b527e5b9`、Private Library `/LIT_R05_Private/`から原バイト再取得一致、ZIP CRC・Manifest33/33 SHA・サイズPASS。[図版HTML](../reports/R06_9_Synthetic_Viewer_API_Contract_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_9_Synthetic_Viewer_API_Contract_v0.1/TECHNICAL_REPORT_JA.md)・[Issue #17](https://github.com/wyan60/LIT/issues/17)。ASSET/LOCATION/SCRIPT2/RUN2/WORKFLOW1/COMPUTATION1/OPEN_ISSUES I10/工程表を登録。**R06-9合成契約PASS・研究責任者検収待ち**、次工程未着手。


## 2026-12-24 R06-9限定ACCEPT／R06-10合成Viewer表示橋渡し v0.1
研究責任者の「ok，そちらは正本を保管とのことです。次へ行きましょう」により、R06-9合成API（Python116+JS7）を限定技術ACCEPTとしてR06-10へ着手。Master Catalog README/規程を回読、Private Libraryの既存R06-9 PUBLIC ZIP（SHA `62f00726e50b3ea28560581c0dfe8937f88c36883581b5c7a06b4be5b527e5b9`）とR06-3 PRIVATE ZIP（SHA `4124b7849562e10d2ad6bd308409d1b54034bfbc27e3a802190d6d5a43ce826c`）を実取得・照合。旧Viewerはprivateで**コード配布・実配線・上書きなし**。R06-9の旧`viewer_adapter.mjs`をバイト不変REUSEして独立`display_bridge.mjs`を追加。固定合成応答2件の値・delta整合・SHA形式・出典・権限・科学的未承認を検査し、不正時はHOLD/値非表示・`textContent`で描画。
Node新19/19＋旧JS7/7 PASS。公開可能な合成コード・データのみの別版ZIP `LIT-P3-R06-10-001_v0.1_20261224_PUBLIC.zip` **12,443 bytes** SHA `aa784ee99e9c23da83eaf83b1a3282e817a81e16ed8c6286a1be71476fbbc657`。Private Library `/LIT_R05_Private/`へ保存・raw再取得バイト一致・ZIP全CRC・内部14ファイルSHA照合PASS。[図版HTML](../reports/R06_10_Viewer_Display_Bridge_Synthetic_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_10_Viewer_Display_Bridge_Synthetic_v0.1/TECHNICAL_REPORT_JA.md)・[Issue #18](https://github.com/wyan60/LIT/issues/18)。ASSET・LOCATION・SCRIPT2・RUN2・WORKFLOW1・Computation1・OPEN_ISSUES I11と工程表を更新。**正式Viewer/実通信/Mac SQLite/元A05最終行系譜はHOLD、研究責任者検収ゲートで停止**。ユーザーの手動ダウンロードなし。


## 2026-12-24 R06-10限定ACCEPT／R06-11独立TEST Viewer合成結合 v0.1
研究責任者「はい、次へ行きましょう」を受け、R06-10の合成表示ブリッジに限定した技術ACCEPTを記録し**R06-11単独工程のみ**実施。Master Catalog README・管理規程を回読。既存R06-10 ZIP（SHA `aa784ee99e9c23da83eaf83b1a3282e817a81e16ed8c6286a1be71476fbbc657`）とR06-3 PRIVATE Viewer ZIP（SHA `4124b7849562e10d2ad6bd308409d1b54034bfbc27e3a802190d6d5a43ce826c`）をPrivate Libraryから取得し、**実体SHA一致**。既存API adapter・bridge・固定合成JSONをバイト不変でREUSE。Private Viewerは参照のみ、GIS/実A05評価payloadを新成果ZIPに含めない。独立HTML・controller・appを新規作成し、固定係数`2.60`のプレビュー/依存表示とクリア、2.60以外の入力・不正応答・偽科学承認のHOLD時全値非表示を実装。
Node新Controller **16/16 PASS**、R06-10旧Bridge **19/19 PASS**。Container Chromiumは `ERR_BLOCKED_BY_ADMINISTRATOR`のため実ブラウザ目視PASSではない。Pythonとの通信や正式Viewer統合・実データ再計算は実施せず。新ZIP `LIT-P3-R06-11-001_v0.1_20261224_PUBLIC.zip` 17,719 bytes SHA256 `d35286f20007981b91187d22d73cabbf110d8350e15cf7a3277d31e8fa1540d0`、Private Library `/LIT_R05_Private/`へ保存しraw再取得で完全byte一致、19メンバーCRC・18ファイル個別SHA PASS。[図版HTML](../reports/R06_11_Standalone_Synthetic_Viewer_v0.1/TECHNICAL_REPORT_JA.html)、[MD](../reports/R06_11_Standalone_Synthetic_Viewer_v0.1/TECHNICAL_REPORT_JA.md)、[Issue #19](https://github.com/wyan60/LIT/issues/19)。ASSET/LOCATION/SCRIPT2/RUN2/WORKFLOW1/Computation1/OPEN_ISSUES I12と工程表を更新。**ブラウザ・Mac SQLite・A05行係数系譜・正式Viewer統合HOLD、研究責任者ゲートで停止**。ユーザー手動ダウンロードの要求なし。


## 2026-12-24 R06-11限定技術ACCEPT／R06-12独立Viewer検収準備・統合回帰
研究責任者「はい、次へ行きましょう」によりR06-11の合成Controller/Bridge Node試験に限り限定ACCEPTし、R06-12単独工程を実施。Master Catalog README/管理規程を再照合し、Private Library R06-11 ZIP `LIT-P3-R06-11-001_v0.1_20261224_PUBLIC.zip` SHA `d35286f20007981b91187d22d73cabbf110d8350e15cf7a3277d31e8fa1540d0`直接一致。旧HTML/Controller/Bridge/Adapter/合成JSONはbyte不変REUSE。新規のNode簡易DOMイベント試験は**10/10 PASS**、構成と安全性の静的監査**9/9 PASS**、旧Controller16/16・Bridge19/19も回帰PASS、Node構文6/6 PASS。初回静的監査8/9（コメント中`innerHTML`誤検出）を検査正規表現だけ修正して9/9、失敗・修正ログ収録。**模擬DOMは本物のChrome/Safari検収ではない**。元A05/GIS/係数SQLite/正式Viewer不変更、実ブラウザ・Python通信と原単位DB/最終結果行lineageはHOLD。
別版PUBLIC合成パッケージ `LIT-P3-R06-12-001_v0.1_20261224_PUBLIC.zip` **25,711 bytes** SHA256 `4d12600acbcc8ae43800a86dd76068174acad6c20f9a0675d1c1ddd36e9cede1` をPrivate Library `/LIT_R05_Private/`へ保存しraw再取得完全バイト一致、ZIP CRC・29ファイル個別SHA照合PASS。[MD](../reports/R06_12_Browser_Acceptance_Preflight_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../reports/R06_12_Browser_Acceptance_Preflight_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #20](https://github.com/wyan60/LIT/issues/20)。Asset/Location/Script2/Run2/Workflow1/Computation1/Open Issues I13・工程表を更新。**R06-12合成監査PASS・実ブラウザHOLD・研究責任者検収待ち**、後続工程自動進行なし。


## 2026-12-24 R06-12 Mac Chrome合成TEST操作の研究責任者限定検収ACCEPT
R06-12独立TEST ViewerをMac Chromeで検収。`file://`初期表示は可能だがクリック無反応。独立フォルダで`python3 -m http.server 8791 --bind 127.0.0.1`として`http://127.0.0.1:8791/`から開くと、固定係数2.60で`SYNTHETIC PASS`・基準2380.00、変更2600.0、差+220.00を研究責任者スクリーンショットで確認。2.70では`HOLD | REJECTED RESPONSE — no values displayed`と研究責任者報告。表示クリアによるIDLE復帰は研究責任者「はい、pass」をもって限定検収受入（クリア後画像なし、ユーザー申告）。**実ブラウザ合成表示・HOLD・クリア操作を限定ACCEPT**。原因としてfile URLでES Modulesがブロックされた可能性を残すがConsoleで確証未取得。
R06-12のNode旧16+19、新10+静的9と別系統の実機根拠を保持。[Mac実機検収記録](../reports/R06_12_Browser_Acceptance_Preflight_v0.1/MAC_CHROME_ACCEPTANCE_20261224.md)、[Issue #20](https://github.com/wyan60/LIT/issues/20)。原A05 ZIPの真正性は先行検収PASS、Mac原係数SQLite、A05最終行`value_id/rule_id/run_id`、Python通信、正式Viewer、科学的承認はHOLD。次工程へ自動進行なし。


## 2026-12-24 R07-P1：Z03別ES16景観構成とA05既存評価プロフィール（読取専用）
研究責任者の「R07未完成から始めましょう」に基づき、正式ロードマップR07の**Z03プロフィール構築に限る独立工程R07-P1**を当チャットで同期実行（独立Work Agentを起動したものではない）。Master Catalog README/管理規程とR07-L0〜L3所在を選択回読、Private LibraryのR01診断ES16 ZIP SHA `f7818fc14f429540cdf021c5b59d0bfe5c9d0e3b4f34d028ecc6d9bb84eb2009`とA05元ZIP SHA `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`を現物回収・照合。R01実10m分類/Z03コードをクロス集計し、**32 Z03（31有効、Z03-3は0セル）×16 ES16×GH50/GH75の2診断案=1,024行**。A05原本Z03×27の**864行**を値・status・denominator・coverageの文字列一致で保全、**301 NULL、864/864 NOT_APPROVED**。原単位から実数値を再計算せず、GH代替案を合算せず、10m分析セル面積とA05 official_area_m2を混同しない。Python unittest **22/22 PASS**、別出力先へ再実行した3CSV+1JSONのSHAが**4/4完全一致**。
PRIVATE資産ZIP `LIT-P3-R07-P1-001_v0.1_20261224_PRIVATE.zip` 40,398 bytes SHA `2b8e6c225fc93626f8d2a78ce877004559c791efd60f2a6d1b9b067f9f42fe9e` をPrivate Library `/LIT_R07_Private/`へ保存しraw再取得byte一致、ZIP CRC/Package Manifest19ファイルSHA PASS。**Z03別実評価数値CSVはPrivate ZIPに限定**、公開GitHubには構造結果と手法・図版のみ。[図版HTML](../reports/R07_P1_Z03_ES16_A05_ReadOnly_Profile_v0.1/TECHNICAL_REPORT_JA.html)、[MD](../reports/R07_P1_Z03_ES16_A05_ReadOnly_Profile_v0.1/TECHNICAL_REPORT_JA.md)、[Issue #21](https://github.com/wyan60/LIT/issues/21)。ASSET、LOCATION、DATASET3、SCRIPT2、RUN3、WORKFLOW1、COMPUTATIONAL ASSET1、OPEN_ISSUESと工程表に登録。
R07-L0〜L3・R03の検収済みViewer、元A05/GIS/原単位SQLiteは変更なし。**R07-P1実原本読取・再現性PASS、科学的採用・結果行value_id/rule_id/run_id・任意領域評価・Viewerプロフィール組込はHOLD**。研究責任者検収前にR07-P2に自動着手しない。

## R07-P2 v0.2 Z03プロフィールのPrivate Viewer試作（2026-12-24）
R07-P1の実原本から作成した読取専用Viewer v0.2をPrivate Libraryに保存。32 Z03・ES16 1,024行・A05 864行（NULL301、全行NOT_APPROVED）。P1由来Private JSON不変、追加14静的チェック・Node6試験PASS。独立プレビューで地図/セル領域を維持してA05上部にZ03プロフィールを配置し、Z03直接選択を追加。実ブラウザ検収・正式Viewer反映・科学承認はHOLD。資産ID `LIT-P3-R07-P2-001`、[公開可能な図版HTML](../reports/R07_P2_Viewer_ReadOnly_v0.2/TECHNICAL_REPORT_JA.html)、[検収Issue #22](https://github.com/wyan60/LIT/issues/22)。Private ZIP SHA `a9422bdcd06f40a2d6cad0aabbd521ef95f224bd537d6506e0f58d7e73d83fd8`。GitHubには実値を公開しない。

## R07-P2 v0.2 研究責任者Mac実機一括検収（2026-12-24）
研究責任者はZ03地図クリック、GH50/GH75切替、Z03-3空領域、A05 NULL/NOT_APPROVED、既存レイヤ・地図・A05共存の**5/5項目PASS**をチャットで明示。**独立Private Viewer v0.2の操作・表示について限定技術ACCEPT**。スクリーンショットやConsoleログは新たに受領しておらず、独立自動ブラウザ試験とは区別。先行静的14/14・Node6/6・Manifest134/134・Private Library byte一致を維持。元ZIP・R01/A05・係数DB・正式Viewerは不変。科学的採用と正式Viewer統合・公開はHOLD。[検収MD](../reports/R07_P2_Viewer_ReadOnly_v0.2/MAC_VIEWER_ACCEPTANCE_20261224.md)・[図版HTML](../reports/R07_P2_Viewer_ReadOnly_v0.2/MAC_VIEWER_ACCEPTANCE_20261224.html)・[Issue #22](https://github.com/wyan60/LIT/issues/22)。

## R07-P3 v0.1 非破壊統合候補・回帰監査（2026-12-24）
R07-P2 v0.2の研究責任者Mac GUI 5/5 ACCEPTを入力証拠としてREUSE。R07-L2 v0.9・R07-P1・R07-P2のZIP現物SHA一致、P1 CSV3本とP2 JSON文字列一致、146機械チェック・Node旧4スイートPASS。Viewer実装はP2と完全byte identicalで保持。独立候補 `LIT-P3-R07-P3-001_v0.1_20261224_PRIVATE.zip`（6,731,023 bytes、SHA `350697c74430d0f3bf4a55698a6b37a1f7ac65170046435d0ef221c75e3c8adb`）をPrivate Library `/LIT_R07_Private/Prototypes/`へ保存・再取得byte一致、ZIP CRC・Manifest140ファイルSHA照合。正式Viewerの更新・P3の新規Mac GUI検収・A05科学的採用はHOLD。[図版HTML](../reports/R07_P3_NonDestructive_Integration_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R07_P3_NonDestructive_Integration_v0.1/TECHNICAL_REPORT_JA.md)・[Issue #23](https://github.com/wyan60/LIT/issues/23)。独立Agentではなく当チャットの同期実行。

## R07-P4 v0.1 同質景観ポリゴン診断対照の読取専用アダプター（2026-12-24）
Viewerの実機検収をまとめて行う研究責任者指示を受け、R07-P3のGUI HOLDを維持したままEV02既存同質ポリゴン対照の**非表示データ工程**を独立実行。EV02 Private原本（5,437,018 bytes、SHA `93e3b52248f4899371427d070dbf5dcd0d70bede8e031f24e77fbe8e90c25e51`）を現物直接取得し、既存プロフィール14,519行・型内分布512行・対照18組36事例の13評価変種を読取専用で照合。初回GH系列誤推測による試験失敗を記録・修正し**9/9 PythonテストPASS**、Private成果ZIP `LIT-P3-R07-P4-001_v0.1_20261224_PRIVATE.zip` 14,450 bytes SHA `8e65bd3f0b51384a9f3c2f7a1acc2ad96bf8025842633da542dfacfc03808e20` を `/LIT_R07_Private/Prototypes/` に保存・再取得byte一致、CRCとManifest11ファイルSHA確認。元EV02原本は重複保存せず再利用。**Viewer連動、任意領域のGIS計算、科学的承認はHOLD**。[図版入りHTML](../reports/R07_P4_Polygon_Contrast_ReadOnly_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #24](https://github.com/wyan60/LIT/issues/24)。

## R07-P5 v0.1 同質景観ポリゴン対照の読取専用Viewer接続（2026-12-24）
R07-P3 ViewerとR07-P4のEV02 18組36事例×13指標を、元計算を変更せず独立Viewerパネルへ結合。選択した対照組・指標のHigh/Lowの原本値・面積・対象量・適用量・状態を並列に表示。既存P3の変更はindex.html 1件だけ、その他旧140ファイル不変、追加JSとPrivate JSONのみ。**JS構文3・旧Node回帰4・P5 JSON構造1の8/8機械検証PASS**。Private資産 `LIT-P3-R07-P5-001_v0.1_20261224_PRIVATE.zip`（6,748,728 bytes、SHA `1235d4fdbd108cabb293ec40151fea99538b7cc6a9057d857ac859465063404d`）を `/LIT_R07_Private/Prototypes/` に保存・raw再取得完全一致、ZIP CRC・Manifest146ファイルSHA PASS。正式Viewer本体、A05、原単位、EV02の再計算・上書きなし。地図上のEV02ポリゴン直接クリックは未実装。**P3/P5のMac Viewer検収一括待ち、科学的採用・正式Viewer統合・公開HOLD**。[図版入りHTML](../reports/R07_P5_EV02_Viewer_Integration_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R07_P5_EV02_Viewer_Integration_v0.1/TECHNICAL_REPORT_JA.md)・[Issue #25](https://github.com/wyan60/LIT/issues/25)。

## R07-P6 v0.1 EV02登録ポリゴン地図選択・読取専用対照連動（2026-12-24）
P5 Viewer実体・EV02 GPKGをPrivate Libraryから直接取得しSHA照合、EV02元幾何32固有ポリゴン（EPSG:32654）をMapLibre用WGS84へ表示専用変換。18対照組・36 high/low役割が原GPKGの32ポリゴンと完全一致。新P6では診断レイヤの地図クリックからP5の対照組を選ぶ機能を別版で追加。GH50原本のみ、複数役割は候補を明示。P5の旧143ファイルbyte不変、評価JSONの再計算・書換えなし。**Node1・構文3・旧Node回帰4の8/8 PASS**。Private ZIP `LIT-P3-R07-P6-001_v0.1_20261224_PRIVATE.zip` 6,760,908 bytes SHA `53c2183f299a533680d972b00706260dc3cf5dc7d1ade5a2a575dc18a4c26eec` は `/LIT_R07_Private/Prototypes/` に保存、再取得bytes完全一致、ZIP CRC・Manifest152/152 PASS。**Mac実機一括Viewer検収、正式Viewer反映、科学的承認、任意領域計算はHOLD**。[図版入りHTML](../reports/R07_P6_EV02_Map_Selection_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #26](https://github.com/wyan60/LIT/issues/26)。

## R07-P7 v0.1 GH75同質ポリゴンの既存原本再利用監査（2026-12-24）
A02/GIS原GeoPackage gh50=7,255・gh75=7,264（EPSG:32654）をPrivate Libraryから現物直接取得し、EV02の全14,519ポリゴンプロフィール・A05の14,519評価単位とseries+unit_id／景観型／セル数／面積を照合。不一致0。両系列各167,245セル・16,724,500m²、EV02型内分布各256行。系列別14×2＋共通5の**33/33検査PASS**。GH75の既存幾何と評価値は新規生成せずREUSE可能。GH75の対照選定は未実施（EV02の18組36側事例はGH50のみ）。任意領域GIS評価は単位・分母・被覆率・NULL/stock/flow/Runを整理した別契約までHOLD。成果 `LIT-P3-R07-P7-001_v0.1_20261224_PRIVATE.zip` 7,678 bytes、SHA `f1b0b2e7eabe88533c011b61c7b87f73dc353ba7d24071ac1cc00710cec6fdb3` をPrivate Library `/LIT_R07_Private/Prototypes/` 保存・再取得・内部manifest照合。元A02/A05/EV02は不変。[技術MD](../reports/R07_P7_GH75_Arbitrary_Preflight_v0.1/TECHNICAL_REPORT_JA.md)・[図版入りHTML](../reports/R07_P7_GH75_Arbitrary_Preflight_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #27](https://github.com/wyan60/LIT/issues/27)。Viewer一括Mac検収・正式統合・科学的承認HOLD。

## R07-P8 v0.1.1 GH75全ポリゴン・EV02プロフィールの読取専用Viewer接続（2026-12-24）
R07-P6とA02原GeoPackageおよびEV02元プロフィールをPrivate Libraryから直接取得し元ZIP SHA照合。A02 GH75 7,264 MultiPolygonを表示専用WGS84へ変換し、EV02 GH75 7,264件×13指標の原文字列／欠測／評価状態をIDで接続した新しい独立Viewerを作成。GH50はP6の診断32事例表示を維持し、GH75選択時に7,264ポリゴンの地図クリックから既存プロフィールを表示。**169機械チェックPASS**（既存Node回帰・新実データ試験・JS構文・旧ファイルbyte照合）。初回新規Node試験の相対importパス誤りは修正・再試験済み。成果 **`LIT-P3-R07-P8-001_v0.1.1_20261224_PRIVATE.zip`**（7,933,758 bytes、SHA `33028f45652c33012929fffc41e67398c69d90a31d65b3e26e282f260e84c634`）は `/LIT_R07_Private/Prototypes/` に保存しraw再取得byte一致、ZIP CRC・Manifest165件SHA一致。v0.1は過去履歴として保持し、v0.1.1にビルド・試験コード追補。元A02/EV02/A05、係数DB、正式Viewer変更なし。**一括Mac GUI検収・GH75 High/Low選定・任意領域計算・科学的承認・正式統合HOLD**。[図版入りHTML](../reports/R07_P8_GH75_Viewer_ReadOnly_v0.1.1/TECHNICAL_REPORT_JA.html)・[Issue #28](https://github.com/wyan60/LIT/issues/28)。

## R07-P9 v0.1 任意領域ES評価の計算境界・Fail-Closed契約（2026-12-24）
既存A02/A05/EV02のPrivate ZIP3原本を現物取得しSHA・ZIP CRC PASS。A05・EV02の評価/分母/状態の列構造を調査した上で、任意領域のT0（既存完全ポリゴン値の不変参照）・T1（純幾何交差・面積）・T2（指標別新規評価）・T3（科学的承認/正式Viewer）を明確に分離。**T0再利用のみ可能、T1は次工程候補、T2/T3はHOLD**。NULL→0、平均の単純面積按分、GH50+GH75混合、異単位/分母/stock-flow合算を禁止するFail-Closed判定器の合成**10/10試験PASS**。新規空間交差や指標値は計算していない。公開可能な契約・コード・図版のみの成果 `LIT-P3-R07-P9-001_v0.1_20261224_PUBLIC.zip`（8,437 bytes、SHA `ebf582abb7f3678dac4ba70806a7ae33deca791640f50879b1bc55329f5d5380`）をPrivate Library `/LIT_R07_Private/Prototypes/` に保存、raw再取得bytes一致、CRC・Manifest8ファイルSHA一致。[図版入りHTML](../reports/R07_P9_Arbitrary_Region_Contract_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #29](https://github.com/wyan60/LIT/issues/29)。一括Mac Viewer検収・正式統合・科学的承認はHOLD。

## R07-P10 v0.1 任意領域T1純幾何交差と面積保存（2026-12-24）
P9で分離したT1幾何計算だけを実装。A02 Private原ZIPを実体SHA照合しGH50 7,255・GH75 7,264の元GeoPackage（EPSG:32654）から、実地物上に設定した人工150×130m ROIとのintersection・交差面積・ROI被覆・境界切断を求めた。両系列ともROI19,500m²・被覆16,400m²・域外3,100m²・交差22（内包13、境界切断9）・二重計上差0。人工ROIはユーザー指定領域ではない。**Python unittest11/11 PASS**（CRS/不正幾何/域外/混合GH/二重計上等のfail-closedを含む）。**metric_values=null、scientific_approval=NOT_APPROVED**で、既存評価値/原単位を一切計算・変更しない。成果 `LIT-P3-R07-P10-001_v0.1_20261224_PRIVATE.zip`（13,469 bytes、SHA `0c2c99dc01bcdbbc5a992c264ca30aacd7d582a7d58585df387b8d7a684b82ff`）をPrivate Library `/LIT_R07_Private/Prototypes/` に保存、raw再取得完全一致、ZIP CRC・内部13ファイルSHA一致。元A02 ZIPは別参照・再同梱せず。[図版入り技術報告](../reports/R07_P10_Geometry_Only_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #30](https://github.com/wyan60/LIT/issues/30)。Viewer描画・Mac一括検収・T2新規ES値・科学的承認・正式Viewer統合はHOLD。

## R07-P11 v0.1 地図描画→T1純幾何localhost API接続（2026-12-24）
R07-P8検証済み独立ViewerとP10 T1純幾何Pythonモジュールを再利用し、地図での頂点指定・確定・純幾何計算・結果表示を**別Private試作**として実装。A02実GH50/GH75 GeoPackageをスタンドアロンのローカル演算用に必要最小範囲でPrivate ZIP同梱。127.0.0.1専用サーバーを新設（起動`start_r07_p11_t1.command`、Python shapely/fiona/pyproj）、地図入力をEPSG:32654で交差。**Python実データ12/12、旧Viewer Node6スイート、JS構文、ローカルAPI POST200 PASS**。旧P8の非公開データ3件byte一致、正式Viewer/原本/計算値無変更。成果 `LIT-P3-R07-P11-001_v0.1_20261224_PRIVATE.zip` 9,356,004 bytes SHA `c70f4d65f5fbb6a496958db9d14a9cbe7293a73fdada5115464d0ec2ecf772bb` をPrivate Library `/LIT_R07_Private/Prototypes/` に保存、raw再取得byte一致、ZIP CRC・Manifest179/179 PASS。**実Mac GUI一括検収、T2新規ES計算、正式統合、科学的承認はHOLD**。[図版入りHTML](../reports/R07_P11_T1_Viewer_Drawing_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #31](https://github.com/wyan60/LIT/issues/31)。

## R07-P11 v0.1 任意領域の地図描画と純幾何T1のローカル接続（2026-12-24）
検収済みR07-P8 v0.1.1を独立派生し、地図の頂点指定・領域確定・クリアと、P10純幾何Pythonの`127.0.0.1`ローカルAPI接続を追加。P8既存4コードファイルのみ変更し、非公開評価・GH75幾何3データはbyte不変。T1実機に必要なA02元GPKGはPrivate成果ZIPにのみ収録し、公開GitHubには掲載しない。**実A02 Python12/12、既存Viewer Node6スイート、JS構文、API POST200（GH75交差14件、metric_values:null）PASS**。成果`LIT-P3-R07-P11-001_v0.1_20261224_PRIVATE.zip`（9,356,004 bytes SHA `c70f4d65f5fbb6a496958db9d14a9cbe7293a73fdada5115464d0ec2ecf772bb`）をPrivate Library `/LIT_R07_Private/Prototypes/` 保存、raw再取得完全SHA一致、ZIP CRC、179/179現行Manifest SHA PASS。P11の起動は従来静的サーバーではなく`start_r07_p11_t1.command`を使う。Script3・Run1・Workflow1・Computational1・OPEN_ISSUES2・AUDIT_LOGを登録。[図版入りHTML](../reports/R07_P11_T1_Viewer_Drawing_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #31](https://github.com/wyan60/LIT/issues/31)。**P3-P11のMac一括GUI検収、正式Viewer更新、T2の任意領域ES値計算、科学的承認はHOLD**。

## R07-P3〜P11 Mac一括Viewer機能検収29/29 ACCEPT（2026-12-24）
研究責任者はMac Chrome `127.0.0.1:8789/lit-es-viewer/`でR07-P11 v0.1の基本地図・既存A05（A4）、Z03地域プロフィール（B5）、EV02診断対照（C4）、GH50/GH75ポリゴン選択（D5）、任意領域の描画・T1純幾何結果（E8）、リロード・localhost API（F3）について**29/29項目を個別PASSと明示**。独立Private Viewerの機能を**研究責任者Mac実機の限定技術ACCEPT**とする。これは本人の検収申告に基づき、AIによる29件独立ブラウザ自動試験や科学的精度確認ではない。前ターンで提示された画面3枚は部分的な補助根拠。対象P11 ZIP SHA `c70f4d65f5fbb6a496958db9d14a9cbe7293a73fdada5115464d0ec2ecf772bb`（既往保存照合値）、元ZIP・GIS・係数・評価値は無変更。
[29項目検収台帳](../reports/R07_P3_P11_MAC_ACCEPTANCE_20261224/ACCEPTANCE_MATRIX.csv)・[図版入りHTML検収報告](../reports/R07_P3_P11_MAC_ACCEPTANCE_20261224/MAC_ACCEPTANCE_REPORT.html)・[MD](../reports/R07_P3_P11_MAC_ACCEPTANCE_20261224/MAC_ACCEPTANCE_REPORT.md)・[Issue #31](https://github.com/wyan60/LIT/issues/31)。選択同質ポリゴンが地図で強調表示されない問題は[Issue #32](https://github.com/wyan60/LIT/issues/32)に別建て継続（GH50は対照選定32件、GH75は全7,264件）。**正式Viewer正本昇格・T2任意領域ES計算・科学的承認・結果値の係数/Run系譜・外部公開はHOLD**。OPEN_ISSUESでGUI検収待ちは閉じ、UXとT2を継続。

## R07-UX01 v0.1 モジュール型Viewer UI・選択ポリゴン強調（2026-12-24）
研究責任者の29/29 Mac受入済みR07-P11 Private Viewerから独立派生し、地域プロフィール、同質景観・EV02対照、任意領域T1幾何、A05評価・根拠の4モジュールタブに整理。GH50 EV02選定32件・GH75全7,264件をクリックしたとき別GeoJSONソースで高コントラスト輪郭・半透明塗りを表示。GH切替とT1描画開始時はhighlight解除。GH50全7,255件のポリゴン境界追加は未実施。元P11 ZIP SHA `c70f4d65f5fbb6a496958db9d14a9cbe7293a73fdada5115464d0ec2ecf772bb` を実体照合してREUSE、旧コード5ファイルのみ変更、172既存ファイルbyte不変。**Node/JS構文合計22コマンドPASS**、Private ZIP `LIT-P3-R07-UX01-001_v0.1_20261224_PRIVATE.zip` 9,359,467 bytes SHA `acd0fed93c12540e5144ae2ed89e56ab3aa813f3cbdb7e39d045c2d1fa434486` を `/LIT_R07_Private/Prototypes/` に保存し、raw再取得bytes一致、ZIP CRC・183 member SHA PASS。新規Script3・Run1・Workflow1、AUDIT、OPEN_ISSUES2を登録（新規計算Methodなし）。元Privateデータ・係数・T1計算器を改変しない。[技術報告HTML](../reports/R07_UX01_Modular_Workbench_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #33](https://github.com/wyan60/LIT/issues/33)。**新UIのMac GUI検収・GH50全件レイヤ・T2新規ES評価・科学的承認・正式Viewer統合はHOLD**。P11の既存29/29技術検収は保持。

## R07-UX02 v0.1 GH75同質景観ポリゴンの参考主題図化（2026-12-24）
研究責任者承認により、GH50をLIT-ES評価の通常基準とし、GH75の全7,264同質ポリゴンを**主題図の選択肢**として維持。主題図は「GH50景観16区分ラスタ」／「GH75同質景観ポリゴン・16型着色（参考）」から1つ選び、Z03・道路など補助レイヤは独立。主題図変更だけではA05/EV02/任意領域T1のGH50評価条件を変更しない。旧計算条件のGH50/GH75切替は「感度分析・抽出条件」に折りたたむ。GH50全7,255件ポリゴン主題図は未実装。
R07-UX01のPrivate元ZIP SHA `acd0fed93c12540e5144ae2ed89e56ab3aa813f3cbdb7e39d045c2d1fa434486` を現物照合し、別版`LIT-P3-R07-UX02-001_v0.1_20261224_PRIVATE.zip`（9,376,208 bytes、SHA `ca3e25b3d0f59b371390228357a02a839d6085bdce10a54cb2f516236b9fe0ba`）をPrivate Library `/LIT_R07_Private/Prototypes/` に保存・raw再取得byte一致、ZIP CRC・190ファイル個別SHA PASS。変更した既存4ファイル以外180件バイト不変。新Node契約・旧Node全回帰・JS/Shell構文PASS。起動スクリプトは使えるlit環境を自動判別するよう修正。**UX02のMac GUI受入・正式Viewer統合・科学的承認・T2 ES新規計算はHOLD**。[図版入り技術報告](../reports/R07_UX02_Thematic_Map_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #34](https://github.com/wyan60/LIT/issues/34)。

## LIT-ES-VIS v0.1 12指標の種類別可視化と地域ESバランスシート設計（2026-12-24）
研究責任者の「概念を無視せず、数値を種類別に見せ、最終バランスシートへ」という判断に基づく**設計書のみ**の新資産。R07-UX03 Private ZIP実体SHA `4b3abc93714cdbee1097608e89523814bd870b24c90c0d41c7dad79a7da518a5` を照合し、内包 `lit-es-viewer/data/a05_r05_metric_snapshot.json` の**12指標・27評価変種**を読み、原ラベル・単位・分母・集計方法を変種別CSVに記録。概念軸は「土地価値stock」「年間経済/生産flow」「炭素stock」「年間吸収flow」「エネルギー・CO₂負荷」に分けた。GH50の基本案・GH75参考図、経済性・生産性・環境性の教育的三分類を維持するが、異単位の値を合算・恣意的正規化しない。地域バランスシートは面積、資産、年次生産、自然資本、環境フロー/負荷、トレードオフ、根拠の7欄。経済性と生産性の面積当たり数値が近いという観察は独立分布検証待ち。生態系サービスと社会経済活動による排出負荷を区別。
成果 `LIT-ES-VIS-001_v0.1_20261224_PUBLIC.zip`（11,812 bytes、SHA `281b3fd08ef28d0eb87320eaf0c966a5053a556d064dc7eee5a5a53544e04eec`）をPrivate Library `/LIT_R07_Private/Presentation_Design/` に保存、再取得バイトSHA一致、CRC・Manifest5ファイルPASS。ZIPには27変種対応表CSVとバランスシート7項目CSV、図版SVG、図版入りMD/HTML、manifest。GitHub公開版は設計概要・図表のみ（Private数値・幾何なし）。[図版入りHTML設計報告](../reports/LIT_ES_VIS_Concept_Balance_v0.1/DESIGN_REPORT_JA.html)。正式Viewer改変・全指標の数値分布検証・原単位科学承認・T2はHOLD。

## LIT-ES-MOD v0.1 3軸・6モジュール・7区分バランスシート出力設計（2026-12-24）
LIT-ES-VIS-001の**12指標・27評価変種**とES-M02-EV_DM01のViewer要件に基づき、空間スケール（全域/Z03/同質ポリゴン）×概念（ストック/フロー/相互関係）×評価群（経済性/生産性/環境性）の**27表示交点（27評価変種とは別）**、6モジュール（概要、構成、地域特性、相関・比較、レポート、AIに聞く）、7区分地域ESバランスシートを設計。Knowledge Coreの面積・原単位・適用条件・規則・評価結果・Run系譜・承認状態と演算基盤を分離した入出力契約を含む。GH50は基準、GH75ポリゴンは参考主題図。環境性のストック/吸収/負荷を分離し、異単位の合算とNULL→0の誤変換を禁止。ROI T1幾何のES値生成はHOLD。
成果 `LIT-ES-MOD-001_v0.1_20261224_PUBLIC.zip`（15,154 bytes、SHA256 `85483b16db828509f2cf4252c9e3a4904f4f5467bc3881df9ed7d0bf45c85a46`）をPrivate Library `/LIT_R07_Private/Presentation_Design/` 保存、ZIP CRC・Manifest8件SHA PASS。詳細仕様MD/HTML、構成SVG、6モジュールCSV、27表示交点CSV、Knowledge契約CSV、Viewer↔KGのJSON案、7区分CSV、Manifestを同梱。[公開図版付き仕様](../reports/LIT_ES_MOD_Module_Output_v0.1/MODULE_OUTPUT_SPEC_JA.html)。これは**設計候補**であり、次期6モジュールViewer実装と科学的受入はHOLD。現行検収済みViewer・A05原本・原単位・T1計算を変更していない。

## LIT-ES-UI-DESIGN v0.1 画面レイアウト・グラフ設計（2026-12-24）
研究責任者の3段階「**空間スケール＝評価対象 → 経済性・生産性・環境性＝計算・結果 → ストック/フロー/相互関係＝解釈・見せ方**」に従い、6モジュール共通画面（上段対象選択、左主題図・景観16型凡例/面積、中央地図、右Knowledge Core根拠、下段M01〜M06結果）を設計。面積を3群共通の基盤ストックとし、C01面積構成、C02土地資産、C03期待地代、C04生産基盤、C05年間生産、C06炭素ストック、C07年間吸収、C08環境負荷、C09相互関係、C10バランスシートの10種類のグラフ/出力仕様を作成。原本A05 **12指標・27変種**の単位・時間基準を参照。比較不能な系列を同じ軸・総合点に合算せず、欠測・未承認の状態を維持。GH50基準、GH75参考主題図。公開可能なデザインモック（操作タブと選択群、**実GISと実値は含まない**）、図版付きMD/HTML、図版SVG、グラフ10類型/モジュール6件CSV、表示契約JSONを別資産に保存。
成果`LIT-ES-UI-DESIGN-001_v0.1_20261224_PUBLIC.zip`（17,478 bytes、SHA `b8e06f7d3e7d78875d6e039860b19c739eeb71254deaacf0348f7560e902df0f`）はPrivate Library `/LIT_R07_Private/Presentation_Design/` 保存・再取得。ZIP CRC・Manifest7原本SHA検査PASS。HTML構造・ローカルリンク・JS構文PASS。**ブラウザ環境により独立Chrome表示確認は未実施**。公開可能な[図版付き概要](../reports/LIT_ES_UI_Screen_Graph_Design_v0.1/DESIGN_REPORT_JA.html)をGitHub登録。元Viewer/係数/評価データは変更せず、実データ図表監査・Mac GUI・正式リリースと科学的承認はHOLD。

## LIT-ES-MOD-IMP01 v0.1 6モジュールの既存Viewer第一段階実装（2026-12-24）
研究責任者が [LIT-ES-MODの3軸6モジュール設計](../reports/LIT_ES_MOD_Module_Output_v0.1/MODULE_OUTPUT_SPEC_JA.md) を採用し「仕様書とカタログに入れて実装」を指示。以降の補遺に従って**空間対象→評価群→ストック/フロー・相互関係→統合出力**の順序を優先し、LIT-ES-MOD-001を設計基準とする。元R07-UX03 Private ZIPの現物SHA `4b3abc93714cdbee1097608e89523814bd870b24c90c0d41c7dad79a7da518a5` を照合し、新Private版で**M01 Z03概要、M02 12指標27変種A05のEC/PR/ENとstock/flowフィルタ、M03同質ポリゴン診断とT1幾何**を6タブに接続。M04相関・比較、M05地域バランスシート自動出力、M06 AIは設計済み**未実装表示**。元の計算・評価値・面積・係数・GISを変更しない。既存変更4ファイル、**197既存ファイルbyte不変**、Node旧新9テストファイル・JS構文・DOM検証PASS。成果 `LIT-ES-MOD-IMP01-001_v0.1_20261224_PRIVATE.zip` 9,334,398 bytes SHA `0acfa1a3fcadc396852339f0185fdf6089eb34ef5edfcf47b9de6af35e0b40cb` をPrivate Library `/LIT_R07_Private/Prototypes/` 保存、raw再取得SHA一致、ZIP CRC・Manifest203全件PASS。[図版入りHTML技術報告](../reports/LIT_ES_MOD_Implementation_M01_M03_v0.1/TECHNICAL_REPORT_JA.html)・[Issue #35](https://github.com/wyan60/LIT/issues/35)。**Mac GUI、新規種類別グラフ、M04〜M06、T2新規ES値、科学的承認、正式Viewer統合はHOLD**。研究責任者検収ゲートで停止。

## LIT表示用語辞書 v0.2（2026-12-25）
研究責任者がv0.1の全93語をレビューし、「旧藤沢係数→藤沢係数2012」（PR03/PR05/PR06）、「森林年間吸収 2012教材→森林年間吸収 2012NID」を表示名として指定。原本ラベル・内部ID・係数・評価値・科学的状態は変更しない。K14はA05で再利用した過去のZ03単位環境評価アーカイブの内部参照記号（EN01/EN02/EN03）で、現A04環境系列とは別。**K14略号の正式展開と2012教材⇔2012NIDの原典対応は未確認でHOLD**。辞書93語、画面表示変更4行、全93行HTML、JSON、CSV、図を`LIT-DISPLAY-TERMS-001_v0.2_20261225_PUBLIC.zip`（19,715 bytes、SHA `7cb74e07cba64fe850805bd62127f80418dcb69248c5070e4ca44166a1d48530`）としてPrivate Library `/LIT_R07_Private/Display_Dictionary/`保存。元v0.1は不変。ZIP CRC・Manifest5件SHA照合PASS。[図版入りHTML報告](../reports/LIT_Display_Terms_v0.2/TECHNICAL_REPORT_JA.html)。Viewerソース未変更。

## LIT-ID-ONTOLOGY v0.1 工程・指標・原典・表示IDの分離（2026-12-25）
研究責任者の要請により開発工程A05／資料参照K14／指標EN02／評価変種EN02_K14／外部原典NID-JPN-2024／画面M02を独立した名前空間に整理。識別子67件、根拠つき関係44件、確認度をCONFIRMED/PLAUSIBLE/UNVERIFIED/REJECTED等で区別。A04のK14既存Z03環境評価の再利用はマニフェスト確認済み。環境省・国立環境研究所によるNID 2024年提出版の公式存在を確認（森林・土地利用の第6章、提出年とデータ対象年は異なる）。ただし**K14の正式展開名とNID 2024の実際の係数/表参照、2012教材↔2012NIDの原典一致は未検証**であり、K14とNIDを同一資料扱いしない。
新規候補辞書`LIT-ID-ONTOLOGY-001_v0.1_20261225_PUBLIC.zip`（8,995 bytes、SHA256 `7a24d74d6c76a0629088649a086150c6b013dfa011474cd021a0ebece02102ac`）はPrivate Library `/LIT_R07_Private/Knowledge_ID_Dictionary/` に保存、CRC・6原本SHA照合PASS。既存Knowledge Core SQLite・原単位・A05・Viewerは不変。[仕様MD](../reports/LIT_ID_Ontology_v0.1/IDENTIFIER_SCHEMA.md)・[図版入りHTML](../reports/LIT_ID_Ontology_v0.1/IDENTIFIER_REPORT_JA.html)。後続の正式Knowledge Core統合と最終値のvalue_id/rule_id/run_id追跡は別工程でHOLD。

## LIT-ES M01景観階層・面積監査 v0.1（2026-12-25）
研究責任者承認のM01「地域説明・面積構成・基本情報・根拠」精密設計に先立ち、最新Private `LIT-ES-MOD-IMP01-001` 現物SHA `0acfa1a3fcadc396852339f0185fdf6089eb34ef5edfcf47b9de6af35e0b40cb` のLIT-AE元階層`Major5/Small10/Fine15`とES16の二系列を実バイナリで照合。167,245セルにAE**大5・中10・Fine15の一意対応15組**を確認。一方、ES16はコード160（GH50 2,121セル／GH75 1,502セル）以外にもFine15とコード差分がGH50 3,211セル／GH75 3,220セルあり、**ES16をAE大5/中10の子分類として無条件集計しない**。Z03 32地域×GH2案の面積整合64/64 PASS。M01初期はES16面積構成を基本、AE階層は別系列の参考、正式対応辞書はHOLD。人口・世帯・建物は出典年次と空間単位を別監査。
成果 `LIT-ES-M01-AUDIT-001_v0.1_20261225_PUBLIC.zip` 5,968 bytes SHA `69dd0f97cbe274ef6af1f34386c5c855dad40e988e8f5f246eb22c0996f8e79a` をPrivate Library `/LIT_R07_Private/M01_Design/` に保存、ZIP CRC・内部6ファイルSHA PASS。図版入り[HTML報告](../reports/LIT_ES_M01_Hierarchy_Audit_v0.1/TECHNICAL_REPORT_JA.html)、対応表CSV、分類差分CSV、監査JSONを記録。元Viewer・原単位・評価値は無変更。

## LIT-ES-M01-LAYOUT v0.1 面積実値・人口世帯ダミーの画面試作（2026-12-25）
研究責任者はM01地域概要の4段構成とES16分類を基本とし、AEの大5/中10/細15は必要に応じた文章への言及だけに限定。人口・世帯は実データが未整備のため「未接続」ダミー枠で画面を仕上げることを指示。M01独立Private HTML試作を開発し、**全域とZ03 32地域**を選択可能にした。元`LIT-ES-MOD-IMP01` Private ZIP現物SHA `0acfa1a3fcadc396852339f0185fdf6089eb34ef5edfcf47b9de6af35e0b40cb`を確認。既存GH50 ES16の32×16＝512行・Z03面積整合32/32、全域167,245セル=1,672.45ha、既存Z03地域名を再利用。概要は面積優勢3型の定型記述。16型の積み上げ棒・上位8横棒・面積表、人口/世帯/建物「未接続」、根拠・承認状態を4段構成で表示。Private数値のGitHub公開なし。成果`LIT-ES-M01-LAYOUT-001_v0.1_20261225_PRIVATE.zip`（13,581 bytes、SHA `b32e610e52f5c1563b01aaea7877937b17debf5e9f285e63bdcad85cb65fab28`）をPrivate Library `/LIT_R07_Private/M01_Design/`へ保存。ZIP CRCと6ファイルSHA Manifest PASS、Node JS構文PASS。[図版入り技術報告](../reports/LIT_ES_M01_Layout_v0.1/TECHNICAL_REPORT_JA.html)、[Issue #36](https://github.com/wyan60/LIT/issues/36)。**元Viewerは変更せず、Macプレビュー検収・MapLibre選択連動・人口/世帯/建物・GHポリゴンM01接続・科学的承認はHOLD**。

## LIT-ES M03二地域比較・GH75ポリゴン比較 v0.1（2026-12-25）
研究責任者の6モジュール一括検収方針に沿い、M03を**2対象の横並び比較**として独立Private HTML試作。Z03 32地域のGH50景観16型の面積構成、A05 27変種、GH75同質景観ポリゴン7,264件のEV02既存13診断変種を原本から再利用。Z03分類済面積32/32一致、JS構文・ZIP CRC・内部Manifest SHA検査PASS。元`LIT-ES-MOD-IMP01`実体SHA `0acfa1a3fcadc396852339f0185fdf6089eb34ef5edfcf47b9de6af35e0b40cb`。私的成果`LIT-ES-M03-LAYOUT-001_v0.1_20261225_PRIVATE.zip`1,121,166 bytes、SHA `f39926a6cf32a146993c0d145d502920d8b8419643f5893ec69c41a01fecd38e`をPrivate Library `/LIT_R07_Private/M03_Design/`に保存。[図入りHTML報告](../reports/LIT_ES_M03_Two_Unit_Compare_v0.1/TECHNICAL_REPORT_JA.html)。**元Viewer・A05・係数不変、地図クリック連動・Mac GUI・正式組込・科学的承認はHOLD**。NULL/未適用を0とせず、GH75の表示切替はGH50科学基準の変更とはしない。

## LIT-ES M04 GeoAI 景観構造×ES相関・第1試験（2026-12-25）
研究責任者が「従来の教材にないもの、ぜひトライ」と承認。既存LIT-AEのZ03別`local_diversity`、`local_adjacency`、`local_patch_summary`（大5/中10/細15）を再利用し、7景観特徴と既存GH50 LIT-ESの6診断指標を同じZ03で結合。**7×6=42組**でn>=12のSpearman探索的相関を算定し、階層間は共通Z03標本で比較。AE32地域・ES実有効31地域。**相関は因果・相乗効果の証拠ではなく**、元ES評価式の景観面積依存、共通分母、空間自己相関、小標本、多重比較、科学的未承認を要検証。分類粒度とZ03近隣群の空間集約スケールは異なり、後者は未実装。元Viewer/A05/係数/GISを変更せず、独立Private試作として保存。
成果`LIT-ES-M04-GEOAI-TRIAL-001_v0.1_20261225_PRIVATE.zip`51,272 bytes、SHA256 `3330e09ab97ab58538e02bd86d478591f8426845f45e401728bc46634a1162a3`、Private Library `/LIT_R07_Private/M04_Design/`。内部に原特性・相関CSV、独立HTML、図版入りPrivate技術報告、監査、SHA manifest。ZIP CRC・全原本SHA検証済。[GitHub図版入り説明](../reports/LIT_ES_M04_GeoAI_Trial_v0.1/TECHNICAL_REPORT_JA.html)。Mac GUI一括検収、科学的採否、空間集約、Viewer統合はHOLD。

## LIT-ES M05地域ESバランスシート v0.1（2026-12-25）
研究責任者の6モジュール一括検収方針に従い、M05の**7区分A〜G地域バランスシート**の独立Private HTMLを作成。A景観面積、B土地価値ストック（EC01 2変種）、C年間地代・生産（EC02/PR 12変種）、D炭素ストック（EN01 2変種）、E吸収と人為負荷（EN02〜04 11変種）、F M04探索的関係の位置づけ（因果・相乗効果の未承認明示）、G出典と適用範囲・承認状態。既存GH50/Z03+A05の**27/27変種**を再演算なしで表示。Z03 32地域面積照合32/32 PASS、全域167,245有効セル=1,672.45ha。元全域集計をそのまま使用し、面積・異質単位を加算しない。独立HTML内で全域/32Z03選択、対象を静的HTMLとCSVとして書き出す機能を追加。Node構文PASS、ZIP CRC/Manifest内部8原本SHA PASS。Private成果 `LIT-ES-M05-BALANCE-001_v0.1_20261225_PRIVATE.zip` 47,016bytes、SHA `3eb3f22263376b623fe2ea232064d443e8dd9cc2e91d908449b7c59f52296c44` をPrivate Library `/LIT_R07_Private/M05_Design/` に保存。図版入り[技術報告](../reports/LIT_ES_M05_Balance_Sheet_v0.1/TECHNICAL_REPORT_JA.html)。原Viewer/係数/評価値/GIS変更なし。Mac GUI・共通地図連動・GH75新規評価・科学的承認・Knowledge Core完全系譜はHOLD。

## LIT-ES M06 根拠付きQ&Aオフライン試作 v0.1（2026-12-25）
研究責任者のM01〜M06を一通り作成してからMac一括検収する方針に従い、M06「AIに聞く」の独立Private HTML試作を新規作成。**実際の生成AI/Knowledge Core実時検索ではなく、明示的なルールベースQ&A**で、誤ったAI接続の印象を避ける。授業原票2024 ver2.1のH比較・I解釈・J発展を6テーマに対応。既存M05原評価データから全域+32Z03=33空間単位×A05 27評価変種＝891個の値・欠測・元statusを読取専用で利用。質問・地域・指標選択、元根拠表示、自由入力の限定判定、回答不能時の明示を実装。ID OntologyのA05工程と指標・変種・原典の分離を維持。Node JavaScript構文、出典・承認状態、ZIP CRCと内部8原本SHA一致PASS。Private成果`LIT-ES-M06-QA-001_v0.1_20261225_PRIVATE.zip`47,613 bytes SHA `c54883a9e48c93c6b38ca979daf5ff01a243604668fe84c48a9c98cac2a694fa` をPrivate Library `/LIT_R07_Private/M06_Design/` に保存。[図版入り技術報告](../reports/LIT_ES_M06_Grounded_QA_v0.1/TECHNICAL_REPORT_JA.html)。**M01〜M06の独立試作は揃ったが、共通Viewerへの統合とMac GUI一括検収は未実施**。ライブKnowledge Core/LLM、各値の完全Run系譜、科学的採用・GH75 T2はHOLD。元A05/Viewer/係数/GISは変更していない。

## LIT統合Viewer基本設計 v1.0 凍結（2026-12-25）
研究責任者がM01〜M06基本設計を総括し、**「LIT統合Viewer基本設計 v1.0」設計基準を凍結**すると承認。地図共通GH50 ES16（GH75参考）・全域/Z03/同質ポリゴン、操作順（対象→EC/PR/EN→ストック/フロー/関係性→統合出力）、M01概要・M02 ES構成・M03二地域比較・M04 GeoAI景観構造×ES探索・M05七区分バランスシート・M06根拠付きQ&Aを定義。AE5/10/15はM01では必要な文章参照、M04ではGeoAI説明変数。H-I-J教育シートの構成を再利用。面積共通ストック・指標別分母、数値表右寄せ・列幅制限、NULL/未承認の保全を共通化。既存独立試作・A05・係数・GIS・Viewer変更なし。
**G1設計採用のみ完了**。G2科学的監査、G3統合実装、G4 Mac全6モジュール一括実機検収、G5科学的・正式昇格はHOLD。M04の因果とM06のライブAI/KGもHOLD。新しい仕様変更は別版差分・検証・研究責任者承認が必要。
成果 `LIT-ES-VIEWER-DESIGN-001_v1.0_20261225_PUBLIC.zip` 10,607 bytes、SHA256 `658e83deb90af6a34f3b8b1d8de495c24db01a6c4694ebad64734b2d1ff10773`、Private Library `/LIT_R07_Private/Integrated_Viewer_Design/`へ保存。ZIP CRC・Manifest6ファイル照合PASS。図版入り[HTML報告](../reports/LIT_ES_Integrated_Viewer_Design_v1.0/DESIGN_BASELINE_JA.html)、[仕様MD](../reports/LIT_ES_Integrated_Viewer_Design_v1.0/DESIGN_BASELINE_JA.md)をGitHubに記録。公開GitHubにPrivate評価値・GIS無し。


## G3統合Viewer 第一増分 v0.1（2026-12-25）
設計凍結 v1.0を維持したまま、MOD-IMP01既存Private ViewerとM01〜M06独立Private HTMLを読取専用で同一ローカルパッケージに配置。共通シェルでモジュール切替・地域候補（全域/Z03）・評価群・stock/flowの選択、対応Selectのみの限定同期を試作。旧原本はbyte不変、元A05・GIS・係数・計算Runは無変更。入力8 ZIP CRC、6原本HTML SHA、Node構文、生成ZIP CRC・内部218ファイルmanifest、Private Library再取得byte一致を検査PASS。成果 `LIT-ES-G3-INTEGRATION-001_v0.1_20261225_PRIVATE.zip` 10,022,832 bytes、SHA256 `60fd2691cc6a830cf04c108fd8a59b33d30438d9935427875501e41992853ec6`。保存先 `/LIT_R07_Private/Integrated_Viewer_G3/`。[公開図版入りHTML](../reports/LIT_ES_G3_Integration_First_Increment_v0.1/TECHNICAL_REPORT_JA.html)。**G3第一増分のみ、G3全体は未完了**。MapLibre地図クリック双方向同期、Mac GUI、科学的監査・承認、T2、ライブKGはHOLD。正式Viewerへの昇格なし。

## G3第二増分 v0.2 Z03地図選択ブリッジ（2026-12-25）
第一増分v0.1から非破壊派生。既存地図の`lit:z03Selection`イベントをG3シェルへpostMessageで転送し、共通Z03対象選択と連動。逆方向の地図Z03強調通知、ESM読込完了後の反映を実装。M03比較は対象Aのみ切替。M04の全域探索相関は変更しない。既存独立6HTML・GIS・原単位・A05計算値は不変。Node構文・旧資産byte不変・ZIP CRC・219ファイルManifest SHA・Library再取得SHA一致PASS。成果`LIT-ES-G3-INTEGRATION-001_v0.2_20261225_PRIVATE.zip` 10,131,126 bytes、SHA256`002c949518d2a3a626c6864fc7bae9315b4c1fc6b12a705e0eea4f2397a69332`、Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。[図版入り技術報告](../reports/LIT_ES_G3_Z03_Bridge_v0.2/TECHNICAL_REPORT_JA.html)。**Mac GUIクリック、GH75個別選択・地図常時表示・G3正式統合・科学的承認HOLD**。

### G3 v0.2 Mac GUI限定検収（2026-12-25）
研究責任者がG3第二増分のMac確認結果を「pass」と明示。直前に提示したZ03地図選択・共通欄・対応モジュール同期の確認に対する**利用者申告に基づく限定GUI PASS**として登録する。AIによる独立ブラウザ自動検査や、全6モジュールのG4一括GUI受入を意味しない。既存v0.2 ZIP・計算・GIS・係数は変更しない。**G3統合全体、GH75個別ポリゴン同期、G2科学監査、G4一括検収、G5正式昇格はHOLD**。

## G3第三増分 v0.3 GH75ポリゴン選択→M03比較対象A（2026-12-25）
研究責任者のv0.2 Mac GUI限定PASSから非破壊派生。GH75ポリゴンクリック選択成功時だけIDを同一originの共通G3 Contextへ送り、M03の既存ポリゴン一覧と照合して比較Aだけ更新、Bは維持。元M03独立HTMLと評価値、M01–M06原本、GIS、係数、A05は変更しない。GH50評価既定とGH75参考主題図の区別を保持。新成果 `LIT-ES-G3-INTEGRATION-001_v0.3_20261225_PRIVATE.zip` 10,145,003 bytes、SHA256 `bde2f76e3bf6830eb37a2da6b094d96aafdeb896613694ce4177eadc655221e0`、Private Library `/LIT_R07_Private/Integrated_Viewer_G3/` 保存・再取得byte一致。元v0.2 manifest照合、Node構文、ZIP CRC、221内部ファイルSHA PASS。[図版入り技術報告](../reports/LIT_ES_G3_GH75_Bridge_v0.3/TECHNICAL_REPORT_JA.html)。**Mac GUIでのGH75→M03連動検収、G3全体統合、G2・G4・G5はHOLD**。

## G3第四増分 v0.4 — Z03境界OFF・GH75地図上A/B選択（2026-12-25）
研究責任者のMacスクリーンショット指摘を反映。Z03境界OFF時は選択Z03の青い反転・強調も非表示とし、地域ID・プロフィールは維持。GH75参考ポリゴン比較は地図でA/Bを順に選び、橙・青の二つの独立レイヤで強調。M03に二つのIDを渡す。原本6モジュール・GIS・係数・A05はbyte不変。Node回帰13/13、JS構文、ZIP CRC、223件Manifest SHA、Library再取得bytes一致PASS。成果 `LIT-ES-G3-INTEGRATION-001_v0.4_20261225_PRIVATE.zip` 10,159,730 bytes、SHA256 `43a13320c66d972844c985b67eaa22443ed5bd64d4ab2ec93294a6333e8a14c2`。Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。[図版入りHTML報告](../reports/LIT_ES_G3_Map_Comparison_Fix_v0.4/TECHNICAL_REPORT_JA.html)。**Mac GUIでのZ03 OFF・地図上2対象・M03反映は未検収。G3全体とG2/G4/G5はHOLD**。メニュー配置は暫定。

### G3 v0.4 Mac GUI限定検収（2026-12-25）
研究責任者がG3 v0.4の2修正事項（Z03境界OFF時の選択輪郭・反転非表示、GH75二対象の地図上A/B選択・二色強調・M03へのID反映）について「Pass」と明示。**利用者申告による限定Mac GUI ACCEPT**として記録。AIによる独立ブラウザ試験ではなく、6モジュールのG4一括検収完了も意味しない。既存v0.4 ZIP・GIS・A05・係数・診断評価値は無変更。**G3全体、G2科学監査、G4一括検収、G5正式昇格はHOLD**。

## G3第五増分 v0.5 — モジュール共通条件同期の整備（2026-12-25）
Mac限定受入済みv0.4から非破壊派生。M01/M05/M06は全域/Z03の対象のみ、M02は対象・EC/PR/EN・stock/flow、M03はZ03比較Aまたは既存GH75 A/Bと評価群/概念、M04は全域探索を保持。選択値の全域all/ALL正規化と未対応時の明示、変更時だけイベント発火を実装。旧6モジュールHTML・地図コード・GIS・A05・原単位はbyte不変。既存Viewer Node9ファイルと同期契約Node試験、JS構文・ZIP CRC・227内部ファイルSHA・Private Library回読一致PASS。`LIT-ES-G3-INTEGRATION-001_v0.5_20261225_PRIVATE.zip`（10,175,086 bytes、SHA256 `49596905e733b4693cbe18323f8f1fe2d172577e5bfc29e54e82b086acc40114`）をPrivate Library `/LIT_R07_Private/Integrated_Viewer_G3/`に保存。[公開図版入り報告](../reports/LIT_ES_G3_Module_Sync_v0.5/TECHNICAL_REPORT_JA.html)。**v0.5 Mac GUI・G3全体・G2科学監査・G4一括GUI・G5正式昇格はHOLD**。メニュー配置は暫定。

### G3 v0.5 Mac GUI限定検収（2026-12-25）
研究責任者はG3第五増分v0.5のMac実機確認に「pass」と回答。直前の検収項目（M01・M02・M05・M06のZ03地域同期、M02のEC/PR/ENとstock/flow切替、M03 GH75 A/BおよびZ03境界OFF回帰）を対象とする**利用者申告に基づく限定GUI PASS**として記録。個別試験の独立自動実行を意味しない。既存成果ZIP・A05・GIS・原単位は変更しない。**G3全体統合、G2科学的監査、G4全6モジュール一括検収、G5正式昇格はHOLD**。

## G3第六増分 v0.6 — Z03地域名復活・M05/M06契約確認（2026-12-25）
研究責任者の要請で共通Z03地域選択肢に既存LIT-AE由来32地域名称を復活（例：Z03-1 大庭、Z03-7 打戻、Z03-32 倉見）。選択値1〜32不変。元M01〜M06 HTML/評価値/GIS/係数は無変更。M05 HTML/CSVダウンロードとM06根拠表示の既存コードを静的確認したがブラウザ実行は未検収。v0.5旧227登録ファイルSHA、Node名称試験、出力230登録ファイルManifest SHA、ZIP CRC、Private Library再取得byte一致PASS。成果 `LIT-ES-G3-INTEGRATION-001_v0.6_20261225_PRIVATE.zip` 10,176,976 bytes SHA256 `46e58ff9d60a7c2c3b4935414ebdbc687489156a2577d6d0fb992b26af302555`。Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。[図版入り報告](../reports/LIT_ES_G3_Named_Z03_v0.6/TECHNICAL_REPORT_JA.html)。Mac GUI、G3全体、G2、G4、G5はHOLD。

## G3 M05・M06増分検証 v0.1（2026-12-25）
既存G3 v0.6 Private ZIPを回読し、M05/M06の実JavaScript（M05 HTML/CSV生成・M06根拠回答）をNode VMで実行する**契約試験15/15 PASS**。全域＋32Z03・27変種、CSV 30行（header/area/27変種/M04保留）、HTMLのA〜G区分、NOT_APPROVED、M06根拠ID・回答不能・Z03-7を検査。ブラウザ自動試験は環境制限でlocalhost/file URIが遮断され未実施のため**Mac Chrome GUI未検収**。元Viewer v0.6・A05・GIS・原単位無変更。成果 `LIT-ES-G3-M05M06-AUDIT-001_v0.1_20261225_PUBLIC.zip` 5,025 bytes、SHA256 `3344ef88620450013dc34b14704c35775596f5082e7ef32116a27dba2495a54d`、Private Library `/LIT_R07_Private/G3_Validation/` 保存・再取得一致。[図版入り技術報告](../reports/LIT_ES_G3_M05M06_Audit_v0.1/TECHNICAL_REPORT_JA.html)。M05/M06のMac部分検収、G3全体、G2/G4/G5はHOLD。研究責任者指示によりM04の本格検証は最後。

### G3 v0.6 M05・M06 Mac GUI検収（2026-12-25：訂正版）
研究責任者の**最新の検収結果**は4項目中2 PASS・2未確認。①共通Z03-7 打戻からM05/M06への地域引継ぎPASS、②M05 HTML/CSV保存・再開封、A〜G区分、未承認状態保持PASS。③M06「出典と承認状態」・根拠ID表示は未確認、④M06任意質問の回答保留は未確認。加えて「質問は受け付けてくれない」とのMac操作報告あり。以前の③PASS報告より今回の訂正版を優先し、M06全体のGUI PASSは記録しない。M06原本にはtextarea#questionおよびbutton#askのイベント処理とunknown応答分岐があることをコード確認したが、実Mac入力を再現できていないため原因未確定、UI/操作不具合候補としてOPEN。元ZIP・評価値・GIS・原単位は不変。G3全体、G2/G4/G5はHOLD。

### G3 v0.6 M05/M06 Mac GUI 4/4限定PASS（2026-12-25）
研究責任者からM05/M06の四項目のMac実機確認完了を受領。①Z03-7 打戻の選択伝播PASS、②M05 HTML/CSVファイル保存・再開封・A〜G区分/未承認保持PASS、③M06「出典・科学的承認の状態」説明の表示PASS（ただし数値ごとのCoefficient/Rule/Run完全系譜は未実装）、④自由質問「この地域に宇宙港はありますか」への「根拠が確認できない質問」およびKnowledge Core・出典・Run・空間単位の照合必要という回答保留表示をスクリーンショットで確認PASS。質問入力はReturnで実行可能。**ユーザーMac申告と提供スクリーンショットに基づく限定GUI 4/4 PASS**であり、実LLMやKnowledge Core検索、科学的妥当性、G3全体/G4一括検収を承認しない。v0.6原本・評価値・GIS・係数は変更なし。M04は最後に実施。

### G3 v0.6 M06追加Q&A Mac GUI検収（2026-12-25）
研究責任者は提示スクリーンショットの2問を**PASSとして承認**。①「この地域の面積は」→打戻Z03-7の分類済み面積235.61haとGH50 ES16上位3景観型の面積・構成比を返す（行政総面積とは区別）、②「この地域の駅は」→駅データ未接続のため「根拠が確認できない質問」として回答保留。既存A05/景観面積参照型応答とFail-Closed応答の限定GUI検収PASS。これは回答の外部独立正確性・ライブKnowledge Core検索・自然言語意味理解・数値の完全系譜の科学的承認ではない。M06独立試作・v0.6・原単位・GIS・評価値を変更しない。G3全体・G2・G4・G5はHOLD、M04本格分析は最後。

## G3 5モジュール横断整合性監査 v0.1（2026-12-25）
検収済みG3 v0.6からM01/M02/M03/M05/M06を非破壊照合し**18チェック中17 PASS、1 HOLD**。32Z03×ES16 512面積、32Z03×27評価864件の値・分母・元状態、M05/M06 33空間単位・27変種、全域27変種値に不一致なし。元ZIP 230ファイルManifest SHAとCRC PASS。一方、**M05/M06の全域景観構成が16,724,500m²のうち2,689,600m²だけを計上**（差14,034,900m²）。全域で連番1〜16が使われ実ES16コードと異なることが原因候補。地域別値と計算原単位は不変。**G3はHOLD、v0.7別版で全域の景観構成のみ修正検証が必要**。M04は最後。[図版入り監査報告](../reports/LIT_ES_G3_Five_Module_Audit_v0.1/TECHNICAL_REPORT_JA.html)。成果`LIT-ES-G3-FIVE-MODULE-AUDIT-001_v0.1_20261225_PRIVATE.zip` 7,701 bytes SHA256 `405faec4bcf0c207b30b18330437d9a0a22668bbe2ae05381fe91c184f0cbfff`、Private Library `/LIT_R07_Private/G3_Validation/`へ保存・回読一致。

## G3 v0.7 — M05/M06全域ES16景観構成のコード修正（2026-12-25）
G3五モジュール横断監査の全域面積不一致を解消。旧v0.6全域レコードの連番1〜16を、既存32Z03地域のES16正規コード別集計に置換。全域景観内訳の和は268.96haから1,672.45haとなり全域面積と完全一致（差0）。**M05/M06の全域compのみ変更**、地域別面積・27評価変種・原status・GIS・係数・地図・他4モジュールは原本byte不変。Node構文、旧資産照合、ZIP CRC・Manifest235件SHA、Library再取得byte一致PASS。
成果 `LIT-ES-G3-INTEGRATION-001_v0.7_20261225_PRIVATE.zip` 10,191,740 bytes SHA256 `6b65e26caa6dcba42b7ef63cbf42a1f52a74b2972918ca514a4cec9cf286b4e3`、Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`に保存。[図版入りHTML報告](../reports/LIT_ES_G3_Global_Composition_Fix_v0.7/TECHNICAL_REPORT_JA.html)。**Mac M05全域HTML/CSV・M06全域回答の再検収、G3全体、G2/G4/G5はHOLD**。M04本格分析は最後。

### G3 v0.7 M06 Z03回答連動のMac検収（2026-12-25）
研究責任者の追加スクリーンショットにより、M06プルダウン「Z03-5・葛原」と回答見出し「葛原：面積・景観構成」、回答対象「葛原」、分類済み面積68.59haが一致することを確認。上位景観コード60/11/21の構成も表示。研究責任者は「問題ありません」と判断。**M06の選択地域と回答地域の連動を利用者GUI検収PASS**と記録。前画像の「遠藤004」は選択変更前の回答表示だった可能性があり、現在の画面では不整合を再現しない。これは全域のM05/M06景観内訳の修正とは別の検収項目であり、G3全体・G2科学監査・G4一括GUI・G5正式昇格は引き続きHOLD。

## G3 v0.7 五モジュール最終横断監査 v1.0（2026-12-25）
M01/M02/M03/M05/M06のv0.7実体に対して**18/18技術検査PASS**。Z03×ES16の512面積、Z03×27評価変種の864値・分母・元状態、33空間単位のM05/M06一致、全域27変種一致、全域景観構成16型計1,672.45ha・面積差0。親v0.6と差分照合しM05/M06データ変更が全域compのみであると確認。他モジュール・Z03・27変種・GIS・原単位は不変。Manifest235件SHA/ZIP CRC PASS。既存Mac画面のM05全域表示とM06 Z03-5葛原回答同期は利用者申告に基づき確認。ただし18/18はプログラム技術監査で、G4六モジュール一括GUI承認ではない。成果 `LIT-ES-G3-FIVE-MODULE-CLOSEOUT-001_v1.0_20261225_PRIVATE.zip` 8,940 bytes SHA256 `d5ed05a13ea651acc66b27afcd4e3efd57bae930a4447be776054cccf95ab449` をPrivate Library `/LIT_R07_Private/G3_Validation/`に保存・再取得byte一致。[図版入りHTML報告](../reports/LIT_ES_G3_Five_Module_Closeout_v1.0/TECHNICAL_REPORT_JA.html)。**5モジュール技術監査終了、M04本格分析は最後。G3全体、G2科学的監査、G4、G5 HOLD。**

## M04-A1 既存42相関の診断再現性監査（2026-12-25）
専用工程A1を実行。Private LibraryのM04-GEOAI-TRIAL/DIAGの2原本を直接取得しSHA・ZIP CRC・内部Manifestを検証。既存の7景観特徴×6ES診断系列の42組について保存散布点からSciPyでSpearmanを**独立再計算し42/42報告4桁一致**。42組の延べ**1,022点組のX/Y値**をAE特徴CSVとM04-DIAG JSONへ照合し不一致0。32Z03のうち有効31、n=16〜31。元Viewer・A05・GIS・原単位不変。**上流GIS由来特徴の独立再生成とA05→診断ESの独立再生成、旧Run完全系譜、科学的有意性/因果検証はHOLD**。成果`LIT-ES-M04-A1-001_v1.0_20261225_PRIVATE.zip` 7,938 bytes、SHA256 `28ba52f53ea141ed0f2da1249d649b9e5733b105aa9b59bf62b647b44e7a2249`、Private Library `/LIT_R07_Private/M04_Agent/`保存・再取得照合。新規Python検証コード・42組検算CSV・run JSON・図版入りHTML/MD・SHA manifest保存。[公開図版入り技術報告](../reports/LIT_ES_M04_A1_Reproducibility_v1.0/TECHNICAL_REPORT_JA.html)。**研究責任者A1検収で停止、A2未着手、G2/G3/G4/G5はHOLD**。

## M04-A2 地域面積・ES16景観構成の探索的調整（2026-12-25）
A1の検証結果を研究責任者が了承し次工程へ進行。A2ではAE7景観特徴・ES6診断系列とG3 v0.7の16型地域面積シェアを直接再利用。地域面積対数・構成シェアのPCA2軸（累積説明率49.76%）を用いた**42組の順位残差相関**について計算成立42/42、元Spearman42/42再現。面積＋構成PC調整後、12組で絶対相関が0.2以上減少、5組で0.2以上増加、10組で符号反転。13組で1地域除外感度範囲が0を跨ぐ。**これは純粋な景観構造効果や因果推定ではない**。構成残差、空間自己相関、複数検定、母数n16–31、計算式内の景観面積依存を後続工程で扱う。原GIS・A05・係数・Viewerは無変更。
成果`LIT-ES-M04-A2-001_v1.0_20261225_PRIVATE.zip` 110,401 bytes SHA256 `0f8e15e81ce06eac9ad0208b0afa3daa42a8abbe80a2ca17beb4f42f942fa963`、Private Library `/LIT_R07_Private/M04_Agent/`保存、ZIP CRC・Manifest10メンバーSHA・保存先再取得byte一致PASS。[公開図版入りHTML](../reports/LIT_ES_M04_A2_Area_Composition_v1.0/TECHNICAL_REPORT_JA.html)。**A2研究責任者検収待ちで停止、A3未着手、G2/G3/G4/G5はHOLD**。

## M04地理的解釈候補・第1選定 v0.1（2026-12-25）
研究責任者の「まず興味深い解釈・説明、理屈の解明は継続課題」方針を受け、A1/A2・既存AE特徴CSV/ES診断JSONから3つの説明上対照的な相関をREUSEして再照合。①AE大分類有効型数×EN01炭素密度（rho +0.636、面積＋構成調整後+0.654）、②同×EN03住宅排出密度（-0.586→-0.051）、③AE中分類混在率×PR01森林生産代理（+0.558→+0.123）。各関係に順位整合・不整合の地域例を選定（計18事例）。これは**候補の機械的抽出であり、実地形・土地利用・地図の独立照合未実施、因果・科学的採用はHOLD**。元Viewer・A05・原単位・GIS無変更。Private ZIP `LIT-ES-M04-INTERPRET-001_v0.1_20261225_PRIVATE.zip` 148,022 bytes SHA256 `aa4489bf6c23f931c7c5afa4756131812a66b959471f397504e4c7031c25d65c`、Private Library `/LIT_R07_Private/M04_Agent/`保存・再取得SHA一致、ZIP CRC・Manifest一致。散布図3点と地域候補数値はPrivate内、[図版入り公開技術報告](../reports/LIT_ES_M04_Interpretation_Candidates_v0.1/TECHNICAL_REPORT_JA.html)。次は3関係の地図対照と研究責任者選択。G2/G3/G4/G5 HOLD。

## M04 特別レポート試作 v0.1：施設農業・GH50/GH75・H–I–J（2026-12-25）
研究責任者の「数字の羅列でなく、質の高い問い・根拠に基づきつつ解釈を制限しないレポート」を受け、C12 GH統合技術レポートv1.1とG3 v0.7の32Z03・GH50/GH75 ES16 code160を**非破壊再利用**し、M04分析→M05バランスシート→M06対話の研究用特別レポートを作成。自己完結HTMLに実Z03地図、GH50/GH75地域比較、C12のAE屋根候補構成、H比較・I解釈・J判断・反例・未解決調査を収録。GIS・A05・係数・Viewer変更なし。GH50/75は分類感度条件（時間変化ではない）、C12建物候補は施設用途真値ではないことを明示。成果 `LIT-ES-M04-SPECIAL-001_v0.1_20261225_PRIVATE.zip` 827,100 bytes SHA256 `140b966bdf0444a8d16ff56f8ea0d87c617c9b3c1021b65a42c5eb9dedd184dc`、Private Library `/LIT_R07_Private/M04_Agent/`保存。ZIP CRC・内部9原本SHA・保存先再取得bytes一致PASS。Private本体に個別地域統計・4原図を収録。GitHubには[公開可能な方法論・図版入り技術概要](../reports/LIT_ES_M04_Special_Greenhouse_v0.1/TECHNICAL_REPORT_JA.html)のみ。**研究責任者による解釈・採用の判断待ち。自然立地・経営実現・施設増加の因果・時系列は未検証、G2/G3/G4/G5科学的・正式承認HOLD**。

## M04施設農業特別レポート v0.2 — GeoAIの本質と空間推論の補遺（2026-12-25）
研究責任者の「古典的景観生態指標・相関だけでなく、マルチモーダルAIが大局的に景観の意味・関係・問いを読み、LITで仮説を裏付け、Knowledge Coreに知識を蓄積する」という研究方針を、既存施設農業特別レポートv0.1に**新章として追記**。AIが2015年農業施設分布から集積・分散を観察し、地形・道路・農地の連続性などの説明仮説を提案した例を、直接観察／地理的推論／検証済み事実に分離。M04分析・M05知識レポート・M06 H-I-J対話の循環を図5で明示。「根拠に基づき根拠に閉じない」は未検証の仮説や反例まで考える意味で、数値や因果の断定はしない。**過去の研究資料を共有した会話の文脈は解釈の背景に使われたが、現行のKnowledge CoreをAIがライブ検索したわけではない。** 現行M06はルールベース、仮説・根拠・反例・Run・確信度のKG連動は未実装。まず6モジュール統合Viewerを完成・一括GUI検収し、特別レポートを人間とAIの共同編集による使用例として示す。
旧v0.1はそのまま保全し、旧原図4点・GH50/75地域別CSV・元Run/Validationなどbyte不変のまま新v0.2本文と図5・改訂技術報告を追加。Private ZIP `LIT-ES-M04-SPECIAL-001_v0.2_20261225_PRIVATE.zip` 839,494 bytes、SHA256 `931f273c51ac75aa7e56b46086bdf317cc4cb84654084010976948f59537c380`、Private Library `/LIT_R07_Private/M04_Agent/`に保存・再取得byte一致。ZIP CRC・13ファイルManifest SHA・HTML画像とリンク検証PASS。[公開可能な図版入り補遺技術報告](../reports/LIT_ES_M04_Special_Greenhouse_v0.2/TECHNICAL_REPORT_JA.html)。**研究責任者本文検収待ち／科学的受入・ライブAI/KG実装・G3/G4/G5はHOLD。**

## G3 v0.8：M04解釈ワークベンチと施設農業特別レポート接続（2026-12-25）
G3 v0.7（5モジュール18/18技術検査）を非破壊再利用し、既存42相関を含むM04にA1/A2由来の3関係の選択・解釈候補を追加。施設農業特別レポートv0.2へのPrivate閲覧リンク、共通EC/PR/EN→M04代表診断系列の限定同期を接続。Z03個別相関・概念stock/flowは非対応のまま明示。元M04はM04_CORE_v0.7.htmlとしてbyte不変保存、M01/M02/M03/M05/M06・MapLibre・GIS・A05評価値・原単位・42相関結果を変更しない。RAG/Knowledge Core/LLMライブ接続ではない。
4既存Private ZIP（G3v0.7、M04試算、解釈候補、施設農業特別レポートv0.2）の入力SHA/CRCと親235 Manifestを照合。Node既存回帰13/13 PASS、JS構文、生成ZIP CRC・239ファイルManifest SHA、Private Library保存後再取得SHA一致PASS。新成果 `LIT-ES-G3-INTEGRATION-001_v0.8_20261225_PRIVATE.zip` 10,540,750 bytes SHA256 `57c99ae8c77d8fff40352e247a125da93372e3e235d4881c6a1b8b34ab545d58`、Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`へ正式保存。[公開図版入りHTML技術報告](../reports/LIT_ES_G3_M04_Integration_v0.8/TECHNICAL_REPORT_JA.html)。**G3統合増分の技術検査PASSのみ、研究責任者Mac6モジュール一括GUI（G4）、全体受入、科学的G2/G5はHOLD。メニュー位置は暫定。**

### G3 v0.8 Mac 6モジュール機能検収 4/4 PASS（2026-12-25）
研究責任者がMacでのG3 v0.8の4項目について全てPASSを報告。①M01/M02/M03/M05/M06の従前機能・地域連動・比較・レポート・Q&A維持、②M04の3解釈候補と散布図切替、③M04のEC/PR/EN共通選択→代表系列反映、④M04施設農業特別レポートv0.2の本文・図版閲覧。**研究責任者申告に基づくG4機能範囲の限定GUI ACCEPT（4/4）**であり、AIによる独立ブラウザ自動検査ではない。既存v0.8 ZIP・元GIS・A05・原単位・42相関・各試作を変更しない。**最終メニュー/表レイアウト・列幅/数値右寄せ・全画面サイズ・例外系を含むG4総合検収は別途、科学的G2/G5・正式版昇格はHOLD**。M06のライブRAG/Knowledge Core/LLMは未実装のまま明示する。

## G3 v0.9 — 共通UI・数値表の表示整備（2026-12-25）
G3 v0.8の研究責任者Mac機能検収4/4を維持し、共通シェルのみ非破壊変更。空間対象→評価群→stock/flow→MAP/M01〜M06の操作順序、コンパクトなGH75参考比較、MAPタブ先頭、幅・高さに応じた表示領域を整備。表は表示アダプタで数値セル右寄せ・tabular-nums・列幅上限・長文折返しを適用、**元M01〜M06 HTML・GIS・A05評価値・原単位・42相関・施設農業特別レポート原本はbyte不変**。変更した親v0.8既存ファイルはindex.html、shell.css、shell.jsの3件だけ。地図とモジュールは引き続き切替表示で、同時表示への改築は未実施。
親v0.8 SHA・CRC照合、既存Viewer Node 9テストファイル、同期契約、Z03名称32件、JS構文、出力ZIP CRC・**Manifest243ファイルSHA**、Private Libraryへの保存・再取得SHA一致PASS。成果 `LIT-ES-G3-INTEGRATION-001_v0.9_20261225_PRIVATE.zip` 10,654,191 bytes SHA256 `acd0183eab7521dfbe83aded23921b77bef595e7d597b382326e292779000c5e`、Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。[公開可能な図版入りHTML報告](../reports/LIT_ES_G3_UI_Integration_v0.9/TECHNICAL_REPORT_JA.html)。**Mac実機でのv0.9レイアウト・数値表右寄せ・幅依存・操作回帰は未検収、G4完了・G5正式昇格・科学的G2はHOLD**。ライブRAG/KG/LLMも未実装。

### G3 v0.9 Mac GUI検収PASS（2026-12-25）
研究責任者はG3 v0.9のUI変更について「pass」と報告。共通操作・GH75比較・M01〜M06表示・表の列幅／数値右寄せを対象とする利用者Mac GUIの**限定検収PASS**として記録。ただし独立した全画面サイズ・例外系の自動ブラウザ検査、G4総合検収・科学的G2/G5・正式リリースは未完了。ユーザーはこの後、**最終レイアウトを比較検討する**ことを指示。v0.9原本を保持し、変更候補は別版にする。

## G3 最終レイアウト方針補遺 v1.0（2026-12-25）
研究責任者がLIT-ES統合Viewerの最終表示方針を指定。**上段は左に共通操作・中央に常時表示地図・右に可変長情報を要約するContext**、**地図の下はM01〜M06がクリック時に画面幅全体で操作・結果を表示**。M03だけは地図直下にA/Bを地図上で選択する専用操作バーを出し、A橙・B青の地図強調を維持したまま下段で比較する。他モジュールの操作・結果は地図下の全幅表示。セル情報詳細は展開・折畳とし、長さによって下段が押し下げられない。GH50基準・GH75参考、元評価値・表の数値右寄せ/列幅制限・科学的未承認を維持。[設計補遺MD](../reports/LIT_ES_G3_Final_Layout_Decision_v1.0/LAYOUT_DECISION_JA.md)・[図版入りHTML](../reports/LIT_ES_G3_Final_Layout_Decision_v1.0/LAYOUT_DECISION_JA.html)。**設計の合意のみ。現v0.9の実装と検収済み機能は不変、共通地図常時表示・全幅下段の新実装、Mac一括検収、G2/G5はHOLD**。

## G3最終レイアウト補遺 v1.1（2026-12-25）
研究責任者がv1.0設計補遺を修正：右上のセル情報の**上**にM01〜M06の短縮表示名を3列×2行で配置（概要／ES評価／地域比較／GeoAI分析／レポート／AI対話）、内部M01〜M06 ID不変。**M03をクリックした時だけ中央MapLibre地図パネルのすぐ下・中央列内にA/B地図選択操作**を表示し、A橙・B青の地図強調と比較結果を連動。他モジュール時はA/Bバーを非表示にし、選択したモジュールの操作・結果を地図の下に画面全幅で展開。セル情報は右側で可変長・折畳とし全幅結果領域を押し下げない。v0.9の実装・GIS・A05・原単位・検収済み機能を変更しない。[補遺v1.1 MD](../reports/LIT_ES_G3_Final_Layout_Decision_v1.1/LAYOUT_DECISION_JA.md)・[図版入りHTML](../reports/LIT_ES_G3_Final_Layout_Decision_v1.1/LAYOUT_DECISION_JA.html)。**設計修正のみ、実装・G4 Mac GUI・G5正式昇格はHOLD。**

## G3 最終レイアウト補遺 v1.2：左側共通操作の縦3段（2026-12-25）
研究責任者が左側の操作欄を**①対象地域、②評価指標、③結果区分**の縦3段と指定・了承。②は経済性・生産性・環境性の評価群（個別EC/PR/EN指標はモジュール内）、③はストック・フロー・相互関係。主題図・地図レイヤは3段の下に独立配置。内部IDや計算条件は変更しない。右上の短縮6メニュー3列×2行・その下のセル情報、中央常時地図、M03時だけ地図直下のA/B選択、地図下の全幅モジュール結果はv1.1を継承。現v0.9のコード・GIS・評価値・原単位は不変。[設計補遺MD](../reports/LIT_ES_G3_Final_Layout_Decision_v1.2/LAYOUT_DECISION_JA.md)・[図版入りHTML](../reports/LIT_ES_G3_Final_Layout_Decision_v1.2/LAYOUT_DECISION_JA.html)。**設計合意であり新UIの実機検収・G5科学的/正式昇格はHOLD。**

## G3 最終UI用語・表示項目補遺 v1.3（2026-12-25）
研究責任者の指示：右上2行のメニューは**M04「GeoAI分析」、M05「ESバランス」、M06「AIに聞く」**へ表示名変更（内部ID不変）。「感度分析（抽出条件・研究用）」は見出しを**「感度分析」**に短縮し、内部選択に**「原単位管理」**を追加（初期は原単位DBの根拠・状態の参照導線、編集・承認・再計算は別ゲート）。地図設定の「主題図→ベースマップ」「ベクトルレイヤ→重ねるレイヤ」、その中の「Z03地域境界」「路線価道路図」維持、「ラスタレイヤ」維持。旧「↓ Z03 プロフィール」「↓ A05 評価」はM01/M02と重複するので画面から非表示、内部データは保全。「凡例・景観構成（暫定色）→凡例」、凡例内の面積・％のみ削除、M01/M05の構成数値は維持。科学的未承認・GH75参考の状態を表示から消さない。現v0.9の既存コード・原単位・GIS・A05値不変。[表示補遺MD](../reports/LIT_ES_G3_Final_Layout_Decision_v1.3/UI_LABELS_AND_CONTROLS_JA.md)・[HTML](../reports/LIT_ES_G3_Final_Layout_Decision_v1.3/UI_LABELS_AND_CONTROLS_JA.html)。**設計のみ、実装・G4/G5はHOLD**。

### 最終UI用語補正：景観主題図（2026-12-25）
研究責任者の再確認により、最終UI補遺v1.3の旧「主題図」の表示名を、曖昧な「ベースマップ」ではなく**「景観主題図」**に確定。GH50基本・GH75参考の景観主題図選択を維持し、道路地図・航空写真等の背景地図と区別。凡例の面積・％のみ非表示とし、**M01の景観面積構成およびM05の評価レポートの面積・構成比は維持**する。補遺v1.3の[MD](../reports/LIT_ES_G3_Final_Layout_Decision_v1.3/UI_LABELS_AND_CONTROLS_JA.md)と[HTML](../reports/LIT_ES_G3_Final_Layout_Decision_v1.3/UI_LABELS_AND_CONTROLS_JA.html)を修正。表示仕様のみ、Viewer実装・GIS・評価値は変更なし。

## G3 地図レイヤUI補遺 v1.4（2026-12-25）
研究責任者の判断により、左側「対象地域／評価指標／結果区分」の下に「景観主題図」（GH50基本・GH75参考）、その直下に独立した「Z03地域境界」ON/OFF、さらにその下にプルダウン式「重ねるレイヤ」を配置。ベクトル/ラスタの区別は画面上で統合。「路線価道路図」は常設項目にせず、維持する場合のみ重ねるレイヤ内の初期OFF選択肢とする。既存の路線価演算資産・GIS原本は削除しない。Z03境界OFF時には選択強調も非表示にする仕様を継承。凡例からは面積・％だけ外し、M01/M05の数値は維持。[設計MD](../reports/LIT_ES_G3_Final_Layout_Decision_v1.4/MAP_LAYER_UI_SPEC_JA.md)・[図版入りHTML](../reports/LIT_ES_G3_Final_Layout_Decision_v1.4/MAP_LAYER_UI_SPEC_JA.html)。設計決定のみで、Viewerコード変更・G4実機検収・G5正式昇格は未実施。

## G3統合Viewer v1.0-rc1（2026-12-25、静的PASS／Mac GUI HOLD）
v0.9をbyte保全し、左共通操作3段＋景観主題図・Z03境界ON/OFF・重ねるレイヤ・感度分析/原単位参照・凡例（面積/％除去）、中央常時MapLibre地図、右上3列×2行の短縮M01〜M06＋下のセル情報、M03時だけ中央地図直下A/B選択、全幅モジュール結果領域を独立iframe方式で実装。M04「GeoAI分析」、M05「ESバランス」、M06「AIに聞く」。旧プロフィール/A05ジャンプ非表示。元M01〜M06 HTML、GIS、評価データ、係数・科学的状態はv0.9とバイト一致。既存同期契約/Z03名称32件のNodeテスト、構文、静的DOM、ZIP CRC、**247件Manifest SHA** PASS。Private ZIP `LIT-ES-G3-INTEGRATION-001_v1.0-rc1_20261225_PRIVATE.zip` 10,675,004 bytes、SHA256 `9df3541109bb2c66c97fa9bae9edc58264d37ce77637f7f081ac8c3a1c0d166e`、`/LIT_R07_Private/Integrated_Viewer_G3/`へ新規保存し再取得SHA一致。自動Chromium localhostは管理制限 `ERR_BLOCKED_BY_ADMINISTRATOR` により実施不可。**M03選択/地図操作・MapLibre初期描画・M05/06・画面幅別Mac GUI未検収、G4/G5/G2 HOLD**。[公開HTML報告](../reports/LIT_ES_G3_UI_Integration_v1.0_rc1/TECHNICAL_REPORT_JA.html)。

## G3 v1.0-rc2：Mac初回画面指摘の修正（2026-12-25）
研究責任者がv1.0-rc1のMac画面で、GISラスタ候補の欠落・地図の縮小・左の凡例が長い・右の不要な「分類比較」・上段の過大な高さを確認。非破壊派生**v1.0-rc2**で、r07-extra-select非同期15候補のMutationObserver再同期、MapLibre埋込み後resize＋fitBounds、左凡例の撤去／右セル情報直下に初期折畳、分類比較と共通表示の補足文削除、地図460→345px・セル情報最大375→215pxに圧縮を実装。M01〜M06・GIS原本は親rc1とバイト一致、Z03名称32・同期契約・JS構文・15ラスタ/道路ベクトル台帳・ZIP CRC・**249件Manifest SHA**PASS。Private Libraryに新規保存→再取得SHA一致。ZIP `LIT-ES-G3-INTEGRATION-001_v1.0-rc2_20261225_PRIVATE.zip`（10,582,437 bytes）, SHA256 `6721b6a56db7b8d50f83cb184cf57b95dae12b2d0d942efa3003ab1e1133de10`。**GISドロップダウン、地図拡大、M03 A/B、各モジュールのMac再GUI検収はHOLD、G4/G5/G2もHOLD。** [図版入りHTML報告](../reports/LIT_ES_G3_UI_Integration_v1.0_rc2/TECHNICAL_REPORT_JA.html)。

## G3 v1.0-rc3：案1（3カラム幅配分調整、2026-12-25）
研究責任者が案1を選択。親rc2非破壊で上段3カラム比率を左22→**19%**（min190px）、右27→**24%**（min245px）に絞り、中央地図へ幅を配分。上段余白を縮小し、地図高さ345px・右3×2モジュール・セル情報/折畳凡例・M03の中央地図直下A/B・全幅モジュール出力を維持。研究責任者の明示指示によりES評価選択とM04表示の見かけ上の不一致は本工程の修正対象外。変更した実行ファイルはCSSとindexの版表示のみ。GIS・元M01〜M06・原単位・計算値・JSブリッジは親rc2とSHA一致。ZIP CRC、Manifest**252エントリSHA**、Private Library新規保存→再取得ZIP SHA一致PASS。Private成果 `LIT-ES-G3-INTEGRATION-001_v1.0-rc3_20261225_PRIVATE.zip`（10,680,505 bytes）、SHA256 `ad9b041e68559368494960cccbc9b91ecca9bdd6f7219e4b83d39f062381d267`。**Mac GUI未検収、G4/G5/G2 HOLD**。[図版入り報告](../reports/LIT_ES_G3_UI_Integration_v1.0_rc3/TECHNICAL_REPORT_JA.html)。

## G3 v1.0-rc4：案1の幅反映修正（2026-12-25）
研究責任者のMac画像ではrc3版名なのに幅がrc2のまま。親HTMLの固定 `shell.css` リンクによるブラウザキャッシュを原因候補とし、rc4でCSS URLを版識別子付きに変更、3カラムを左19・中央57・右24のfr比率／左右最小190/245pxで明示。**原因は未確定**。GIS・元M01〜M06・評価値・原単位不変。ZIP CRC・**253 Manifest SHA** PASS、Private Library新規保存→再取得ZIP SHA一致。`LIT-ES-G3-INTEGRATION-001_v1.0-rc4_20261225_PRIVATE.zip` 10,681,052 bytes SHA256 `9c574ce2fb5d0c7de627747efccb5865091e6d180136ef0a33eeaed378be751b`。**Mac GUI/G4/G2/G5 HOLD。** [図版入り技術報告](../reports/LIT_ES_G3_UI_Integration_v1.0_rc4/TECHNICAL_REPORT_JA.html)。

## G3 v1.0-rc6 正方形地図・共通操作折畳（2026-12-25）
研究責任者の追加指定により、親rc5の共通操作3段（対象地域／評価指標／結果区分）初期折畳を維持し、中央の地図枠を固定345pxから**縦横1:1正方形**（CSS aspect-ratio 1/1）へ変更。MapLibre iframeのリサイズをResizeObserverで連動。正方形優先のため中央列が広いと上段が高くなる。M03地図下A/B、右3列×2行メニュー・セル/折畳凡例・下段全幅結果は保持。親rc5のGIS・元M01〜M06・評価データ保全。JS構文・Z03名称32・同期契約・ZIP CRC・**258件Manifest SHA**PASS。Private Library `/LIT_R07_Private/Integrated_Viewer_G3/LIT-ES-G3-INTEGRATION-001_v1.0-rc6_20261225_PRIVATE.zip` (10,591,580 bytes) SHA256 `7ffb32b67d9829e231257b63ef73517901192cbed0685d386d9443259b639a7f` 保存再取得済み。**Mac GUI/G4/G2/G5 HOLD。** [図版入りHTML技術報告](../reports/LIT_ES_G3_UI_Integration_v1.0_rc6/TECHNICAL_REPORT_JA.html)。

## G3 v1.0-rc7：スクロール常時メニュー・地図高さ80％（2026-12-25）
研究責任者がrc6 Mac画像を検収し、下段スクロール時のM01〜M06メニュー消失・地図の縦占有を指摘。rc6を非破壊保管して**v1.0-rc7**で、上段右の3列×2行メニューが画面外へ出た時に上端固定のコンパクト6メニューを表示・同じswitchModuleで選択同期する処理を追加。戻ると非表示。地図横幅は維持し高さをrc6の80%（CSS横:縦=5:4）に短縮し、既存ResizeObserverでMapLibre再サイズ。元M01〜M06、GIS、ES評価値、原単位は変更なし。JS構文・静的DOM/CSS、ZIP CRC、**Manifest259ファイルSHA** PASS。Private Library保存→再取得ZIP SHA一致PASS。ZIP `LIT-ES-G3-INTEGRATION-001_v1.0-rc7_20261225_PRIVATE.zip`（10,688,400 bytes）SHA256 `47e7ff065def6fb8bece736cc6a2f9af8585f55bca07bbb0f64c74f0e26d702d`。**Macスクロール実機・地図再描画・G4/G2/G5はHOLD。** [図版入りHTML報告](../reports/LIT_ES_G3_UI_Integration_v1.0_rc7/TECHNICAL_REPORT_JA.html)。

### G3 v1.0-rc7 ビジュアル統合検収完了（2026-12-25、研究責任者確認）
研究責任者はMac実機スクリーンショットで、共通操作の折畳、中央MapLibre地図の5:4表示、右上6メニューとセル情報・折畳凡例、下段全幅モジュール表示、スクロール時の固定メニューからのM02「ES評価」表示を確認し、**「これでビジュアル統合は終わったとしてよい」**と明示。したがって**G3視覚レイアウト統合を限定GUI検収PASSとして凍結し、v1.0-rc7をビジュアル基準版**とする。親ZIP・元GIS・係数・評価値は不変。**「全地域へ戻る」ボタンの復活**は研究責任者承認済みの次回UI改善TODO：共通操作・対象地域の直下に配置し、全域に戻してZ03選択/強調を解除、他の評価指標・主題図レイヤ設定は保持する。**M01〜M06の全機能・M03 A/B比較・総合G4・科学的G2・正式G5は未検収/HOLD**。既存の視覚検収を機能全体のPASSと混同しない。

### G3 v1.0-rc7 モジュール機能・M03比較の研究責任者受入PASS（2026-12-25）
研究責任者は、ビジュアル統合PASSに続き、**「各モジュールの機能検収、M03比較：これでpassとしてよい」**と明示した。これを**G3統合ViewerのM01〜M06機能・M03 A/B比較に対する研究責任者受入PASS**として確定。rc7は**G3ビジュアル＋モジュール機能受入の凍結基準版**。本発言による承認を新たな個別Mac操作・自動ブラウザテストと混同しない。G2科学的承認/原単位・GH75正式承認、G4独立の総合ブラウザ回帰、G5正式リリースは別ゲートで未完了/HOLD。次回UI改善TODO「全地域へ戻る」復活は維持。[受入記録MD](../reports/LIT_ES_G3_Acceptance_v1.0_rc7/ACCEPTANCE_RECORD_JA.md)・[図版入りHTML](../reports/LIT_ES_G3_Acceptance_v1.0_rc7/ACCEPTANCE_RECORD_JA.html)。既存ZIP/GIS/計算/係数は無変更。

## G2-00 科学的検証・判断来歴フレームワーク v0.1 草案（2026-12-25）
G3 v1.0-rc7の機能・視覚の研究責任者受入と区別し、**科学的成果物の信頼性を用途別・根拠付きで検証する新工程G2-00**を開始。G2-A（AE景観区分）、G2-B（ES評価・原単位・地域比較）、G2-C（共通検証規程・判断来歴・Knowledge Core/KG接続）の3領域。R01–R08（常識/物理・内部整合・近隣空間・類似事例・暦年・独立照合・矛盾感度・利用目的）を候補とし、対象ごとに適用ルールを事前登録。原典の独立性、候補の採否理由、反例、限定承認、不確実性、再検証条件をDecision Recordで保存。全件の一律詳細監査は避けT0–T3段階化。AE C11/C12、ES M02森林炭素、M03地域比較、M04探索相関から数件を試行候補とする。国連SEEA Biophysical Modelling、Olofsson et al. (2014)、IPBESの方法論を初期参照とし、LITの完全準拠は未主張。**今回は規程草案作成まで、G2科学的承認・新しい係数採用・KG実装はHOLD。研究責任者の次ゲートを待つ。** [草案MD](../reports/LIT_G2_Scientific_Validation_Framework_v0.1_20261225/G2_FRAMEWORK_DRAFT_JA.md)・[図版入りHTML](../reports/LIT_G2_Scientific_Validation_Framework_v0.1_20261225/G2_FRAMEWORK_DRAFT_JA.html)。

## G2-01 科学的検証規程・AE/ES固有判定契約 v0.2（2026-12-25）
G2-00規程草案を引き継ぎ、**共通ルールR01–R08を横断の手順規程、AE01–AE04とES01–ES06を個別科学的評価の契約**として分離。検証前のPlan凍結、独立証拠の識別、対象の主張・用途・地域/年次、結果に影響する矛盾、Decision Recordによる採否と再検証の来歴、T0–T3の段階的作業負荷を定義。機械可読JSON Schemaと**未承認**サンプル計画、AE/ESチェックマトリクス、図版入りHTML/MD/SVGを新規GitHub保存し、6点回読・スキーマ例示構造検査・HTML図版参照PASS。**規程は研究責任者承認待ち**、G2-02個別パイロット・科学的採否・KG/SQLite・原単位・G3 Viewer改変は未着手/HOLD。資産ID LIT-G2-VALIDATION-001、版v0.2。[規程MD](../reports/LIT_G2_Scientific_Validation_Protocol_v0.2_20261225/G2_VALIDATION_PROTOCOL_JA_v0.2.md)・[図版入りHTML](../reports/LIT_G2_Scientific_Validation_Protocol_v0.2_20261225/G2_VALIDATION_PROTOCOL_JA_v0.2.html)・[JSON記録スキーマ](../reports/LIT_G2_Scientific_Validation_Protocol_v0.2_20261225/G2_RECORD_SCHEMA_v0.2.json)。

## G2-02 初回4事例パイロット v0.1（2026-12-25）
研究責任者の「進めましょう」に基づき、G2-01規程の**試行T0–T1（既存証拠棚卸し）**を実施。AEの谷戸/景観境界、M02森林炭素原単位、M03地域比較、M04相関の4例。既存M04-A1/A2/G3五モジュール監査Private ZIPを直接取得し、SHA256・CRC・内部Manifest SHA（7+10+8件）を確認。A1保存42行PASS、A2の42行中10符号反転・12件相関絶対差≧0.2、G3既往18/18整合を照合。**4例の科学的判定は全てHOLD**（AE独立判読標本、森林炭素原単位原典と地域適用、M03の指定A/B感度、M04独立性・交絡等が未検証）。技術PASSを科学PASSに読み替えない。人間工数・AI時間は未計測、削減率主張なし。私有のケース別証拠/判定CSV・JSON、コード、図版入り報告、6ファイルManifestを含むZIP `LIT-G2-PILOT-001_v0.1_20261225_PRIVATE.zip`（13,668 bytes、SHA256 `b5edc5e21a72dec0b8d920a06276b5982bfa644cde5682df382d947451854df9`）をPrivate Library `/LIT_R07_Private/G2_Validation/`に新規保存し再取得SHA一致。**G2-02は研究責任者の次ゲートで停止。係数・GIS・Knowledge Core・Viewer変更なし。** [図版入り公開HTML](../reports/LIT_G2_02_Evidence_Triage_v0.1_20261225/TECHNICAL_REPORT_JA.html)、[公開MD](../reports/LIT_G2_02_Evidence_Triage_v0.1_20261225/TECHNICAL_REPORT_JA.md)。

## G2-03 独立性監査・AE7-1判断来歴とEN01共通原単位（2026-12-25）
G2-02継続の研究責任者進行指示により、AE7-1谷戸候補のC12 5d/5e原GitHub記録・24格子台帳と、ES-M02-A04実コード・RUN_MANIFEST・Private環境性報告・G3 rc7 EN01定義を**直接取得・確認**。AE7-1の候補24＝安定16/条件依存4/候補外4、gridID式と一意性24/24一致。5e著者の原分類・名称維持と修正0という**判断の来歴は確認**。台帳review_statusは24件not_inspected、F01の3格子Viewer確認は別記録にあり個別正解と扱わない。2015 H27と2017 AE/S2の時点差、独立参照・精度評価はHOLD。ES EN01の旧/新炭素ストック差は約0.0112%だが、A04実コードで**K14旧EN01 value_idsに基づく森林/水田原単位を新配分にも使用**しており、2系列一致を独立科学検証と扱わない。baseline実体/一次原典・外部観測は未検証。非公開総量とDecision Recordは別版Private ZIP `LIT-G2-PILOT-001_v0.2_20261225_PRIVATE.zip`（8,422 bytes、SHA256 `a328d7aa3f0ff22f0edad4f5a634204065de68eb3720aa3c76ae3e5c6dcb444f`）に保存・再取得SHA、ZIP CRC、Manifest6件PASS。**AE・ES科学承認はHOLD、G2-03研究責任者検収ゲートで停止**。原係数・GIS・Viewer・KG不変。[公開図版入り報告](../reports/LIT_G2_03_Evidence_Dependence_v0.2_20261225/TECHNICAL_REPORT_JA.html)。

### G2-03 EN01用途別判定補遺（2026-12-25）
研究責任者はK14の29,085.99 t-CとA04の29,089.26 t-Cの差3.27 t-C（旧値比0.011242526%）を、**現行用途での計算・空間集計の再現性および共通原単位下の配分安定性に対する十分な検証証拠**として採用。従来の一括SCIENCE_HOLDを検証軸で分解し、**計算・空間集計整合PASS／共通原単位での再現性PASS**、**原単位の地域適用・外的な真値妥当性は別ゲート未検証**、**概略ES評価への利用は条件付き許容可能**とする。0.01124%は真値誤差でなく2推定系列間の相対差。同一原単位への依存は開示し、独立実測とは主張しない。旧判断票や原本は上書きせず、[判定補遺HTML](../reports/LIT_G2_03_EN01_Purpose_Scoped_Decision_v0.1_20261225/DECISION_ADDENDUM_JA.html)と[MD](../reports/LIT_G2_03_EN01_Purpose_Scoped_Decision_v0.1_20261225/DECISION_ADDENDUM_JA.md)を保存。係数・GIS・Viewer変更なし。

## G2 用途前提型科学的判断2事例・研究責任者承認（2026-12-25）
研究責任者は「この２点、２事例、このように結論をつけましょう」と決定。**AE7-1斜面林／谷底草地の境界曖昧さは、斜面林固有の生態的価値を直接評価しない現行LIT-ESの用途では受容し、景観分類原本を維持する。** 全域精度の独立証明やEN01森林面積感度の定量保証ではない。**EN01森林・水田炭素ストックではK14 29,085.99 t-CとA04 29,089.26 t-Cの差3.27 t-C（0.011242526%）を、共通原単位下の空間集計・計算整合PASSの証拠と認め、林班を持たない郊外残存樹林へのNID森林系原単位の適用を現行の地域概略ES用途に限って採用する。** 0.01124%は真値誤差ではなく2系列間差。原単位の地域・時間・管理差、炭素プール、森林区分・真値、精密認定は別論点として残す。K14/A04のEN01比較とEN02の2012/2024NID年版比較を混同しない。これにより**G2-DR-AE71-001 / G2-DR-EN01-001 2用途判断を確定**、G2全体科学PASSではない。既往G2-02/03 HOLD記録は原本の時点での状態として保全し、後続の研究者判断で用途別受入を追加。G3・GIS・係数DB・Knowledge Core原本は未変更。[図版入り判断記録](../reports/LIT_G2_Two_Purpose_Scoped_Decisions_v1.0_20261225/DECISION_RECORD_JA.html)・[MD](../reports/LIT_G2_Two_Purpose_Scoped_Decisions_v1.0_20261225/DECISION_RECORD_JA.md)・[JSON](../reports/LIT_G2_Two_Purpose_Scoped_Decisions_v1.0_20261225/DECISIONS.json)。

## Tier0 A05上流27/27原本照合（2026-12-27追補）
Issue #53 の旧時点26/27・C11原本未アクセスを、原本直接取得とSHA256独立照合により最新 **27/27 BYTE_VERIFIED、NOT_ACCESSED 0、MISMATCH 0** へ更新。対象 `C11_Landscape_5_10_15_2017_10m.tif` は Drive `C11_C12_Research_Archive_完全版/05_C11_Classification/AE6/AE6ab/data/` に保存済み、75,119 bytes、SHA256 `cb3862f6185029ca2c4c16852103bdcd3a2257d45beb416734462297489597f8`。旧Issueの時点状態を上書きせず追補記録 [GitHub MD](../LIT-KC/Design_16/TIER0_A05_C11_SOURCE_BYTE_VERIFICATION_ADDENDUM_20261227.md)、[図版HTML](https://drive.google.com/file/d/1MOf797YUVdsz73NPf0cqEawFi71QKhgF/view)、[閲覧PDF](https://drive.google.com/file/d/1YH4yQFeBOZPhFLwYO7fyY-Ddr5o2XISJ/view)を保存、Driveメタデータと実体SHA一致。**上流入力同一性と旧A05 392,877行・36系列のValue/Rule/Run行単位認証は別**。ROW_VERIFIED / shadow mode はHOLD。既存SQLite・A05・Viewer・原単位DB無変更。

## Tier1 PR01旧行認証事前設計（2026-12-27）
旧A05 `PR01_Forest2024` 数値2,622行を先行対象とするValue/Rule/Evaluation Run歴史的実行証拠の検査R0〜R6を設計。T4新規診断Runの旧行への後付けは禁止。原本再取得・旧行の実証は未実施、36/36 `ROW_VERIFIED` HOLD、shadow NO-GO、既存DB/Viewer不変。[検収Issue #54](https://github.com/wyan60/LIT/issues/54)・[設計MD](../LIT-KC/Design_16/LIT_KC_TIER1_A05_PR01_ROW_ATTESTATION_PREFLIGHT_20261227.md)・[図版HTML](../LIT-KC/Design_16/LIT_KC_TIER1_A05_PR01_ROW_ATTESTATION_PREFLIGHT_20261227.html)・[PDF](https://drive.google.com/file/d/1q1dUYCx8sJdKobeyvz-k-dVQ73WbkBPo/view)。次は研究責任者承認後に旧A05原本R0/R1読取監査。

## Tier1 PR01旧行実体監査 R0–R6（2026-12-27）
Issue #54の委任指示に基づきA05原本ZIPをPrivate Libraryから取得し、既存SHA・CRC・SQLite整合を再検査：R0 PASS。PR01 `values_long` 14,551行（数値2,622、NULL 11,929）、既存複合主キー重複0：R1 PASS。元NULLは `NOT_APPLICABLE` 11,928、`NO_CELLS` 1（元statusを確認、独立原因認証はHOLD）。Value/Rule/歴史的Evaluation Runを旧行へ一意結合する証拠は今工程で不十分、R2–R4 HOLD、ROW_VERIFIED 0/14,551。T4新規Runの旧行遡及割当なし。正式SQLite/Viewer/原単位DBは無変更、shadow NO-GO。公開[MD](../LIT-KC/Design_16/Tier1_PR01_R0R6_v0.1/TECHNICAL_REPORT_JA.md)、[HTML](../LIT-KC/Design_16/Tier1_PR01_R0R6_v0.1/TECHNICAL_REPORT_JA.html)、[Drive PDF](https://drive.google.com/file/d/1HbimGBUqXF1GRIpKVCnlQZipsoRtGTx-/view)、[Private ZIP](https://drive.google.com/file/d/1c72Jxm0grZC314HTDDvVm0y6R6pBT4ok/view)。検収[Issue #54](https://github.com/wyan60/LIT/issues/54)。追加A03原本の歴史的Value/Rule証拠探索は研究責任者ゲートで停止。

## Tier1 A03→A05 PR01旧2,622行数値照合（2026-12-27）
A03原本ZIP 1,293,173 bytes、SHA `9bd84d53cdfe3933786039c64d23716878029594df2106abfd9b98250aaf3f4f` をPrivate Libraryから読取取得。CRC・RUN_MANIFEST内部32/32 SHA・コード/設定宣言SHA一致、A05 INPUT_MANIFESTのA03 ZIP SHA一致。A03原本3系列CSVとA05原本SQLiteのPR01 2,622数値行を既存キーで結合し、金額・対象面積・適用面積・A05 sourceが全2,622一致、欠落0。**ROW_TRACE_CANDIDATE=2,622 / ROW_VERIFIED=0**。A03設定に単一Value IDと2024年・機能コードの段階証拠あり、歴史的行別Run/Rule認証はHOLD。旧NULL 11,929行の原因独立証明は別途HOLD、shadow NO-GO。[公開MD](../LIT-KC/Design_16/Tier1_A03_A05_PR01_v0.1/TECHNICAL_REPORT_JA.md)、[図版入りHTML](../LIT-KC/Design_16/Tier1_A03_A05_PR01_v0.1/TECHNICAL_REPORT_JA.html)、[PDF](https://drive.google.com/file/d/1yJZd9USMVayVNoy2msmpS5FdjMIj3BnK/view)、[Private ZIP](https://drive.google.com/file/d/1wTOvxGxWgQYT2nXYgJ73KR2TIc7_Rd9g/view)。旧DB/Viewer/原単位DBは無変更。研究責任者ゲートで停止。

## Tier1 PR01 A02 Value・Rule参照の原本確認（2026-12-27）
A02原本baseline_snapshot.csv（13,996 bytes、SHA256 `e830b5b8f327fd62bf990e4ed9bf1c19b1c759323de40be869b94cd5ddc95462`）とA03の宣言SHAが完全一致。PR01のValue ID `VAL-11808141b5e4b03e3991803205efee8cf9da0b230a29bcdd652c4a4107ad1843` は元レコードで単独特定され、Rule参照 `RULE-PR-TIMBER-KANAGAWA-V01`、0.1059322033898305 JPY/m²/year、神奈川県、2024年、status `candidate`。A03コード・設定の宣言SHA一致、対象面積1,598,879.877789447m²×元係数＝A03保存総額169,372.86840989903円/年。これは元ValueとRule ID参照、計算内部一致の検証で、Rule定義の独立実体や歴史的行別Runレシート認証ではない。旧2,622行はROW_TRACE_CANDIDATE、ROW_VERIFIED 0、shadow NO-GO。原本変更なし。[図版HTML](../LIT-KC/Design_16/Tier1_PR01_ValueRule_v0.1/TECHNICAL_REPORT_JA.html)、[PDF](https://drive.google.com/file/d/1_gQRPBtat2fBfIr98pwcQdgi2mrjhqi0/view)、[ZIP](https://drive.google.com/file/d/1o-QW_9FDvaY5iOqcyGlRu2JXPVMEpWeV/view)。研究責任者ゲートで停止。

## Tier1 PR01 ES-K12 Rule定義保存・A03 Run証拠限定監査（2026-12-27）
Private Library `ES-K12.zip` を取得し、内部 `COEFFICIENT_AUDIT_MATRIX.json` の `RULE-PR-TIMBER-KANAGAWA-V01`（版1、candidate）の保存済み定義を確認。県の木材生産額1.0億円/年÷森林面積94,400ha×単位換算＝0.1059322033898305 JPY/m²/year。元観測2件の系譜と値は保存記録として確認。ES-K12監査時の `lit_coefficient_registry_v02.sqlite` SHAは記録されているがMac SQLite自体の実体取得・直接SHA照合は未実施。A03 `RUN_MANIFEST` 4記録はscript/exit/logを含むがrun_id、actor、時刻・行別レシートを欠くため歴史的行認証HOLD。旧A05 2,622数値行は`ROW_TRACE_CANDIDATE`、`ROW_VERIFIED=0`、shadow NO-GO。旧DB/Viewer不変。[公開報告](../LIT-KC/Design_16/Tier1_PR01_RuleRun_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT-KC/Design_16/Tier1_PR01_RuleRun_v0.1/TECHNICAL_REPORT_JA.html)・[PDF](https://drive.google.com/file/d/1p70bR_LuWe2Jfm2M2hVitFLS8cT5EKdN/view)・[証拠ZIP](https://drive.google.com/file/d/1V2KX1Up_lD-x7gDspt0JF7y_nH2KO44d/view)。研究責任者ゲートで停止。

## Tier1 PR01 元係数SQLiteの接続先探索・歴史的Run証拠の限定監査（2026-12-27）
ES-K12の `DATABASE_CHECKSUMS.json` にMac固有の `lit_coefficient_registry_v02.sqlite` の保存先と当時SHA `a0dc51193d8f7eef765ca186dd25304c9d323a7882ed0f2120e56bfcea291db5`・integrity記録あり。今回Private Libraryルート1,530件、Drive、GitHubで現物を探索したが直接取得できず `NOT_ACCESSED`（不存在とは判定しない）。A03 `RUN_MANIFEST.json` の4件はscript/exit/logの工程記録で、行別run_id/actor/時刻/receiptは存在しない。既存2,622行の `ROW_TRACE_CANDIDATE` は維持、`ROW_VERIFIED=0`、shadow NO-GO。新規Runからの証拠必須化は提案であり研究責任者未承認。 [公開MD](../LIT-KC/Design_16/Tier1_PR01_SourceAccess_v0.1/PUBLIC_TECHNICAL_REPORT_JA.md)・[図表入りHTML](../LIT-KC/Design_16/Tier1_PR01_SourceAccess_v0.1/PUBLIC_TECHNICAL_REPORT_JA.html)・[Drive PDF](https://drive.google.com/file/d/1NPtEaJSq332UqtiuprJ7ZkT0sIuqNRy9/view)・[非公開証拠ZIP](https://drive.google.com/file/d/17jZqotCKdMQiMcjwT_N0EWh7nOj7rESO/view)。原本改変なし。研究責任者ゲートで停止。

## Future Run/Row Receipt v0.1（2026-12-27、研究責任者ゲート）
旧A05 PR01の2,622行 `ROW_TRACE_CANDIDATE`・`ROW_VERIFIED=0` を固定し、将来の新規計算でだけ実行前コード・設定・入力SHAとValue/Rule/Formula版を封印し、実行時Run/Rowレシートと出力実体SHAを接続、再取得検収する契約を設計。DM02 IC05/07/08/09とG01–G10を再利用する薄い追加契約。欠落・不一致・旧Run偽装・NULLゼロ化・重複キーを拒否する**合成fixture18/18 PASS**。実エンジンRun・実成果と行別署名の認証は未実施・HOLD、shadow NO-GO。旧SQLite/原単位DB/Viewerは無変更。[GitHub HTML](../LIT-KC/Design_16/Future_Run_Receipt_v0.1/TECHNICAL_REPORT_JA.html)・[PDF](https://drive.google.com/file/d/1zVosrwP-W8L_HOP0HiAYfWc6yfId8hi2/view)・[コードZIP](https://drive.google.com/file/d/12mxoHVIw-OSZX6jQaLlePKqpVxPoNK9Y/view)・[Issue #55](https://github.com/wyan60/LIT/issues/55)。次工程はPR01の新規限定診断Runの実レシート発行検証、研究責任者承認後に開始。

## PR01新規実データRunレシート検収（2026-12-27）
新資産 LIT-KC-PR01-REAL-RUN-001、Run RUN-NEW-PR01-GH50-16-20261227-01。既存A02 GH50 IDラスタとA03 PR01派生対象面積ラスタを使ったGH50 ID16の非本番下流計算を実施。34セル（数値15、NULL19）、対象1,500m2、評価額158.89830508474574 JPY/year。実行前Request実ファイルSHA封印、出力・行レシートの実体SHAと原本ラスタを独立検証34/34 PASS、16負試験PASS。A03同GH50集計値と一致。これはA03上流GIS全再計算でなく、A03保存派生ラスタからの新規下流実行。旧A05のROW_VERIFIED 0/2622は不変。外部署名/実行環境認証HOLD、正式科学承認HOLD、shadow NO-GO。正式原単位DB・Viewer・旧A05変更なし。[公開HTML](../LIT-KC/Design_17/PR01_New_Run_v0.1/TECHNICAL_REPORT_JA.html)、[PDF](https://drive.google.com/file/d/12Hfmif3eg67d3s7DEnVeN6NNWczvQC_p/view)、[非公開実Run証拠ZIP](https://drive.google.com/file/d/1JFs5i5yfF9O_zkOzUwGOEJlK5lx5UOZT/view)、[Issue#55](https://github.com/wyan60/LIT/issues/55)。研究責任者の工程終了検収で停止。

## K1K2 Agent初期統合設計 v0.1／意味論補遺v0.1.1（2026-12-27）
既存A02 indicator snapshotとES Master Catalogの12件の値が一致（ファイルのバイトSHAは異なる）。Tier0の36系列（A05 27、A07/A08 9）の既存キーを再利用し、13構造検査PASS。19概念候補・11関係候補・36行モデル対応表・8判断HOLDの設計草案を作成。Programは2026-12-23の既往研究者判断で広義の活動/イベント/事業/サービス/オンライン情報を含む。元研究本文は未確認、意味定義の新規承認ではない。Design03監査スクリプトのkc_variable/kc_formula/kc_formula_io/kc_formula_applicability/kc_external_key_bridge名称を回収、詳細DDLは未照合。旧A05のValue/Rule/Run 108欄HOLD、G2モデル科学承認HOLD、K3/K4実装未着手。A02/A03/正式SQLite/Viewer無変更。[公開図版HTML](../LIT-KC/K1K2_Integration/Agent_v0.1/TECHNICAL_REPORT_JA.html)、[意味論補遺](../LIT-KC/K1K2_Integration/Agent_v0.1/SEMANTIC_CONTEXT_ADDENDUM_v0.1.1.md)、[PDF](https://drive.google.com/file/d/1B7GWJKA6KKD2nImXod1vJTSvqoMi025D/view)、[非公開成果ZIP](https://drive.google.com/file/d/1fn2ne6wivT9D3uikbzYKhHouZ_Gm87f5/view)、[Issue#56](https://github.com/wyan60/LIT/issues/56)。研究責任者の意味論・指標モデル検収を待ち停止。

## K2 36系列の出力単位・分母実体監査 v0.1（2026-12-27）
既存A05/A07/A08のPrivate ZIP原本を直接取得し実体SHA/CRC照合。A05原本SQLiteのmetrics/values_longから27系列すべてのunit/denominator/aggregationを確認（27/27一致）。A07 PR05/06の2系列はconditional_JPY_year、A08のEN03/EN04の6系列は出力列を確認。計35/36で結果単位の**保存表記の存在**を確認。残るPR03_NonfacilityResidualは対象ZIPに最終出力列が確認できずHOLD。A05のEC01/EC02 5系列は「仮定」単位をそのまま維持し、正式貨幣値に承認しない。EN04 primary MJ/year / electric kWh/year / A08 ElectricCO2 t-CO2/yearの区別を確認。観測年/評価年/適用空間は一律推定せず未解決のまま。旧A05 Value/Rule/Run 108件HOLD、科学的採否HOLD、DB・Viewer無変更。15機械検査PASS。 [図版入りHTML](../LIT-KC/K1K2_Integration/K2_Source_Units_v0.1/TECHNICAL_REPORT_JA.html)、[系列別証拠CSV](../LIT-KC/K1K2_Integration/K2_Source_Units_v0.1/K2_36_SOURCE_EVIDENCE_MATRIX.csv)、[PDF](https://drive.google.com/file/d/17dX5hXIUmMcXZcLFWeNtyQXXFIxGlOrJ/view)、[Drive ZIP](https://drive.google.com/file/d/12dQc0HZLiDl1Yf-mY8TDP2Ez2LsLOWLO/view)。研究責任者ゲート停止。

## K2 時空間モデル契約の原本監査 v0.1（2026-12-27）
A02/A03/PR03訂正版/A05/A07/A08 Private ZIP6原本を読取照合、SHA/CRC PASS。36系列・12指標の時点と空間の証拠表作成、構造試験15/15 PASS。PR01 2024シナリオ対H27土地利用、PR02 2015/2024混合年次、EN02 NID年版、EN03 2015世帯対2023係数、EN04 FY2015電力係数の区別を記録。A05に結果空間Z03/GH50/GH75あり、観測単位と適用単位は別。旧36系列の個別正式評価年はRun証拠未認証でUNRESOLVED、旧行Value/Rule/RunはHOLD、A04原本未直接照合。PR03残差最終出力HOLD、科学的採用HOLD、ESにPPP非導入。既存DB・Viewer無変更。[HTML](../LIT-KC/K1K2_Integration/K2_Temporal_Spatial_v0.1/TECHNICAL_REPORT_JA.html)、[CSV](../LIT-KC/K1K2_Integration/K2_Temporal_Spatial_v0.1/K2_36_TEMPORAL_SPATIAL_EVIDENCE.csv)、[PDF](https://drive.google.com/file/d/1lq1HAPclvJjl1-z2udOLCCYv57XOHrJH/view)、[証拠ZIP](https://drive.google.com/file/d/1OOr9F0y2ci-q7A23Jucq2gJrnMFDW3vu/view)。研究責任者検収ゲートで停止。

## K2 Formula O/C/R 実コード照合 v0.1（2026-12-27）
A02/A03/PR03訂正版/A05/A07/A08の6原本ZIPから実コードを直接読取。36系列の観測→Formula/係数→出力結果のコード経路を証拠区分別に整理、16/16構造検査PASS。EC 5系列はA02/A05原本実コード、PR 8系列はA03/A05、PR03訂正1系列、A07 PR05/06 2系列、A08 EN03 2系列・EN04 4系列について実行演算箇所を照合。A05 EN01/EN02/EN04の10系列とK14系3系列は**取り込み経路のみで上流の計算式を直接検証できていない**。PR03_NonfacilityResidualは未出力HOLD。Design03 7提案表のメモリ内SQLite適用PASS、正式DBには適用しない。旧A05 Value/Rule/Run行認証・G2科学的採否・K3/K4はHOLD。現行ESにPPPは組み込まない。[HTML](../LIT-KC/K1K2_Integration/K2_Formula_OCR_v0.1/TECHNICAL_REPORT_JA.html)、[36系列CSV](../LIT-KC/K1K2_Integration/K2_Formula_OCR_v0.1/K2_36_FORMULA_OCR_CROSSWALK.csv)、[PDF](https://drive.google.com/file/d/1h_FvmshG3oNu-maTSfTzeM-Q9PJiITsG/view)、[検証ZIP](https://drive.google.com/file/d/1H2OBmpB5S1mNQWeGFjpTpay2uETN0f_-/view)。研究責任者検収ゲートで停止。

## K2 A04環境性上流Formula実体監査 v0.1（2026-12-27）
前工程のA04未直接照合を解消。Private Libraryで原本 `ES-M02-A04_PRIVATE_environment_v0.1.zip` 5,730,880 bytes、SHA `ba6e5dba33ed738dac4b3df0470d5c83e26aad32d71c021c04d3592aeca03e65` を直接取得、ZIP CRC 39件PASS。A02 baseline Value原本とA04 `INPUT_MANIFEST`のコード・設定・入力SHA一致。A04元スクリプトでEN01森林水田面積×炭素候補原単位、EN02森林面積×2012教材/2024 NID年間吸収係数、EN04建物ITEM011延床×用途・規模別K18u候補の部分計算を確認。元14バンド10m診断ラスタ167245有効セルでEN01/EN02三つの式の全セル算術PASS、元summary14バンド整合。A04→A05の10環境系列×14551行＝**145510/145510値・NULL照合PASS、差0**。A04元Z03 31／A05 Z03 32の空1区域NULL、EN04全燃料CO2全NULL保持。20/20構造検査PASS。既存K14再利用と新規診断は別系列であり、この検査は旧Run認証・原単位の独立科学精度認証ではない。K18u独立元原典/正式DB、G2科学承認、歴史的Value/Rule/Run行証拠はHOLD。ESにPPP非導入、正式SQLite・原単位DB・Viewer無変更。[技術HTML](../LIT-KC/K1K2_Integration/K2_A04_Upstream_v0.1/TECHNICAL_REPORT_JA.html)、[10系列CSV](../LIT-KC/K1K2_Integration/K2_A04_Upstream_v0.1/A04_A05_TEN_SERIES_RECONCILIATION.csv)、[元図版2点付き非公開3ページPDF](https://drive.google.com/file/d/19-XvQxQe5I7MeDnrR_zg7-jTcDS7cdWM/view)、[非公開完全HTML](https://drive.google.com/file/d/123e6rZw6FPK9UCAWp75IxpJnRAX35DYa/view)、[成果ZIP](https://drive.google.com/file/d/1muj-N0uOh1Hjmd8PybEKTfzL8IFF9tAd/view)。研究責任者ゲート停止。

## K1/K2 Agent統合検収 v0.2 委任準備（2026-12-27）
既存K1/K2初期統合・36系列単位・時空間・O/C/R Formula・A04上流直接検証（10系列145,510行照合PASS）を入力として、旧成果を再処理せず統合Model Matrix・K1現行ES限定意味契約・検収パッケージを作成するAgent実行規程v0.2を別版登録。**HANDOFF_READY／EXECUTION_NOT_STARTED**。研究責任者の既決方針に従い現行ESにはPlace–Program–People非導入、将来FEW Nexusへ保留。36系列・12指標を維持し、旧Value/Rule/Run 108欄HOLD、PR03残差結果HOLD、G2採否HOLD、K3/K4・正式DB・Viewer・shadow NO-GO。 [実行指示](../LIT-KC/K1K2_Integration/K1K2_AGENT_HANDOFF_v0.2_20261227.md)・[Issue #56](https://github.com/wyan60/LIT/issues/56)。この登録はAgent起動・統合検収PASSを意味しない。

## K1/K2 統合検収候補v0.2実体作成・保存（2026-12-27）
前工程のAgent指示`K1K2_AGENT_HANDOFF_v0.2_20261227.md`に基づき、既存K1K2統合・K2単位・時空間・Formula・A04上流の5成果ZIPの実体SHAとZIP CRCを確認して再利用。36評価系列（A05 27、A07/A08 9）・12指標の統合Model Matrixと現行ES限定K1 Concept/Relation Reviewを新規作成。単位表記35/36、PR03_NonfacilityResidual未出力HOLD、旧評価年全36件UNRESOLVED、Value/Rule/Run 108欄HOLDを保持。追加A04直接監査の10系列は既往145,510行照合PASSを最新根拠として参照し、旧監査のA04未照合状態は時点情報として別列に残す（**今回145,510行GIS再計算はしていない**）。今回の構造・保護テスト18/18 PASS、確定単位表記衝突0。現行ESにPPP導入せず将来Nexusへ保留。K3/K4・正式DB・原単位DB・Viewer・旧結果変更なし、shadow NO-GO。研究責任者によるK1意味論・K2評価モデル採否およびG2科学判断HOLD。[GitHub HTML](https://github.com/wyan60/LIT/blob/main/LIT-KC/K1K2_Integration/Consolidation_v0.2/TECHNICAL_REPORT_JA.html)、[36行CSV](https://github.com/wyan60/LIT/blob/main/LIT-KC/K1K2_Integration/Consolidation_v0.2/K2_36_SERIES_INTEGRATED_MATRIX.csv)、[Drive PDF](https://drive.google.com/file/d/1bG4ahqKAsEoALvHWzdj6nxkY9WaPgB3L/view)、[成果ZIP](https://drive.google.com/file/d/1RBfh6Rla4DzKtME2qEETKdWo2rj49vFv/view)、[Issue #56](https://github.com/wyan60/LIT/issues/56)。Drive ZIP再取得SHA一致、CRC21/21、内部manifest19/19 PASS。Asset LIT-KC-K1K2-CONSOLIDATION-002、Run RUN-K1K2-CONSOLIDATION-002-20261227。**研究責任者ゲート停止。**

## K1/K2研究責任者検収整理・K3-P0事前ゲート（2026-12-27）
Agent監査でK1/K2統合v0.2から19概念（現行ES候補16/PPP将来Nexus保留3）、11関係（現行ES候補10/将来保留1）とK3全12指標の目的変数候補・独立検証要件を整理。新規構造・保護テスト16/16 PASS。旧36系列、Value/Rule/Run 108欄HOLD、PR03残差HOLD、旧個別評価年UNRESOLVEDを維持。K3-P0候補はG2-04 NDVIを中間目的変数とする景観別モデルの原データ検証準備のみ。EN01炭素密度とEC01地価の関数推定は独立観測値未確認のためNO_FIT。現行ESにPPP非導入、K3科学モデルの推定・採用なし、K4・DB・Viewer・shadow NO-GO。[GitHub報告](https://github.com/wyan60/LIT/blob/main/LIT-KC/K1K2_Integration/Review_K3P0_v0.1/TECHNICAL_REPORT_JA.html)・[K3全指標](https://github.com/wyan60/LIT/blob/main/LIT-KC/K1K2_Integration/Review_K3P0_v0.1/K3_12_INDICATOR_PREFLIGHT.csv)・[PDF](https://drive.google.com/file/d/1aYQZ01H6EYZNYKUO7L4QyCXCqPFOeOxT/view)・[ZIP](https://drive.google.com/file/d/1X3I-q6xcxQdLfKq8DRiLy3AbxrdPvIvt/view)・[Issue#57](https://github.com/wyan60/LIT/issues/57)。研究責任者ゲート停止。

## K3-P0 G2-04 NDVI・AE-PCA集計原本適合性監査（2026-12-27）
既存Private LibraryにあるG2-04原CSV 4種（S06景観別OLS15行、AE×NDVI階級集計65行、H27×AE×NDVIクロス集計1024行、PC1–15相関240行）を直接取得、ファイルSHAと構造確認。S06有効セル167,245、階級集計167,210、H27クロス167,114。セル集計条件の一致は未確認、同一観測母集団と断定しない。既存S06のin-sample R²は0.220–0.491、外部精度ではない。CSVは集計出力であり安定10mセルID/座標・fold/block・独立検証サンプルは含まない。検証16項目中10 PASS／6 HOLD。**今工程は回帰再推定なし、K3モデル推定NOT_STARTED、空間交差検証HOLD、G2科学採否HOLD、K4/DB/Viewer変更なし、shadow NO-GO**。[GitHub報告](https://github.com/wyan60/LIT/blob/main/LIT-KC/K3P0/G204_DataFitness_v0.1/TECHNICAL_REPORT_JA.html)・[PDF](https://drive.google.com/file/d/1ch63IyaSQSeo9JglV6kYp5T90y2a0EEU/view)・[成果ZIP](https://drive.google.com/file/d/1ke_rRPu4QV-jZN2uimgtIsh22VX4K0VR/view)。研究責任者ゲート停止。

## K3-P0 G2-04 2017 GEEセル入力所在・固定格子の限定監査（2026-12-27）
S06/S03/S01保存GEEコードとwyan60/noteの既存C10 GEE Asset台帳、LIT-P1-08バックアップ格子仕様を直接照合。S06の3 Image Asset `LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01`、`C10_Fujisawa_AE2017_PCA15_LocalFit`、`C10_Fujisawa_S2_2017_L1C_Median10B`（`projects/japan-landscape/assets/`接頭辞）を特定。S06はAE Fine15・PC2/5/10・S2 NDVI (B8/B4) の共通マスク。EPSG:32654、10m、431×402、UTM左上座標354260/3919300、0始まり`grid_id=row*431+col`。歴史的S06 167245対S03 167210差35はS03がPC1–15全バンドのマスクを用いることと整合し得るが**原因未検証**。H27クロス167114差131はPhase1 H27有効数167114と一致するが同様に仮説。正式G2-04 ZIP23件CRC PASS、セル原本画像は同梱なし。GEEライブ読取ツールなし、各GEE画像実体・マスク・row/colの現物検査はNOT_ACCESSED、空間CV/独立科学妥当性HOLD。新規`GEE_CELL_SAMPLE_PREFLIGHT_v0.1.js`を`EXPORT_CELL_CSV=false`で保存、未実行。回帰・原単位DB/Knowledge Core/Viewer変更なし、本番shadow NO-GO。[公開HTML](https://github.com/wyan60/LIT/blob/main/LIT-KC/K3P0/CellLocator_v0.1/TECHNICAL_REPORT_JA.html)・[読取専用QAスクリプト](https://github.com/wyan60/LIT/blob/main/LIT-KC/K3P0/CellLocator_v0.1/GEE_CELL_SAMPLE_PREFLIGHT_v0.1.js)・[PDF](https://drive.google.com/file/d/1hR0BkqagY93U5bc9AkQFOdi6t19qmpMW/view)・[ZIP](https://drive.google.com/file/d/1QE1HAp_SgjceYCvlVEp7MuNWluhlUqG4/view)。Drive再取得ZIP SHA256 `381021c611e1c8b092c3b0eeb393e21c8dc342a8210e56ef7759f99cfa5ea24d`一致、CRC10件・内部SHA9件PASS。研究責任者GEE実機検収ゲート停止。

## K3-P0 GEE実機QA Agent依頼 v0.1（2026-12-27）
G2-04 S06の3 GEE Image（AE Fine15／AE PC1–15／2017 S2 B8・B4）を実機で読取検収するAgent指示を別版登録。スクリプト原本`GEE_CELL_SAMPLE_PREFLIGHT_v0.1.js`を再利用し、PC2/5/10とPC1–15の有効マスク差35セル、H27交差差131セル、EPSG:32654・431×402のgrid_id実体を検査する。**CSV Export初期false**、検収後に研究責任者ゲートで停止。GEE実機へアクセスできなければ`NOT_ACCESSED`、旧A05/DB/Viewer・K3推定は変更禁止。`HANDOFF_READY／LIVE_GEE_EXECUTION_NOT_STARTED`。[指示書](https://github.com/wyan60/LIT/blob/main/LIT-KC/K3P0/K3P0_GEE_LIVE_AGENT_HANDOFF_v0.1_20261227.md)・[Issue #58](https://github.com/wyan60/LIT/issues/58)。

## K3-P0 GEE空間整合性検収（2026-12-27）
資産 `LIT-KC-K3P0-CLOSEOUT-001`：G2-04 S03/S06の35セル差は経緯度/UTM ROI差を固定格子・共通マスクで再現、S04の131セル差はH27土地利用有効マスクおよび元コードの0/65535/-9999条件で再現、S06共通マスク167245セルの非NULL格子ID一意性をGEE Consoleで検収。**証拠レベルは研究責任者のGEE実機Console転記**であり、Agent独立実行ログ・歴史的Row/Run・科学的精度ではない。[GitHub公開報告](../LIT-KC/K3P0/Closeout_v1.0/TECHNICAL_REPORT_JA.md)、[Drive正式成果ZIP](https://drive.google.com/file/d/1DXwBWwAgtjKMqdSpWUO0wGbB6BcnDNKb/view)、[PDF](https://drive.google.com/file/d/1HOhC3dbrJCK267T2sQMUlv62KBa2ZJn8/view)。ZIP 112776 bytes SHA256 `1eed92f972d41077bb47c0acc38bcd24d6b0470c6791b5c32971b0957a7fd1b9`。ASSET/LOCATION/AUDIT登録。K3回帰・空間CV・Formula正式採用、DB/Viewer/shadowは研究責任者ゲートHOLD。

## K3-01 設計・合成技術検査（2026-12-27）
新資産 `LIT-KC-K3-01-PREFLIGHT-001` v0.1。K3-P0（35 ROI差・131 H27マスク差・167245格子ID）の既往証拠をREUSEし、10mセルの15項目研究データ契約、100/250/500m空間ブロックCV候補、16/16の**合成格子構造試験PASS**を実施。GEE独立認証接続なし・全件セルExport未承認につき実データ抽出・fold実割当・CVモデルfit **NOT_STARTED/HOLD**。科学的採用・正式DB/Viewer/shadowはNO-GO。[技術報告](../LIT-KC/K3_01/Execution_v0.1/TECHNICAL_REPORT_JA.md)・[Drive PDF](https://drive.google.com/file/d/1QtTnjJskhMy3SbaQNvpONSQgwEDbXfD3/view)・[完全ZIP](https://drive.google.com/file/d/1Qf69dH8mM3jLgxA2ZhnLUSlCR8hjOBA7/view) (35964 bytes, SHA256 `14ac52190a4f32e062b022150dcef29679c56e6fc7ff52afbbcefd6264a4ad4f`)。研究責任者ゲート停止。

## K3-01 限定GEE実CSV監査（2026-12-27）
`LIT-KC-K3-01-EXPORT-AUDIT-001`：ユーザー提出の実CSV（641178 bytes、SHA256 `b4f9c13ed6766c9e06a89cd3bfb0923dd7521a0d0e19260fb8dc53a1893d81c1`）は1444行19列、grid/座標・欠損・値域技術PASS。ただし固有格子ID1440件で同一行4組の重複を検出。原本CSVは不変、1440件派生を非公開Driveへ保存。現実のGEE Taskログと標本代表性・空間CV・科学採用はHOLD。[監査MD](../LIT-KC/K3_01/Export_Audit_v0.1/TECHNICAL_AUDIT_JA.md)、[Private監査ZIP](https://drive.google.com/file/d/1V_ylyRm8Eo4Gxbq6KFu6zWj4RTAn30A1/view)（SHA `7cadb93307d4ab9c94ef113541600df5c1d8b08269fbe41b96f2231e6b032357`）。

## K3-02 1,440セル空間分布・CV事前監査（2026-12-27）
資産 `LIT-KC-K3-02-SPATIAL-AUDIT-001`。K3-01の重複除外Private 1440セルから、景観15区分および100/250/500m空間ブロックの5fold割当可能性を監査。100m 968占有ブロック（単独617）、250m 280（単独14）、500m 72（単独0）。3案とも全foldに15景観が出現。**250mは比較中心候補**、100m/500m感度試験。100m bufferは抽出サンプル点のみの感度で空間独立性や全母集団の代表性は未検証。CV fit/係数・科学的採用/正式DB・Viewer・shadow NO-GO。[公開報告](../LIT-KC/K3_02/Spatial_Audit_v0.1/TECHNICAL_REPORT_JA.md)、[図版PDF](https://drive.google.com/file/d/18m3FtLSu1xZgpUdrxJZ2NBZ0a6vnvEWj/view)、[Private ZIP](https://drive.google.com/file/d/1xl5fjR3FmrP7Y4uhCy8QkYw5jVupkxKx/view) SHA256 `ca14f0152e49155138e4c0d4c2ed8d64fbca548cbff485e4afc30e733aa95203`。研究責任者ゲート停止。

## K3-03 空間CV距離分離検収（2026-12-27）
資産 `LIT-KC-K3-03-INDEPENDENCE-001`：K3-02私有1,440セルの決定論的5foldにおいて100/250/500m block分割の未緩衝最近接距離は最小14.14m、100m以内に他fold学習セルを持つ検証点は各1067/582/295。**ブロック分割単独では空間独立ではない**。100m Chebyshev buffer適用で最短距離110m、学習15景観区分維持（250mなら各fold958–988件）。250mは中心の比較候補。空間自己相関・母集団代表性・CVモデル精度は未検証、K3推定/K4/Viewer/ShadowはHOLD。[公開監査MD](../LIT-KC/K3_03/Independence_v0.1/TECHNICAL_REPORT_JA.md)、[図版PDF](https://drive.google.com/file/d/1J7kQymeO8hdkUMQIfC2vCde5Iq07CokG/view)、[Private SHA ZIP](https://drive.google.com/file/d/1mdDlEQOw99dgVvj-wv8vprdOh9tRHpwA/view) SHA256 `017a2d23d841ec21f1cdd7d9b761b2ac364771017080ca956ae9b80e466fb26c`。研究責任者判断ゲート停止。

## K3-04 1,440セル空間自己相関・母集団代表性の研究ゲート（2026-12-27）
資産 `LIT-KC-K3-04-AUTOCORR-001`。限定GEE抽出1440固有セルの8近傍Moran I：NDVI 0.3335、PC2 0.4002、PC5 0.3572、PC10 0.1884、499置換p=0.002。NDVI標本半分散は100–150m帯でも全域分散の0.657倍、100m Bufferで独立したとは科学的に認定不可。250m blockの150m Bufferは各fold学習736–776件、250m Bufferは352–389件に減少。**母集団167245の景観15型度数/NDVI/PC分布は未取得、代表性HOLD**。GEE全件集計の読取専用JS準備、未実行。モデルfit/正式Formula/KC/原単位DB/Viewer/shadowはNO-GO。[公開MD](../LIT-KC/K3_04/Autocorrelation_v0.1/TECHNICAL_REPORT_JA.md)、[3頁PDF](https://drive.google.com/file/d/1BgxcmuVLyETjmCH5VwfaRMwBF6IfoaIv/view)、[成果ZIP](https://drive.google.com/file/d/1wwFN642AXjQnIx-BnknGB5TkDF803LzV/view) (801754 bytes, SHA256 `7ab2986ffdc998e556d959dc20b5627527c9e266ae6278f5c8a8f2ee81923858`)。研究責任者ゲート停止。

## K3-04B B1 既存C11代表ABCの探索的地域別自己相関（2026-12-28）
資産 `LIT-KC-K3-04B-B1-001`。C11手描き既存3代表地区GeoJSON（A西部台地・B北東部台地・C南部谷戸）を元頂点再構成で利用し、K3-01 Private 1440固有セルのA187/B111/C112/ABC外1030セルを地域別に比較。PC5の8近傍Moran's IはA=.175、B=.053（p=.244）、C=.531（p=.002）、地区間の近傍距離・標本密度を統制しておらず**科学的な地区間差の確定ではない**。境界内側100mの標本はA134/B69/C77に減少。意図的なABC代表地区で全域代表性は未確認。GeoJSON原典Git blobは `26fe35678a7910066ad43b0f8d2955cb192bd0b1`、解析で座標再構成したファイルは同一バイトとは主張しない。[GitHub技術報告](../LIT-KC/K3_04B/B1_ABC_Exploratory_v0.1/TECHNICAL_REPORT_JA.md)、[Drive PDF](https://drive.google.com/file/d/1oG1ANVTGoyu4SmwEmtiZrTHLdfTKR0lJ/view)、[Private ZIP](https://drive.google.com/file/d/1UVgKRaRMnRWbm0GZEzFqpon8hILyLQxQ/view)、ZIP SHA `c8a52771760aba3deeccfa47b1fc32a685287e0048a895e4a51e7afa9abdda43`。B2境界感度統計と客観的区分B3は別研究ゲート。K3モデル・正式KC/Viewer/shadow NO-GO。

## K3-04B B2 ABC代表地区の境界感度（2026-12-28）
新資産 `LIT-KC-K3-04B-B2-001`：既存C11 ABC代表地区の原境界と内側50/100mを比較し、K3-01限定1440セルでNDVI/PC2/PC5/PC10の8近傍Moran Iを再計算。PC5はC南部谷戸0.531→0.492→0.499、B北東部台地0.053→−0.012→−0.013、A西部台地0.175→0.215→0.166。CとBの探索的差は維持、ただし地区間正式差・地形因果はHOLD。内側100m時の標本はA134/B69/C77。原境界・DB・Viewerは無変更。[GitHub監査](../LIT-KC/K3_04B/B2_Boundary_Sensitivity_v0.1/TECHNICAL_REPORT_JA.md)、[Drive PDF](https://drive.google.com/file/d/1M8joVJIdrvYkxBY0Q_aN1H8uLJWJwUL7/view)、[Private ZIP](https://drive.google.com/file/d/1OyhNnslNBBzUQXQPZ497_gF5JSoHRW5n/view)（443988 bytes, SHA256 `3041b5074f74277122a410b3e795c942162479501b6a15680cc4e22632fa25b7`）。研究責任者ゲート停止、B3客観的全域地形区分は未着手。

## K3-05 NDVI–AE-PCA–C11地形の多尺度相関：実行準備（2026-12-28）
資産 `LIT-KC-K3-05-PREFLIGHT-001`。研究責任者がABC探索の結論を受け新規B3分類を保留し、既存C11地形32変数アセットと2017年NDVI・PC2/5/10を10m共通格子で直接相関検証する方針を承認。全域・NDVI0.4–0.6条件の2水準、44組（PCA/NDVI×地形11）+6組（NDVI/PC相互）=100行Pearson集計を行うGEE v0.2を用意。**JavaScript構文PASS・実GEE実行未済・相関数値HOLD**。個別セルのExportなし。[GitHub実行コード](../LIT-KC/K3_05/K3_05_GEE_NDVI_AEPCA_TERRAIN_CORR_v0.2.js)、[実行記録](../LIT-KC/K3_05/K3_05_EXECUTION_PROTOCOL_v0.1_20261228.md)、[Drive JS v0.2](https://drive.google.com/file/d/1qdT337NEUHNUXBhuTuytVrjEI3NZ2avV/view)。科学的Formulaの採用・旧KC/原単位DB/Viewer改変はHOLD。

## K3-05 NDVI–AE-PCA–C11地形の100行実測相関（2026-12-28）
資産 `LIT-KC-K3-05-CORRELATION-001`。GEEユーザー実行の原CSV100行を監査し、全15変数共通有効セル166042（S06起点167245より1203減）、NDVI0.4–0.6限定38671。PC5 × ElevationSD150m rは全域−0.229、限定−0.548、PC5 × Relief50mは−0.210/−0.541。NDVI–PC5も+0.203/−0.302で条件付け依存。地形との線形相関は探索的に確認されたが、空間自己相関・選択効果・共線性があり因果や独立予測改善を示さない。[GitHub技術報告](../LIT-KC/K3_05/Correlation_v0.1/TECHNICAL_REPORT_JA.md)、[4頁PDF](https://drive.google.com/file/d/1L16tSg1Hia2tOOkRZ9uFO6N-JmGkk6Cg/view)、[HTML](https://drive.google.com/file/d/1Mgo9dkpmMgKE3gX3UPcBNoDuC185evZA/view)、[完全ZIP](https://drive.google.com/file/d/1G8JOwSk-LKRKpQLRdq39kbWgTC-961Ca/view)（SHA256 `849f6f37636ee281c199d74e16c5bbe42923e5af7910b748fd5716119b32aa14`）。探索的検収PASS、景観別原単位・KC・Viewer採用HOLD。研究責任者判断ゲートで停止。

## K3-05 既存Pearson CSVからの最小偏相関（2026-12-28）
資産 `LIT-KC-K3-05-PARTIAL-001`。**GEE追加実行なし**。既存100行実測相関CSVだけからPC2/PC5とC11起伏3変数の偏相関24組を算出。NDVI＋他方PCを調整したPC5–ElevationSD150mは全域−0.343、NDVI0.4–0.6では−0.453、PC5–Relief50mは−0.337/−0.430。探索的補完関係を支持するが因果・予測精度・係数採用はHOLD。[GitHub追補](../LIT-KC/K3_05/Correlation_v0.1/PARTIAL_CORRELATION_ADDENDUM_20261228.md)、[1頁PDF](https://drive.google.com/file/d/1zrOxFf9ivcHJFH5skWV1HKFNW8JMXbut/view)、[完全ZIP](https://drive.google.com/file/d/1lIjaXjL_oKdMKLPTW37Cn1seKs1SMBhB/view) SHA256 `f61d33234d8b4761ffa704cc287505161e515b8736355cab0b154dd4fd486b74`。研究責任者判断ゲート停止。

## K3-05 最終景観解釈と炭素評価不変の確認（2026-12-28）
資産 `LIT-KC-K3-05-INTERPRETATION-001`。GEE RGB（R=PC2低地、G=PC5台地、B=PC10谷戸・まとまった残存緑地）の研究責任者による視覚的対応、NDVI・PCA・C11地形のPearson/偏相関を統合。PC10と単純起伏量の全域線形相関が弱くても、**周囲より低い地形的位置と谷戸に沿う緑の連続性の複合景観**を表している可能性は保持する（科学的検証済み機構ではない）。**NDVIによる炭素評価の式・係数・EN01・正式KC・Viewerは一切変更しない。** [GitHub研究報告](../LIT-KC/K3_05/Final_Interpretation_v1.0/TECHNICAL_INTERPRETATION_JA.md)、[GEE画像2点含む4頁PDF](https://drive.google.com/file/d/1UHW5PQJd-AtY29h6ddI6e92IgjxEFGHk/view)、[自己完結HTML](https://drive.google.com/file/d/1k4Lkc9wRXXrbRh8zkwGzzpoH-HfNnYzC/view)、[完全ZIP](https://drive.google.com/file/d/1d7ca31dW_Lb03vrFpXU-HcxMPqm2LKoO/view) SHA256 `f4882e6657c2656fe11091a039c206fc872808662c75580a7d63462931e2fe6e`。K3-05解釈研究を区切り、未承認の科学的Formulaやモデルfitに自動移行しない。

## Phase3-C0 既存Viewer GUI統合検収（2026-12-28）
K3-05解釈を最終保存後、採用計画の次工程Cへ移行。旧R07-P3 Node4件/機械146項目PASS、G3 v1.0-rc3 DOM/CSS/ZIP SHA PASSを原報告から回読。**いずれも現在のrc3 Mac GUI PASSではない。** [C0証拠・未検収マトリクス](../LIT-KC/C_Viewer_GUI_Audit/C0_EXISTING_EVIDENCE_AND_GATE_v0.1_20261228.md)、[Issue #61](https://github.com/wyan60/LIT/issues/61)。C1 GUI実機検査未実施、M04結果不一致・正式リリース等HOLD。K3-05の景観解釈はNDVI炭素評価に一切影響させない。

## K3-05最終報告の表分析図版追補 v1.1（2026-12-28）
資産 `LIT-KC-K3-05-INTERPRETATION-EXCEL-FIGURES-001`。研究責任者の指示によりExcelで閲覧できるGEE実測相関100行CSVと偏相関24行CSVを、相関マトリクス、PC5/PC10地形比較、偏相関、および数値一覧として**既存4頁の末尾に3頁追加した7頁報告**へ編入。別のネイティブxlsxは今回未確認で、CSV値からの図化として記録。v1.0原本は保持。**NDVI炭素評価・EN01・正式KC・Viewerは変更しない。** [追加図版報告](../LIT-KC/K3_05/Final_Interpretation_v1.1/EXCEL_TABLE_FIGURES_ADDENDUM_20261228.md)、[7頁PDF](https://drive.google.com/file/d/1zvDIj_f-UUwQWnNa-A7XDdbtgi1-inI0/view)、[図版HTML](https://drive.google.com/file/d/1nOvjRP6xoYHOsNA2pUO03mvAoa6l3Ims/view)、[CRC/SHA検収済みZIP](https://drive.google.com/file/d/1fJ77iJ477NBq8P2IO1xGF8yqB7K-zTox/view) SHA256 `83bc96310d579e2b02dc99fcfb11edb8ccfa679c10d55cce545dbcd465d15917`。

## Phase3-C1 既存G3 Viewer rc7 Private原本・GUI証拠監査（2026-12-28）
資産 `LIT-KC-C1-VIEWER-RC7-AUDIT-001`。C0で参照したrc3は古い候補。Master Catalog後続には**rc7の研究責任者ビジュアル＋M01〜M06機能受入記録**あり、現行基準をrc7に訂正。Library実原本rc7 SHA256 `47e7ff065def6fb8bece736cc6a2f9af8585f55bca07bbb0f64c74f0e26d702d`＝Catalog登録値。親rc6 SHAも一致。rc7 Manifest259/259 SHA・size一致、ZIP CRC PASS、JS/MJS40/40構文PASS。親との差分はUI3ファイル＋報告＋Manifest、追加図1点。**今回新たなMac GUI再現は未実行**。残件「全地域へ戻る」TODO、M04表示不一致HOLD、G2/G4/G5正式科学・運用HOLD。[C1監査MD](../LIT-KC/C_Viewer_GUI_Audit/C1_RC7_READONLY_ACCEPTANCE_v0.1_20261228.md)、[PDF](https://drive.google.com/file/d/17Gucmb0RTRLyiTAlIhBWPoyHVlgTsHzX/view)、[ZIP](https://drive.google.com/file/d/13xpqds6BPopSHMYDwnghz0JOxgqWWSX1/view)。原本Viewer・NDVI炭素評価は未改変。

## Phase3-C2 全地域へ戻る派生Viewer v0.1（2026-12-28）
資産 LIT-KC-C2-RETURN-ALL-001：研究責任者受入済みG3 rc7をPrivate原本とし、index.html/shell.js/shell.cssのみ変更して「全地域へ戻る」ボタンを復活。元rc7は一切変更なし。派生ZIP Manifest259/259・JS40/40・静的311/311・隔離クリック5/5 PASS。ブラウザは環境制限により未実施、Mac GUIはHOLD。 [技術監査](../LIT-KC/C_Viewer_GUI_Audit/C2_RETURN_ALL_DERIVED_v0.1_20261228.md)、[Private Viewer ZIP](https://drive.google.com/file/d/1v8GYJpLzd0r2J-pxeZunxR4TdqFIE6cQ/view) SHA256 `6b8776960c47fbfc76232932df0985cd95d615f31a6e8d620ee43d027d65b5f5`、[図入りHTML](https://drive.google.com/file/d/1G-kZCWRNUyP6ylLWqXiFJGwfVfftjhSs/view)。既存評価式・EN01・正式KC・Viewer本体の書換、M04不一致修正、正式ReleaseはNO-GO。

## C3 Knowledge Core・原単位管理の統合設計 v1.0（2026-12-28）
資産 `LIT-KC-COEFF-UI-DESIGN-001`。研究責任者の「最善の設計」依頼に対し、既存Phase3 Coefficient Registry・Phase2 Knowledge Core・Design_03 7 Formulaテーブル契約・T6スキーマ差・rc7 Viewer/C2既存入口を照合し、**単一論理Knowledge Core＋独立原単位管理ワークスペース（U01〜U06）**を提案。初期実装はU01一覧/U02詳細/U03来歴の読取専用、M02の既存根拠表示も保持し双方向Deep Link。物理DB統合なし、ID/適用条件/権限/科学承認にFail-closedを適用。**設計候補であり原単位DB・正式KC・Viewer・NDVI炭素評価は無変更。** [GitHub設計MD](../LIT-KC/Coefficient_Management_Design_v1.0/TECHNICAL_DESIGN_JA.md)、[図3点入りPDF6頁](https://drive.google.com/file/d/1muhxLyXYlRxXYf6Joj8U5dpRL9s8dcFR/view)、[自己完結HTML](https://drive.google.com/file/d/1H7P8bybReVvo5iXgNiObfGT1WQZTe7EQ/view)、[SHA/CRC照合ZIP](https://drive.google.com/file/d/17eI0fW1eGuSb3JTw3hB9ePjTamDndMc_/view) SHA256 `0f0fdd55b9ff60e59b14164953b61cca54cca1ca065a6721bb8836b11d3f0f84`。D1原本読取専用照合から段階移行、研究責任者ゲート停止。

## D1 Knowledge Core・原単位Registryの実行済み読取専用照合（2026-12-28）
資産 `LIT-KC-D1-READONLY-AUDIT-001`。Library既存アーカイブを直接取得し、T5来歴SQLite（10表）・T7 Formula SQLite（7表）のSHA・quick_check=ok・FK違反0を検証。T7はDesign03の7表構造と一致。T5/T7に共通Formula ID 2/2、Variable ID 7/7、IO基本キー7/7あり。ただしT5/T7は**独立Registry**であり、正式Phase2 Knowledge Core・Phase3係数DB原本を今回直接取得できなかったので正式統合はHOLD。T6既往のPhase3 17表45値の監査記録はそのまま保持し、D1の現物確認とは区別。U01〜U03のRead API候補（実装なし）を作成し、原単位・EN01炭素評価・Viewer・A05は無変更。[GitHub D1報告](../LIT-KC/Coefficient_Management_Design_v1.0/D1_Execution_v0.1/TECHNICAL_REPORT_JA.md)、[図入り3頁PDF](https://drive.google.com/file/d/1WteeaGuLyar9kqYykkhYjuZK3H4xqrQ8/view)、[HTML](https://drive.google.com/file/d/1iC5xgDBiZSYWKQSLQu3oaia53j1wXY0t/view)、[公開結果ZIP](https://drive.google.com/file/d/1enAbUJbaNJd9INjNjEdpThtHE0CLfAuB/view) SHA256 `f6040f37da1ebbb1d4364d41e84bd92a70aec62c23d36d5a319901ddfaab7015`、[Private検査証拠](https://drive.google.com/file/d/1ytlvp_CswTw_61wBu3DSWPEsFkQVtkr_/view)。正式DB参照・D2実装は研究責任者ゲートで停止。

## D1b 正式Phase2/3原本の再探索と既往G1/Tier0証拠照合（2026-12-28）
資産 `LIT-KC-D1B-ORIGINAL-ACCESS-001`。G1・Tier0 36系列・Tier0 Run証拠の既存3ZIPを直接取得しSHA/CRC検証、G1既往スナップショット旧K14とv02の17表、原単位40→45・適用規則20→56、Tier0の12指標36系列を再照合。3ZIPに正式SQLite原本は含まれず、Phase2正式KC・Phase3正式係数DBの**今回直接SHA/PRAGMAはNOT_ACCESSED**（不存在ではない）。[GitHub報告](../LIT-KC/Coefficient_Management_Design_v1.0/D1b_Original_Access_v0.1/TECHNICAL_REPORT_JA.md)、[図版HTML](https://drive.google.com/file/d/1A0iuWkTro0HqYzDOsFvZT3aI_BQE9LJ0/view)、[PDF](https://drive.google.com/file/d/1Tq-OufbFz6XGOk6-eNYpSi1hf3Fho-YZ/view)、[証拠ZIP](https://drive.google.com/file/d/1zZ1Ohs3MOPsqWEtcF7PUQFosFAQ5dzeG/view) SHA256 `93c9413dea6729f805d568dbfa3c45d5fc72b8354f95958503d93a6fd7683020`。D2の本番DB接続・正式Viewer変更はHOLD。

## D1c Mac原本SQLite読取専用検証キット（2026-12-28）
資産 `LIT-KC-D1C-MAC-READONLY-KIT-001`。D1/D1bで現環境から直接アクセスできなかったPhase2正式KC・Phase3原単位SQLiteをMac上で**一度だけread-only**検証するため、既存Mac監査スクリプトを再利用し、小規模なPython3キットとして実装。合成SQLite2本のquick_check・SHA前後一致・公開/Privateレシートの分離をPASS。**正式原本での実行は未実施**、正式DB読取接続・D2本番UIはHOLD。[GitHub記録](../LIT-KC/Coefficient_Management_Design_v1.0/D1c_Mac_Readonly_v0.1/TECHNICAL_REPORT_JA.md)、[Mac実行キットZIP](https://drive.google.com/file/d/1hM8ZX7qhWTkV1Yb39S_cGTwiFCvQKSiL/view) SHA256 `f88379f61feeab41964395dbe71eccc9bbc0513c4e2d89d52fe62ceefab463d1`、[図入りPDF](https://drive.google.com/file/d/1oLhBUYwwcDNEmO18oKjZ0d7j88O90qVh/view)、[HTML](https://drive.google.com/file/d/1I6LU9jKcQeiesQREBzZdxk59-KFocP4g/view)。DB/旧A05/EN01/Viewerには書込みなし。

## D1c Mac正式原本の実機読取検証（2026-12-28）
研究責任者が `RUN_ON_MAC.command` を実行し、PUBLIC Console receiptを提示。Phase2 Knowledge Core 212992 bytes / 6表 / SHA256 `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`、Phase3 coefficient registry 528384 bytes / 17表 / SHA256 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`。両方 `PASS_READONLY`、`quick_check=ok`、FK違反0、WAL/SHMなし、検査前後SHA・既往SHA一致。**ユーザー提示Mac Consoleに基づく受入（USER_REPORTED_PASS）**でありAssistant環境が原本SQLiteを直接再取得したことを意味しない。原本間の正式ID/適用条件照合はD1d HOLD、D2本番接続・原単位承認はHOLD。[Console受入追補](../LIT-KC/Coefficient_Management_Design_v1.0/D1c_Mac_Readonly_v0.1/MAC_RECEIPT_ACCEPTANCE_20261228.md)。

## D1d Mac正式原本ID・適用条件の読取専用照合キット（2026-12-28）
資産 `LIT-KC-D1D-ID-BRIDGE-KIT-001`。D1cのユーザーMac実機原本SHA/SQLite PASSを再利用し、Phase2/3の**同名ID列の厳密文字列重複数、PRAGMA schema/FK/行数、年次・地域・分母・単位・承認フィールドの非NULL件数**を、既存Mac原本へ非破壊で照合するキットを作成。合成DB2本でread-only/事前事後SHA/登録SHA差異拒否/非空WAL拒否を検査PASS。正式Mac原本へのD1d実行は**未実施**。ID文字列一致は候補であって意味的連結・科学的採用ではない。[D1d報告](../LIT-KC/Coefficient_Management_Design_v1.0/D1d_ID_Bridge_v0.1/TECHNICAL_REPORT_JA.md)、[Mac実行キットZIP](https://drive.google.com/file/d/1eN76DmFoA8bCQpMKQHWaL8s-jdXxVZkT/view) SHA256 `f2cc8a67e19810ce123594513bf5b34f66ee43f75c0593389fd446169eb616e8`、[図入りPDF](https://drive.google.com/file/d/10pIb9FwXN9h7zWfA_zf5f0MuuNLkzOgq/view)、[HTML](https://drive.google.com/file/d/1hQRDp9x1NHvePPZt4wJ77kByVcVClgnO/view)。D2 Viewer接続・正本変更はHOLD。

## D1d Mac正式DBのID照合実機結果（2026-12-28）
研究責任者のMac実行PUBLIC receipt（2026-12-28 10:57 JST）によりPhase2 KC・Phase3原単位DBは双方 `PASS_READONLY`、既往SHA・検査前後SHA一致、`quick_check=ok`、FK0、表数6/17。`exact_string_join_candidates=2`は**同名ID列ペアの比較数**（スクリプトの `len(cross)`）であり、実際に一致したID件数や意味的同一性を示さない。`semantic_cross_database_links_verified=0`、旧A05・科学的ADOPTED・D2本番接続はHOLD。[Mac実機受入追補](../LIT-KC/Coefficient_Management_Design_v1.0/D1d_ID_Bridge_v0.1/MAC_RECEIPT_ACCEPTANCE_20261228.md)。PRIVATEの原ID・スキーマはMacに保留し、公開集計資料と分離。

## D1e 意味的ブリッジ36系列候補・審査条件（2026-12-28）
資産 `LIT-KC-D1E-SEMANTIC-BRIDGE-001`。D1d Mac実測で同名rule_id列の文字列一致は0件、意味的IDリンクも0件。既存K2原典36系列（A05 27、A07/A08 9、基本12指標）を再利用し、**Phase2辞書ID未推測・未確定**の候補36行を作成。指標意味、景観、単位/分母、時間（観測・土地利用・係数・評価年）、空間、出典・版、科学的採否を同時審査するFail-Closed契約。既存U01での候補閲覧は設計可能だが、正式U02/U03証拠リンク・D2本番接続はHOLD。[候補CSV](../LIT-KC/Coefficient_Management_Design_v1.0/D1e_Semantic_Bridge_v0.1/SEMANTIC_BRIDGE_36_CANDIDATES.csv)、[監査報告MD](../LIT-KC/Coefficient_Management_Design_v1.0/D1e_Semantic_Bridge_v0.1/TECHNICAL_REPORT_JA.md)、[図版PDF](https://drive.google.com/file/d/19ptwVqI9f6C_qQav3AATBn1ZTfoMXyo7/view)、[HTML](https://drive.google.com/file/d/1SMpGCAyhKHzKV4j_T5hLjDl3JPqOgHii/view)、[SHA/CRC成果ZIP](https://drive.google.com/file/d/1f-XLhzPFofsEVIitykb74qSL2obiASjF/view) SHA256 `fb19239dc635aeba8fdaa8dccb5205efea6f744c3802f0e950312c9d731fa518`。原本KC/原単位DB/Viewer/炭素評価・A05書込なし。

## D1f Phase2辞書とPhase3評価系列の意味的コンテキスト候補（2026-12-28）
資産 `LIT-KC-D1F-CONTEXT-001`。Phase2の辞書生成原典 `LIT-P1-04a_Metric_Registry_v02.json` に含まれる85指標（6群）とC12の5/10/15凡例30区分を確認。K2の12基本指標・36評価系列に対して、Phase2指標17種類から**関連参照候補76ペア**を検討。これは景観記述や土地利用背景の参照候補であり、Phase3の原単位と同一指標、旧計算の実入力、検証済み意味的DB間リンクを意味しない（**認定0件**）。[76候補CSV](../LIT-KC/Coefficient_Management_Design_v1.0/D1f_Dictionary_Review_v0.1/PHASE2_CONTEXT_CANDIDATES.csv)、[報告MD](../LIT-KC/Coefficient_Management_Design_v1.0/D1f_Dictionary_Review_v0.1/TECHNICAL_REPORT_JA.md)、[図版PDF](https://drive.google.com/file/d/12ctVyIU-_sgNpnwfD0ddEBNazXNm8PCd/view)、[HTML](https://drive.google.com/file/d/14HYccmH15yaO7l_2aDjlntQfd0Fs3uIt/view)、[ZIP](https://drive.google.com/file/d/1w5jOosYWPdjeekDsuxrDjb3cDAQmxCmY/view) SHA256 `f0535faf5d464d8a407e94a6e70d3e1022e52fbbb54cd2713b4448b1d9cc7cc9`。正式原単位DB・Viewer・EN01炭素評価は未改変。D2本番接続HOLD。

## D1g 36評価系列の実計算コード入力とPhase2景観参考候補を分離（2026-12-28）
資産 `LIT-KC-D1G-CODE-INPUT-001`。Google Driveに保存されたK2の既往コード監査36行原CSVを直接再取得、SHA256 `7dab6302226d6ab4d287ce4c9a2d75117c36fbecfdf23e1fe21b555d442a0a68`。K2の既存コード証拠水準を再利用し、**コード経路確認18系列／下流のみ確認・上流未検証17系列／最終出力なし1系列**に区分。D1f Phase2景観指標の関連候補76ペアは参考情報であり実計算入力とは認定しない。Phase2↔Phase3意味的DBリンク認定0件、旧A05歴史的Runや科学係数承認、D2本番接続はHOLD。既存K2監査証拠を再分類した結果であり元コードの新規再実行はしていない。[36系列監査CSV](../LIT-KC/Coefficient_Management_Design_v1.0/D1g_Code_Input_v0.1/D1G_36_CODE_EVIDENCE_VS_CONTEXT.csv)、[技術報告MD](../LIT-KC/Coefficient_Management_Design_v1.0/D1g_Code_Input_v0.1/TECHNICAL_REPORT_JA.md)、[2頁PDF図入り](https://drive.google.com/file/d/1-k4A-BjkSDNayfUefR5TmOhHXF5uKX3K/view)、[HTML](https://drive.google.com/file/d/17Qyx4lZlllSmINsGcTCRukPzLvwF3JkH/view)、[ZIP](https://drive.google.com/file/d/1sdFkQSOSbfZVZW7c0r8gkEORMhwJuFcr/view) SHA256 `b14b4b60c63e6c4c392a919e1996280d5629a9f26884d07441ab26d870c71b37`。正本KC/原単位DB/Viewer/EN01炭素評価の書換なし。研究責任者ゲート停止。


## 2026-12-28 Phase3全体整理・AE/ES共有Knowledge Core（最新判断）

**[Phase3到達点・残課題・設計判断](Phase3_Closeout_20261228/PHASE3_STATUS_AND_DECISIONS.md)** を現況の入口とする。LIT-AEとLIT-ESは2つのViewerを維持し、ESはAEの評価応用として位置付ける。Knowledge CoreはL2の**単一の論理共有基盤**（共通知識＋AE固有知識＋ES固有知識＋AE–ES関係知識）とする。**AE Knowledge Coreの本格整備は未完了**。C8.1/C9 Explorerの実装をAE KC完成と誤認しない。AE15–ES16の15×16実測マトリックス・ダイアグラム、統合トップ画面、2026-12-28のGUI修正意見は後続計画とする。

最小統合RC LIT-P3-MINIMUM-AEES-RC-001 はAE/ES Z03 32/32のID・セル・面積照合、ZIP/SHA/CRC・保全まで技術PASS。ただし **G1 Mac正式SQLite C9物理原本結合、G2 AE–ES新GUI横断実機、G3研究責任者の正式凍結の3ゲートはHOLD**。正式完成や科学的採用とは表現しない。[ゲート・後続作業7件](Phase3_Closeout_20261228/REMAINING_WORK_REGISTER.csv)、[共通知識アーキテクチャ図](Phase3_Closeout_20261228/ARCHITECTURE_SHARED_KC.svg)。現行正本DB・既存Viewer/原本は無変更.


## 2026-12-28 Phase3最終一括ゲート（G4追加）
研究責任者はG1正式SQLite、G2 AE–ES GUI、**G4 AE画面の位置ずれ診断・非破壊修正**、G3技術版凍結までの実行を優先・一括委任。詳細は[最終ゲート一括実行計画 v1.0](Phase3_Closeout_20261228/FINAL_GATE_G1_G2_AE_ALIGN_G3_EXECUTION_PLAN_v1.0.md)、[Issue #65](https://github.com/wyan60/LIT/issues/65)。G1/G4探索は並列可、G2/G4検収の完了後にG3正式凍結判断。AE画面ずれとS03/S06 ROI 35セル差の同一原因は未認定。既存データ/rc7/AE正式原本は不変、ユーザーMac検収は一度に集約。この計画の登録をAgent独立起動と扱わない。


## 2026-12-28 Issue #65 第1次実測・一括Mac検収キット
AE–ES既存地図のWebMercator表示範囲・1073×1007画像格子一致、alpha不一致0（全1,080,511px）、元UTM東西線の約0.918°表示方向傾きを実物から測定。位置ずれの地物対応・S03/S06 ROI35セルとの因果関係は未判定、AE/ES原分類は未変更。C9原本欠落に対するfail-closed負試験PASS。診断画面・一括Mac起動とZIP/図版PDF/HTMLは[Issue #65 第1次成果](Phase3_Closeout_20261228/Issue65_Gate65_StaticPreflight_v0.1/TECHNICAL_REPORT_JA.md)を参照。[Private派生ZIP](https://drive.google.com/file/d/17BY8vP-8dxHw7oHoO1K_MNYhUPXoNiR1/view)はSHA/CRC・Drive実バイト再取得検証済み。G1正式SQLite/G2 Mac GUI/G4地物合わせ/G3正式凍結は引き続きHOLD。


## 2026-12-28 G4 AE Z03地図境界の非破壊的修正（Issue #65）

**派生版v0.3のみ実装（Mac GUI HOLD）**。AEの原Z03ポリゴン32件とESの格子由来Z03境界43フィーチャを区別し、後者をAEの32地域IDへグループ化した表示専用GeoJSONを導入。AE地図のZ03ライン・地域選択ハイライトのみES格子に整合。Z03-3は空、地域カルテ・AE元分類・grid_attributes.i32・元Z03・ES評価・C9 SQLite・M01〜M06は無変更。親既存296件のうち変更2ファイル、表示境界データ1件追加。AE–ES格子のIDが重なる1,009,113画素で1,009,112画素一致。Node構文・差分SHA・派生ZIP CRC PASS。**Mac GUI表示・G1正式SQLite・G2連携・G3凍結はHOLDのまま**。

[図版技術報告](Phase3_Closeout_20261228/Issue65_G4_DisplayFix_v0.3/TECHNICAL_REPORT_JA.md)、[再現修正コード](Phase3_Closeout_20261228/Issue65_G4_DisplayFix_v0.3/apply_g4_display_fix.py)、[Drive Private修正版ZIP](https://drive.google.com/file/d/1c3hsr8Rawd7C16RcuYG4exRIbPEBfDPG/view) SHA256 `af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b`、[図版PDF](https://drive.google.com/file/d/1_6wL6IjYSfJDl99VCtiYcmMjKYKOVbiT/view)、[Issue #65](https://github.com/wyan60/LIT/issues/65)。


## 2026-12-28 G4-A表示改善PASSとG4-B原AE空間原因HOLDの分離
研究責任者判断として、**G4-A：ES格子由来Z03境界をAEへ表示専用に導入しMac地図表示一致＝USER_PASS**、ただしZ03地域選択・ハイライト・カルテの回帰はG2にてHOLD。**G4-B：元AEの原Z03ポリゴン、UTM500m格子の同方向傾き、上端のはみ出し、S03経緯度矩形/ S06 UTM矩形の35セル差の原因関係は未解明＝独立研究HOLD**。元原本の空間的精度を今回の表示改善から承認しない。G4-BはPhase3最小統合版凍結の阻害条件とせず、原本・仮説・追跡可能性を維持。詳細は[判断・今後の検証方針](Phase3_Closeout_20261228/G4_A_B_DISPLAY_FIX_VS_ORIGINAL_ALIGNMENT_20261228.md)。G1/G2/G3は別ゲートのまま。


## 2026-12-28 Issue65 v0.4 差分検収・最終Macパケット
資産 `LIT-P3-ISSUE65-V04-001`。v0.3実データで隔離DOM実行しES16上位12表示打切り（14地域計48行）と全域復帰URL残留を再現し非破壊修正。14/14 DOM・9/9 fixture・11/11 HTTP PASS。AE/ES全データ・M01〜M06・C9 adapter SHA不変。実Mac正式SQLite未アクセス・ブラウザ管理制限HOLD。G4-A地図PASS継承、選択HOLD、G4-B非阻害研究HOLD。G3未凍結。[報告](Phase3_Closeout_20261228/Issue65_v04_FinalMacGate/TECHNICAL_REPORT_JA.md)、[Private v0.4 ZIP](https://drive.google.com/file/d/1HQBPQKsyTO9dJFM-9_QOW92Vx0kIDQ4C/view) SHA256 `7cb3b058aa2ce7b0b285847e73acc93617fdf4872be4707847d0dc5fe008800a`、[3頁PDF](https://drive.google.com/file/d/15JF2eetf9NzHIZ8aovfW3crfP04DmTaK/view)、[HTML](https://drive.google.com/file/d/1y9xXsqhu-mIW0FG8P_yrhZxxGKNQFvE5/view)。5ファイルDrive実体再取得SHA一致。Mac残検収は一回の起動パケットに集約。


## 2026-12-28 Issue #65 G1/G2 Agent直接実行・追加監査（Run2）
既存のG4-A派生Viewer v0.3原本をSHA `af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b` で再検査・ZIP304件CRC PASS。G2はZ03/AE/ES/27系列・未承認・空区域の新規データ契約19/19 PASS、既存ES Nodeテスト9スイートすべてPASS、同期30件以上・Z03名称32件・コード構文PASS。G1は原本欠如・誤SHAをfail-closed拒否する5/5負試験PASS。**Mac正式SQLiteの実Value/Rule/Observation/Source JOINは原本未アクセス、G1 HOLD**。本実行環境でChromium localhost 3画面は `ERR_BLOCKED_BY_ADMINISTRATOR`、**G2実ブラウザ/Mac GUIはHOLD**。G4-A地図表示の既往Mac USER_PASSを維持し、Z03選択・カルテ回帰HOLD。G4-B元AE ROI35セル原因は非阻害研究HOLD。G3正式凍結は研究責任者未判断HOLD。
[Run2監査報告・公開テストコード](Phase3_Closeout_20261228/Issue65_Agent_Run2_G1G2_20261228/TECHNICAL_REPORT_JA.md)、[PRIVATEの図版入り証拠ZIP](https://drive.google.com/file/d/1FePfP_KSAjKoaV99nCcSSswLfePZc5N7/view) SHA256 `b02afd3735524b38d887fb02e66bf9043393deeaa54990becacda14c9b5f9bda`、[閲覧PDF](https://drive.google.com/file/d/1VRWDVgCIAyYmsDr85khHESsuZUNTZ5XP/view)（Drive単体PDFは再符号化、ZIP内に元PDFのSHA一致版を保存）。Driveから再取得したZIP/HTML/MD/JSON/CSV 6/7バイト一致。原本DB/Viewer/評価結果は変更なし。


## 2026-12-28 Issue #65 最終統合Viewer実体v1.0-rc1
研究責任者指定の最後に正常動作した `LIT-P3-G4-AE-Z03-DISPLAY-FIX_v0.3_20261228_PRIVATE.zip` を**唯一の親**として、新しい完全Viewer ZIP `LIT-P3-ISSUE65-FINAL-INTEGRATION_v1.0-rc1_20261228_PRIVATE.zip` を生成。親304ファイル全件SHA不変、Run2検証・証拠・Mac検収手順9ファイル追加、ZIP315件CRC PASS。派生ZIP SHA256 `d516c74c0465dd5b0b6a8838c7c0ba86cc47ecbad906df8cf1878059977cc796`。親のC9/G1・M01-M06/G2・AE×ES Bridge・両Explorer・G4-A境界表示をそのまま保持し、GUI実装コードの新しい変更は**0**（Run2は検査・証拠であって新機能ではない）。G2データ契約19/19再実行PASS。Drive ZIP/PDF/HTML/MD/ビルド結果の実バイトSHA5/5一致。G1 Mac正式SQLiteの詳細receiptと実Value/Rule/Source接続、G2 AE×ES Z03引継ぎのMac操作、G3研究責任者の正式凍結はHOLD。G4-B元AE UTM/ROIの原因は研究HOLDで非阻害。誤って正式リリース/科学承認としない。[公開技術報告](Phase3_Closeout_20261228/Issue65_Final_Integrated_RC_v1.0-rc1/TECHNICAL_REPORT_JA.md)、[Private新統合Viewer](https://drive.google.com/file/d/1X0NTZ4OwOnwcIrYpg4yj2SAzFEV4lJjV/view)、[図版PDF](https://drive.google.com/file/d/19D_F9iB_XfC6JSLPJ-vVPHx3NuMb2Am5/view)、[Issue #65](https://github.com/wyan60/LIT/issues/65)。


## 2026-12-28 Issue #65 最終統合Viewer v1.0-rc2 実体と検収（最新）

**研究責任者指定G4 v0.3を唯一の親ZIP**としてPrivate完全Viewer新派生 `LIT-P3-ISSUE65-FINAL-INTEGRATION_v1.0-rc2_20261228_PRIVATE.zip` を実際に作成。元304ファイル中301件SHAバイト不変、変更3件、削除0。ES16参考構成の12件打切りを解除し、全域に戻す際にZ03 URLが残る問題を修正。Mac C9の厳密な読取専用監査レシート生成を追加。既存M01–M06、AE Z03格子表示、AE/ES分類、評価値、原SQLiteは無変更。

新ZIP 12,481,040 bytes・323 members・SHA256 `f5fcdc32b8b66207686069e7db6ae29dee54503557022112e4d7b52a5308a8b5`。全内部manifest322件のSHA一致、ZIP CRC PASS、実行テスト23/23 PASS、HTTP主要11/11 PASS。Chromium localhostはTimeoutExpiredで実GUI検収として未採用。Google Driveから再取得したZIP・図版PDF/HTML/MD・ビルド結果5/5が同一バイト。**G1 Mac正式DBの実JOIN、G2このrc2のAE×ES GUI、G3正式凍結はいずれもHOLD**。G4-A地図表示Mac USER_PASSを継承し、G4-B元AE UTM/ROI35セルの原因は非阻害研究HOLD。

[Private完全Viewer rc2](https://drive.google.com/file/d/19MN62g4KGtWDA4jQsGicLLmownhywwV_/view)、[図版PDF](https://drive.google.com/file/d/1cVLp1Y7lMwZMkA8bsxnMnGlENeAifdCE/view)、[図版HTML](https://drive.google.com/file/d/13SsHwQ1HXXiLHz1pKt8JvxmZT9u8-Hy7/view)、[GitHub報告・コード](Phase3_Closeout_20261228/Issue65_Final_Integrated_RC_v1.0-rc2/TECHNICAL_REPORT_JA.md)、[Mac一括検収](Phase3_Closeout_20261228/Issue65_Final_Integrated_RC_v1.0-rc2/MAC_ACCEPTANCE.md)。rc1とv0.4も歴史的派生として保持し削除しない。Issue #65に実行実体を記録。


## 2026-12-28 Issue #65 rc3：GUI4点修正・AE/ES統合起動画面の条件付き試用

研究責任者はrc2の予定実機検収項目を**USER_REPORTED_PASS**と報告。rc2の実C9 PRIVATEレシートをAssistantが直接取得・回読したわけではない。既存正常動作rc2を親とし、**M02 Z03表示名／M05 ES16実景観名／原単位管理36系列とグラフの日本語名／M06 FAQ6質問＋既存回答**の4つを表示のみ派生修正。元A05・AE/ES分類・原DB・C9・G4-A境界・既存地図/モジュール原本を保存。新しい完全Viewer rc3はZIP327件CRC PASS、内部manifest302件SHA一致、試験19/19 PASS、Driveから再取得したZIP/PDF/HTML/MD/ビルド結果5/5同一バイト。localhostへの外部ツールアクセスは拒否されMac rc3 GUI検収はHOLD。

**AE/ES統合起動画面**は `viewer/launch/index.html` として任意の試用入口を追加し、2つの独立Viewerへリンク。技術的利用可、ただし**既定起動の変更は未承認HOLD**。当初の起動モック現物との完全な比較は今回未完了（忠実な再現とは断定しない）。研究責任者がMacで入口2リンクを確認した後、採用/調整/不採用を判断。既存 `viewer/index.html` とMac起動スクリプトは無変更。

[新Private統合Viewer rc3](https://drive.google.com/file/d/17kJeQ6MY5aF2e7-htwcxrRoJAMc5Y72r/view) SHA256 `2a394fdae32264859913cbd114c6977572c210d0ebb3240d9b4d5b71dfc8602e`、[2頁図版PDF](https://drive.google.com/file/d/1FM_URrHbvgUunWExYxI-5eN35NihSYEW/view)、[技術報告・ビルドコード](Phase3_Closeout_20261228/Issue65_UX_Launch_RC3/TECHNICAL_REPORT_JA.md)、[ランチャ使用判断](Phase3_Closeout_20261228/Issue65_UX_Launch_RC3/LAUNCH_DECISION.md)。正式G3技術凍結と科学的採用は保留。G4-B元AEのUTM/ROI35セル差原因も独立研究HOLD（凍結非阻害）。


## 2026-12-28 Issue #65 rc4表示辞書・最終凍結前レビュー（最新）

研究責任者指示：G3最終凍結前に **専門用語・メニュー項目・固定メッセージ**を辞書化し一通り審査。rc3の実コードと既存UX03 DISPLAY_TERMS v0.2（93件）を再利用して、専門用語108件（既存93＋追加提案15）、メニュー・見出し249件、固定メッセージ179件、合計536件を抽出。現行語/提案語/出典/審査状態のExcel・3CSVとHTMLレビュー画面を作成。すべてREVIEW、正式科学的採用ではない。動的生成文言の全件捕捉は未保証。

rc3（SHA256 `2a394fdae32264859913cbd114c6977572c210d0ebb3240d9b4d5b71dfc8602e`）から派生する**完全Viewer rc4**では、M06の左欄「授業H・I・Jに対応する問い」を6件のFAQへ置換し、右欄重複を削除。親327ファイルの変更はM06.htmlの1件のみ、レビューページ/CSV4件追加、親のAE/ES分類・C9・評価・旧Run・統合起動画面は無変更。ZIP339件CRC PASS、NodeインラインJS・辞書構造・M06イベント配線静的PASS。Mac rc4新表示GUI、辞書536件、G3正式凍結はHOLD。G4-B元AE UTM/ROI問題は別研究HOLD・非阻害。

[Private完全Viewer rc4](https://drive.google.com/file/d/1MUk8wIZbllFLMXC7dJqARDGgVIhgSrdh/view) SHA256 `b32a39760bf0367cf280b53c11b98954f81cad0b62c6bd9ed6daea3c9448d71a`、[Excel編集用辞書](https://drive.google.com/file/d/1vdv-KlQBRuJx8uXpkHD4AfuL7PGBpobo/view)、[図入りHTML技術報告](https://drive.google.com/file/d/1PnkUjU3uYcj36db5CIFNPxuisctjeZOA/view)、[再現コード/回読ガイド](Phase3_Closeout_20261228/Issue65_Dictionary_RC4/REVIEW_GUIDE.md)。ZIP・XLSX・HTML・MDのDrive実バイトSHA一致、PDF単体のみDrive再符号化、原PDFはZIP内にSHA一致保存。Master Catalog上の資産/所在/監査/OPEN_ISSUES/残課題へ登録済み。

## Phase1〜4 工程別図表入りHTML報告・統合トップ（2027-01-01）
Phase1技術総括・図版入り完全記録、Phase2技術報告I〜V、Phase3評価・Viewer工程、Phase4 G1〜G5およびKnowledge Core/横断設計の既存HTML/工程ZIPを横断棚卸し。**330件の所在・工程・図版確認状態を初版索引**として登録。HTMLやZIPの存在と図版自己完結検証を区別し、未検査はそのまま明示。既存原本を一切変更しない。
- [検索・Phase別絞込み付き統合トップHTML](LIT_Master_Catalog/Phase1_Phase4_Report_Archive_20270101/index.html)
- [工程別HTML・ZIP台帳（330件）](LIT_Master_Catalog/Phase1_Phase4_Report_Archive_20270101/REPORT_REGISTER.csv)
- [ChatGPT上の閲覧用統合トップ](https://chatgpt.com/space/page_969ca80b38808191876d75c4d668543f)
- Phase1図版入りDrive原本: `LIT-P1-07_Phase1_Illustrated_Record_v01.html`、実画像12点のdata URI内包確認。Phase2 Report III相対画像4点など、図版参照が異なるものは区別。ZIP内HTML未検査項目は公開リンクを直接HTML閲覧と誤認しない。

## 2027-01-01 G5 v1.0正式研究版受入・Phase1〜4保存と整理方針
研究責任者は、統合トップのアイキャッチ5点およびLIT-AE/ES/LI、Knowledge Dashboard、Knowledge AgentのMac実機表示を確認し、G5 v1.0 Private研究版を**USER_ACCEPTED / PASS**とした。保存実体：161,841,428 bytes、SHA256 `e539ec86f9a795c213989bce92722e14b874594c0be20f1c708d52692ed58580`、Drive分割5件再取得一致PASS。ファイル名の `FORMAL_CANDIDATE` は履歴上保持する。G4原本の非キャッシュ全件SHA照合は別件FOLLOWUP_HOLD。
研究責任者は最終G5フォルダを今後の基準版とし、Phase1〜4が含まれる見込みを示したが、**全原本・中間成果のバイト包含は未照合（INCLUSION_UNVERIFIED）**。Phase1の旧・中間フォルダ整理は後日別工程。削除・移動・上書きは現時点で実施しない。原図・工程HTML・研究過程を保持し、Master Catalogを唯一の横断インデックスとして維持する。Technical Report Portal v0.3は研究責任者受入済み、330件全件図版独立検証ではない。
詳細： [G5正式研究版受入・旧資産整理決定記録](Phase4_G5_20270101/ACCEPTANCE_AND_ARCHIVE_DECISIONS_20270101.md) ／ [G5技術検証](Phase4_G5_20270101/STATUS_AND_ACCEPTANCE.md) ／ [Issue #76](https://github.com/wyan60/LIT/issues/76)。
