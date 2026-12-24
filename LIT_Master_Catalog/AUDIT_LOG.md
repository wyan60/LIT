# DM01 audit log
## 2026-12-22 初期棚卸し・登録
- GitHub note/LIT/wyan-geoai のツリー調査。note内のPhase1とPhase2以降の同名ディレクトリは別資産群。C11/C12からPhase1への同一blob二組は履歴として保存。
- Drive主要所在と既存チェックサム台帳を確認。完全版509件、統合ルート31件は既存記録数であり現物全数検証ではない。
- Macユーザー実行報告: 49,782件、4,083,924,151 bytes、エラー0。メタデータ調査。
- README登録: bba5e9b0d0cfdeec20917bfbaba4b40aa175bab0
- ASSET_REGISTER登録・回読一致: 8dbf712f457fc618d957d83b1e66e2a8e352223f
- LOCATION_REGISTER登録・回読一致: 77c26783840e229d9b387040a0f523fb11cd38fc
- CATALOG_REGISTER登録・回読一致: 39e701c6cfb866231b90ba1defdb66f4212291bc
- 初期台帳は主要資産単位。正本判定、全数照合、別チャット検索試験は未完了。既存資産の移動・削除・上書きなし。

2026-12-22 DM01: DATASET_REGISTER 11件・REFERENCE_REGISTER 5件を追加し回読一致確認（a68bf27954132cf228641638558d3ac2db333433 / 4bce9005f9e720b6571567b669830b6e96282089）。必須参照規程を追加。実体未確認・移管未完了は維持。

- 2026-12-22 DM01: 起動時参照・選択的検索規程を追加。DATASET_REGISTER.csv (a68bf27954132cf228641638558d3ac2db333433)、REFERENCE_REGISTER.csv (4bce9005f9e720b6571567b669830b6e96282089) は回読一致済み。既存資産の移動・削除なし。

- 2026-12-22 DM01 技術報告 ce314c35540e10fe73146c956e70d9dc218a64ea、横断仕様補遺 0acaa663342ba745e5a505d47289f7515012c2df を作成・回読一致。Phase2 v0.5原本は不変。四体系の詳細実装・受入は今後。

- 2026-12-22 DM01 報告v1.1 (396255d156571b78237a371882fd5ba9b775c2bf)、仕様v0.7 (8261d314cf7bcd125b59d68f64782d76e45f2de1)、Script/Run/Workflow/Computation初期空台帳を作成・回読一致。v0.6のD71–75追記は再取得時に存在確認。旧版保持。実体棚卸し・再実行試験は未実施。

## 2026-12-22 DM01-F01–F04
F01起動参照PASS、F02代表検索PASS（演算PARTIAL）、F03親資産ID整合PASS。最終報告v1.2保存・回読一致（commit 0855087510bbf95634fca81c6c6481e954b06e0b）。知識・演算管理の欠落を重点開発へ引継ぐ。管理基盤初期整備完了、全資産監査・再現性は未完了。

## DM01 HTML補完
HTML版とSVG図版2件を保存し回読一致確認。ブラウザ表示・全リンク実動作検査は未実施。管理規程に図版入りHTML必須条件を追加。
## 2026-12-22 ES-M02-A01
- 手動inline実行、既存実原本のSHA確認、Viewer座標送出実コード試験、画像重複・候補線・OCR・価格表示照合、10m最近傍距離とZ03/Fine15並列診断を実行。v0.1失敗・v0.1.1修正再実行を保存。正式価格面未採用。
- [技術報告 Markdown](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.1/TECHNICAL_REPORT_JA.md)・[図版入りHTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.1/TECHNICAL_REPORT_JA.html)・[実行マニフェスト](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.1/RUN_MANIFEST.json)。SVG4件を描画確認、内部リンク13件存在確認、フルブラウザ確認は不能。非公開成果3件はLibrary再取得SHA一致。既存資産は保持。
 
## 2026-12-22 ES-M02-A01 第2回 v0.2.1
- 起動2規程・ES関連進捗確認。Tag付き原画像41件回収、40ユニーク再モザイク、旧footprint被覆撤回。公式TKY2JGD 126網格・N03 2026照合、10m候補再計算、80点総当たり検証、40感度条件、OCR追加評価・Z03/Fine15二系列・診断Viewer生成。
- 価格面・閾値・OCR道路付与は未採用。NCC初回invalid・API部分失敗と再試験を記録。本体Viewer未導入。公開4図SV​​G描画、内部20リンク、非公開8図、ZIP内584件SHA検証、Library二成果回読SHA一致。公開原本や原属性個票なし。
- [報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.2/TECHNICAL_REPORT_JA.md) ・ [図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.2/TECHNICAL_REPORT_JA.html) ・ [実行manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.2/RUN_MANIFEST.json) ・ [再開点](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.2/PROGRESS.md)。
 
## 2026-12-22 ES-M02-A01 第3回 v0.3.0 / Toolkit
- 旧53 Script SHA一致・未登録1件特定・6原コード回収と登録。前回のモザイク・公式線・40感度・OCR再計算なし。新候補5708本raw全NULL、公式線16,043点空間holdoutで全体移動不採用、旧OCR371件相対近接照合（複数282）。正式価格0。
- Tool ID LIT-TOOL-ES-M02-001、11工程のScript ID参照。REUSE/UPDATE/NEW/HOLD・Agent成果回収契約を管理規程へ追加。Gate合成10ケース、実3runの証跡検査PASS。旧欠落はHOLD、再構成は別版。
- 公開HTML4図SVG描画・内部15リンク、非公開HTML6図・ZIP13件SHA一致、Library2成果回読一致。実ブラウザ/実機未試験。 [報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/TECHNICAL_REPORT_JA.md) ・ [図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/TECHNICAL_REPORT_JA.html) ・ [manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/RUN_MANIFEST.json)。

## 2026-12-22 ES-M02-A01 v0.4.0
- 既存処理再演算0。公式13,882線の内部整合、6局所タイルの広域照合で3地点のほぼ同一約466m移動を発見。6タイル外の既存公式点5,893で固定移動後の距離中央値15.37→0.66m、p90 49.07→1.87m。正式補正・価格・閾値未採用。
- 36候補のAI目視16路線、15非路線、5不明。価格承認なし。2失敗実装保存、14 run、6新診断ハンドオフREUSE検査。
- 公開4図・14リンク静的検証、非公開HTML16図（実図12）、ZIP36件照合、Library2成果回読一致。実ブラウザ/実機未確認。 [進捗](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.4/PROGRESS.md) · [図版報告](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.4/TECHNICAL_REPORT_JA.html) · [manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.4/RUN_MANIFEST.json)

## 2026-12-22 ES-M02-A01 v0.4.1 利用者指摘補遺
- 既存固定変位の2タイルのみ再表示、探索再実行0。05は局所ピーク一致、06は藤沢24.74%・茅ヶ崎75.26%、藤沢市内の骨格画素3m以内89.00%・中央値0.661m。参照資料対象外を位置誤差と区別。正式補正・道路ID・価格未承認。1失敗（空境界）原コード保存。
- 非公開比較図2原本・公開集計図1・6リンク静的検証・Library HTML/ZIP回読一致・実機未検証。 [報告](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.4.1/TECHNICAL_REPORT_JA.html) · [manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.4.1/RUN_MANIFEST.json)

## 2026-12-22 ES-M02-A01 v0.8.0 地価代理面・筆比較
- 既存藤沢115,833セルを完全再利用。非藤沢535価格候補線・統合14,417線・10m全167,245セルを診断出力。追加OCR/画像処理なし。茅ヶ崎10,037筆・筆セル32,540・異なる値4,496セル。距離計算総当たり150点＋101筆一致。Z03=3の有効0を初回報告assertion失敗後に明示（r0保全・r1修正・r2/r3図版改善、データ再実行なし）。
- ZIP/図版入りHTMLのLibrary回読一致。実コード・設定・入力/出力SHA・失敗run・図版3原本・Markdown/HTML保全。Chromium実行ファイル欠落のため実ブラウザ未検証。正式単位・価格・筆の絶対精度/接道・距離閾値・Viewer未承認。
- [公開概要](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_surface_v0.8.0/PROGRESS.md)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_surface_v0.8.0/RUN_MANIFEST.json)。本版のみ増分登録、v0.5.1～v0.7.3の横断台帳過去分完全照合は別工程。

## 2026-12-22 ES-M02-A01 DM01 台帳追補・成果凍結
- 利用者の追加修正停止判断を記録。v0.8.0の23成果は旧manifest整合、GIS再処理0。ES-M02-A01自動実行のみ一時停止。
- 8版のZIP/HTML各8件を回読コピーに照合、331アーカイブメンバー全数CRC/SHA確認。50実コード・37ログ全件一致、旧43コード・対応ログ30を追補。旧5失敗・1空ログ・13対応ログ欠落を区別。現在SHAと実行時SHAを混同しない。
- 339対象ローカルファイル：312既存ZIP・12 GitHub同一・15未登録のみ補完。補完ZIP52メンバー検証、Library ZIP/HTML再回読完全一致。新棚卸し・整理・修正版・梱包コード4件とrunを追加。
- [報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/TECHNICAL_REPORT_JA.html)・[凍結判断](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/FREEZE_ACCEPTANCE.md)・[演算索引](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/SCRIPT_MEMBER_REGISTER.csv)・[再利用工程](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/WORKFLOW_STAGE_MAP_v0.8.0.json)・[補完保存照合](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/RECOVERY_RECEIPT.json)。公開図版2原本、7 HTMLリンク静的検証、実ブラウザ未確認。価格・絶対真値・実接道・Viewer等のHOLD継承。

## ES-M02-A02 v0.1（2026-12-22）16景観区分・経済性の診断評価基盤
- 凍結v0.8.0の地価代理面・C11/Z03格子・既存C12 GH315候補形状を再利用。A01の道路・地価面再計算なし。167,245セル・面積保存、GH50/75%比較、4近傍同質ポリゴン2案7,255/7,264件、Z03×16区分352行、両系列の地価代理集計一致を確認。GHコード160・分類閾値・近傍・価格単位・収益率は未承認。
- 6実コード・6run登録。報告補正r1失敗1件を保存、r2成功。GIS成果再計算なし。Private Library ZIP/HTML完全バイト一致、図版・リンク静的検証。実ブラウザ未確認。
- [報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json)・[進捗](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/PROGRESS.md)。

## 2026-12-22 EC-02 仮説パラメータへの利用者了承
- 5%は仮説として利用者了承。基準シナリオ5%・既存3%/7%感度を維持。実測収益率や正式価格の承認ではない。GH分類・近傍等の個別承認は別途。評価成果・コード・凍結地価面は無変更、再計算なし。[判断記録](../LIT_Phase3_ES/evidence_catalog/maintenance/DECISION_LOG.md)・[進捗](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/PROGRESS.md)。
## ES-M02-A03 v0.1（2026-12-22）生産性診断
- A02格子・GH被覆・既存同質ポリゴンID・C11 H27参照を再利用。H27市町所属だけ新規付与。PR6指標9シナリオを条件付き実行し6経路の面積・金額代理総量一致。PR03/05/06藤沢旧係数限定、GH-A/B 3仮説は正式HOLD、GH-C未算入。異年度・売上・出荷額は合算せず、正式採用なし。A01/A02・原単位DB無変更。
- 4実コード・4run・3再利用演算。Private Library ZIP/HTML回読バイト一致、図版4点目視、HTML静的検査。ブラウザ実行環境なし。[報告MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_productivity_v0.1/TECHNICAL_REPORT_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_productivity_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_productivity_v0.1/RUN_MANIFEST.json)。

## ES-M02-A03 PR03訂正 v0.1.1（2026-12-22）
- ES-K13-4既決のGH再控除禁止を再確認。v0.1の誤ったPR03再控除だけ撤回。原入力と他指標の再実行なし。6集計経路・差替GIS回読・Private ZIP/HTMLバイト一致・CRC・埋込図版検証済み。ブラウザ未検証。旧係数は施設推計と合算せず、残差原単位未登録を保留。
- [訂正MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_PR03_correction_v0.1.1/CORRECTION_JA.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_PR03_correction_v0.1.1/CORRECTION_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_PR03_correction_v0.1.1/RUN_MANIFEST.json)。

## ES-M02-A04 v0.1（2026-12-22）環境性評価
- K14既存Z03とK18r/u、A02格子/IDをREUSE。EN01/02のみ新規同質景観配分、EN04建物ITEM011用途・規模別部分診断。小さい炭素差とGFA差とを分け、K14を置換せず。EN03細分・K19保留と全燃料CO₂欠測を維持。6経路総量・ラスタ回読・入力SHA不変・Private ZIP/HTML回読一致。図版3点目視済、HTMLブラウザ未検証。報告初版の構文失敗・修正図版の版管理あり。A01/A02/A03再計算なし。
- [Markdown](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/TECHNICAL_REPORT_JA.md)・[HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/TECHNICAL_REPORT_JA.html)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A04_environment_v0.1/RUN_MANIFEST.json)。

## 2026-12-22 ES-M02-A05 v0.1
- A02/A03/PR03訂正版/A04の再利用。22入力メンバー完全一致、105機械チェック、系列別総量、不変SHA、12指標27組合せ392877行。20地点診断候補（真値なし）。Private ZIP/HTML 3件回読一致。Node VM 81組合せ・欠測/クロスウォーク合格、実ブラウザNG（実行環境欠落とfile URL制約）。図版再描画履歴を保存。正式係数・科学的受入・既存Viewerは未変更。
- [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/TECHNICAL_REPORT_JA.md)・[HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/TECHNICAL_REPORT_JA.html)・[計画](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/VALIDATION_PLAN.md)・[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/RUN_MANIFEST.json)。

## 2026-12-22 A05 実用性設計補遺
- ユーザーが四段階検証を承認、授業の原点としてストック＝貯金・フロー＝利息、循環の持続可能性を明示。既存12指標のストック/フロー/負荷の解釈と次工程の提案を [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.1.md)・[図版HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.1.html) に登録。新規計算・係数・重み・閾値採択なし。図版SVG原本保持。HTML実ブラウザ表示未検証。

## 2026-12-22 A05 ストック・フロー図版修正 v0.2
- ユーザー指摘：フローの一部を戻せば蓄積を増やせる。取りすぎるとストック消費・劣化・破壊。通常のフロー利用からストック取り崩しを分離、収支により蓄積変化を説明。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.2.md)・[HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.2.html)・[SVG](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/stock_flow_cycle_v0.2.svg)。旧版保存、実ブラウザ表示未検証、新規計算・係数採択なし。

## 2026-12-22 A05 ストック・フロー図版補遺 v0.3
- ユーザー提供の授業図を参照し、再生可能な供給力と需要、オーバーシュートを別の比較図として追加。原図のGitHub転載なし、出典表示のみ記録（原典未確認）。 [MD](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.3.md)・[HTML](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/STOCK_FLOW_DESIGN_v0.3.html)・[SVG](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/stock_flow_supply_demand_v0.3.svg)。既存計算・係数・採否無変更、正式EF/BC勘定未実施、実ブラウザ表示未検証。

## 2026-12-22 A05/Nexus 範囲決定
- ユーザー決定（2026-12-22）：現段階LIT-ESは地域内部の資産・自然資本・生産／環境サービス・負荷に関するストック・フロー構造の診断と評価の実用性検証に限定。地域外との資源・エネルギー・食料等の流出入、域外依存、負荷移転、相互依存の評価は将来のNexus工程へ移管。地域内供給不足を地域内資本劣化と同一視せず、外部収支を欠測ゼロとしない。正式EF/BC勘定・循環の持続性の実証は今回の受入条件に追加しない。既存指標・原単位・計算・図版は無変更。

## 2026-12-22 ES-M02-A06 v0.1
- A05の6メンバー完全一致再利用、64×27プロフィール、1,024面積クロス表、204機械検証。GH50/75両候補保持、科学的採択なし。独立検証用20候補（真値未取得）。Private ZIP/HTMLをLibrary回読しSHA-256一致。図版5点、Markdown、図版入りHTML、実行コード、設定、manifest、実行ログ、前版図の保存。Chromium実行失敗127を記録、実ブラウザ表示保留、静的リンク検査合格。元データを改変せず、Nexus・域外勘定保留。 [manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A06_stock_flow_profiles_v0.1/RUN_MANIFEST.json)。

## 2026-12-22 ES-M02 A01〜A06 中間棚卸し v1.0
- 現行8 ZIP・9 HTML、17件80,688,188 bytes、ZIPメンバー延べ290を調査。既存のdelivery・従前Library回読コピーをGitHub現行manifest SHAと全件照合、現在Libraryファイル名・サイズ確認、8 ZIP CRC合格。既存ファイルの再ダウンロード・Mac/Drive実機調査・ブラウザ実描画なし。再計算0。既存6図版を原本と同一で抽出、MD・埋込み図版HTML・実コード・設定・ログ・manifest・索引を新規保存、Library新規2件の回読一致。既存課題IDは変更せず、次工程は独立参照検証。 [manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_checkpoint_v1.0/RUN_MANIFEST.json)。
## 2026-12-22 ES-M02-A07 v0.1
- A03既存分母と市町コードでPR05/06補完。8候補の分子・分母は公式統計から抽出、初回工業表空白解析失敗を修正・記録。12系列の全分母・保存則、4バンド回読、入力SHA不変、非公開Library2点回読一致。図版HTML静的合格、実ブラウザHOLD、科学的採否HOLD。 [報告](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A07_completion_preflight_v0.1/TECHNICAL_REPORT_JA.md)。
- GitHub A07成果・台帳29ファイルはコミット `7acf2f8d1c808f6bf9ad44d1545e6c30ef553acd` でblob/content全件一致。main移動成功後manifest・候補表・所在・監査台帳を既定ブランチで再確認。
## 2026-12-22 ES-M02-A08 v0.1
- 既存格子・A04電力・A03訂正・K14を再利用。2015国勢調査第8表・境界公表原典からEN03新規配分、K14全31ゾーン一致、6系列・6バンド保存／回読PASS。EN04は電力のみFY2015供給者仮定換算。PR03は2015原典4市町施設野菜面積Xを確認し残差HOLD・参考上限非採用、秘匿逆算なし。初回境界検索パラメータ修正・KEY_CODE探索失敗を記録。非公開Library2件回読一致、実ブラウザHOLD。 [報告](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A08_remaining_candidates_v0.1/TECHNICAL_REPORT_JA.md)。
- A08成果・台帳34ファイルをコミット `743a4dfdc67b6a56873bd447c8952723ba0e9162` のblob SHA・内容で全件一致。main移動成功後manifest・PR03監査・所在・監査台帳の回読一致確認。

## 2026-12-22 ES-M02 DM01 result catalog v2.0
- 基準コミット `9821afb65150e60a8184344e0509d923d2f0dbb6`。A01〜A08既存21成果＋管理2成果の登録SHA/既回読コピー一致・ZIP CRC、418メンバーSHA、12指標36行・81旧系列行・参照35件、SQLite integrity/NULL2行PASS。上流再計算なし。旧Library今回の新規回読なし。
- 新規Library ZIP/図版HTMLの実保存・回読双方byte_equal（SHAはmanifest）。公開MD/HTML・図版原本・コード・設定・ログ・入力manifestと横断台帳を登録。科学的正式承認なし、実ブラウザ未確認。
- 成果・台帳33ファイルをコミット `025f9754e6c6064345d706587f1f6901a083d54b` のblob SHA・内容で全件一致、main更新成功、manifest・索引・所在・監査・README再回読一致。 [検証記録](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_result_catalog_v2.0/GITHUB_READBACK.json)。

## 2026-12-22 ES-M02-EV01 v0.1
- 基準 `5995e0ce5842a957776d645bc6ae7e65d60b2ee3`、既存成果4 ZIPのSHA・member・分類ID照合。1,152行・92技術チェック合格。上流再処理なし、独立受入なし。8知識候補、5私的図版、公開概念図、図版MD/HTML、原本、スクリプト、設定、ログと判断記録を保存。初回図版の文字警告を版付き描画修正で解決。実ブラウザ未確認。新規Library HTML/ZIP取得し直し完全一致。公開台帳は原本と実数値を転載しない。
- 31ファイルをコミット `eaca6538d04930b3ba8bd0060236162c166b71d4` のblob SHAと内容で全件照合、main更新成功・選択6ファイル再回読一致。[回読証跡](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/GITHUB_READBACK.json)。

## 2026-12-22 EN03 125mメッシュ改善候補（ユーザー判断）
- 2015/2020国勢調査125m参考表ZIPと項目PDFの計4原本を受領。PDF定義・ヘッダ・ZIP CRC・提供ファイルSHAのみ確認し、[受領メタデータ](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/EN03_125M_REVISION_CANDIDATE.json)と関連台帳に登録。Library既存原本を再入庫せず、公開原本転載なし。
- 全検証後の見直し方針決定までHOLD。空間処理・統計集計・メッシュ変換・原単位採用・既存計算変更を一切行っていない。EN03現行A08/EV01は凍結。
- 受領索引と関連台帳8ファイルのコミット `9113246b6db773775087b803bc63480a34818b80` を全ファイル内容・blob SHA回読一致、main更新および受領索引・所在・OPEN_ISSUES再回読一致。

## 2026-12-22 EV01-F03 解釈訂正
- 人間判断により、水田の炭素ストックと年間吸収は現行原単位・対象設定上の結果と明示。計算・原単位・既存報告は変更なし。[解釈追記](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/INTERPRETATION_ADDENDUM_v0.1.1.md)。

## 2026-12-22 EV01-F01/F08 解釈追記
- 人間との検証対話：商工業原単位の常識的妥当性と地域用途面積構成、農住混合と住宅集積型の商業代理差の分母への依存、居住機能の別義を区別して[記録](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/INTERPRETATION_ADDENDUM_v0.1.2.md)。数値・原単位・上流処理不変、独立検証保留。

## 2026-12-22 ES-M02-EV02 v0.1
- 基準 `399bdfe75f6f6e3a77bc32f3aaaa30ee31903b00`。既存成果5 ZIPと表示原本のSHA照合、14,519行・512分布・18診断対照組・32固有ポリゴン。85機械チェック＋8 GIS表示チェック、WKB・CRS一致。図版8点と公開SVG、MD/HTML、実コード・設定・manifest・ログを保存。図版埋込とリンク静的照合、実ブラウザ未検証。Private ZIP39ファイルCRC/SHA・Libraryの2ファイル回読一致。公開は手法・知識候補のみ、非公開原本・数値・地図なし。
- 9知識候補は科学採用前、独立判読32件は未実施。H27は推定入力、2015/2017時点差を区別。比較選択は極端対照で無作為標本ではない。125m・元計算・係数・分類は凍結。[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV02_within_class_contrasts_v0.1/RUN_MANIFEST.json)。
- 31ファイルのコミット `4b3355f97d3ab55af10fb5787d32ab7b454adae5` を全件blob SHA・内容回読一致、main更新成功・選択6ファイルmain回読一致。[回読証跡](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV02_within_class_contrasts_v0.1/GITHUB_READBACK.json)。

## 2026-12-22 ES-M02-EV03 v0.1
- ユーザーのEV01/EV02中間判断：大きなミス・常識に反する説明不能な結果は見つからず。独立精度受入ではない。
- 基準 `b24f83602604539b9976f5560ceeac5f4bdcdb95`、EV01/EV02 ZIP SHAとmember照合。14,519ポリゴン、32型・252関係・256分解・36対照役割、393機械チェック。既存値不変、125m未使用、科学的受入保留。図版6PNG目視、循環SVG XML・埋込原本一致。初回markdown依存欠落/CJK警告を解決、描画v0.1.2を採用、試行はPrivate ZIPに保管。実ブラウザ未確認。51ファイルCRC/SHA検証・2Library回読一致。公開は手法、コード、知識候補、概念図のみ、非公開原本数値なし。[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03_tradeoffs_v0.1/RUN_MANIFEST.json)。
- 33ファイルコミット `e8f2a907ffc25a0835f2314989a36f7e40ccafad` 全件blob SHA・内容回読一致、main更新成功・選択6ファイルmain回読一致。[回読証跡](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03_tradeoffs_v0.1/GITHUB_READBACK.json)。

## 2026-12-22 ES-M02-EV03A
- EV03人間解釈：地価代理と炭素蓄積の負の関係は自然機能・商業機能の分化として理解可能、因果的対立・独立検証とは区別。
- ユーザー要請で農業の地価×生産代理を追補。EV02/EV03固定ZIP・権限内member SHA照合、47機械チェック、4PNG目視と概念SVG静的埋込、実ブラウザ未検証。4知識候補、既存計算・係数・125m変更なし。旧畑作部分適用、一定原単位相関未定義。Private ZIP26 member CRC/SHA＋2Library回読完全一致。公開はコード・設定・知識候補と概念のみ。[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03A_agriculture_v0.1/RUN_MANIFEST.json)。
- 28ファイルコミット `c57cb139cc55d0dced3383e408b278564c8df3b3` 全件blob SHA・内容回読一致、main更新成功・選択6ファイルmain回読一致。[回読証跡](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03A_agriculture_v0.1/GITHUB_READBACK.json)。

## 2026-12-22 ES-M02-EV-DM01 v1.0
- 人間決定：EV01–EV03Aの説明可能性検証を一区切り、総括を先行。重大な説明不能結果なしとの中間判断であって独立精度・科学採用ではない。原計算、係数、分類、価格面、125mは変更なし。Viewer事前シナリオ＋オンザフライの併用を承認、EV04未着手。
- 基準 `5234f8c113870fac6e8c4735da8d1871f5e76d8b`。4登録済みPrivate ZIP/HTML SHA、元報告・図版25原本・28候補を67照合。既存617機械＋8GISは延べ数。16人間判断、10改善候補、元コミット・コード参照を版付き整理。総括MD＋図版入り自己完結HTML、25元図版、内部アンカー静的検証。61member CRC/SHA・2 Library回読一致。実ブラウザ・独立精度未確認。公開は方法と索引・判断・概念図、私的原本やROI数値は掲載なし。[manifest](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/RUN_MANIFEST.json)。
- 34ファイルコミット `5111c07b5ad0a2d8e295d20ffd7283a610058751` 全件blob SHA・内容回読一致、main更新成功・選択9ファイルmain回読一致。[回読証跡](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/GITHUB_READBACK.json)。

## 2026-12-22 EV-DM01 表示名判断 HD17
- ユーザー決定：PR-03表示名を「露地畑作」のみに統一、暫定等は係数DBの状態メタデータで管理。既存ID・係数・原報告は凍結。EV04未実装。[追記](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/INTERPRETATION_ADDENDUM_v1.0.1.md)。

## 2026-12-22 DM02-1 3層構成と既存資産対応
- ユーザー承認: L1 Tool (GEE / local / Road Price Toolkit)、L2 Core (Data / Knowledge / Coefficient DB / Computation)、L3 Application (Viewer / ES / Nexus)。GEE実体の所在とL2論理管理を分離。
- GitHubのPhase1 GEE Asset Catalog v01、Phase2仕様v0.5、Master Catalog 4演算台帳・専門ES係数台帳を選択的に参照。13行の初期Asset Matrixを作成し、技術報告MD+図版入りHTML+SVG原本を保存。上流再計算なし。GEE/Mac実体直接確認なし、科学的・実ブラウザ受入は未実施。
- [CSV](DM02_Architecture_v0.1/ARCHITECTURE_ASSET_MATRIX.csv) [MD](DM02_Architecture_v0.1/TECHNICAL_REPORT_JA.md) [HTML](DM02_Architecture_v0.1/TECHNICAL_REPORT_JA.html) [SVG](DM02_Architecture_v0.1/LIT_3L_ARCHITECTURE.svg)。既存内容・既存台帳行の削除・上書きなし。DM02-2でGEE ScriptsとPhase2 operationsの選択的照合を行う。


## 2026-12-22 DM02-2 計算コード所在棚卸し v0.1
- GitHub noteのPhase1 6 scriptsディレクトリの64実ファイル、Phase2 scriptsの36実ファイル、合計100ファイルをContents APIから取得し、パスとGit blob SHAを記録。GEEとMacの実体実行・独立SHA256・Runログを検証したわけではない。
- [登録CSV](DM02_Computational_Inventory_v0.1/CODE_LOCATOR_REGISTER.csv)、[報告MD](DM02_Computational_Inventory_v0.1/TECHNICAL_REPORT_JA.md)、[図版HTML](DM02_Computational_Inventory_v0.1/TECHNICAL_REPORT_JA.html)、[図原本](DM02_Computational_Inventory_v0.1/DM02_2_CODE_INVENTORY.svg)。既存資産・計算結果の再実行／変更なし。Phase1のGEE Code EditorとPhase2 Mac operationsの未登録全数は継続HOLD。


## 2026-12-22 DM02-2 v0.2 代表計算6件のコード・証跡照合
- GitHub原本からP1-03e景観分類監査、P1-04d1構成/多様性、P1-04d2隣接、P2-07e1ローカル多様性再現、P2-07e6任意領域、P2-07f1 MapLibre生成コードを確認。P1-03e監査PASSとP1-04e1統合監査PASSの歴史的報告を回読。GEE実体、Mac実行、当時Export実行完了の全履歴は独立確認していない。
- 同一演算方法に複数実装があること、Phase2 Shellの内包Python/JSを単体Shellだけで管理しないことを設計課題として抽出。上流計算再実行なし、正式Computation台帳への未検証昇格なし。
- [6工程CSV](DM02_Computational_Inventory_v0.1/REPRESENTATIVE_LINEAGE_GAPS.csv)・[MD](DM02_Computational_Inventory_v0.1/REPRESENTATIVE_LINEAGE_REPORT_v0.2.md)・[図版HTML](DM02_Computational_Inventory_v0.1/REPRESENTATIVE_LINEAGE_REPORT_v0.2.html)・[SVG](DM02_Computational_Inventory_v0.1/REPRESENTATIVE_LINEAGE_DIAGRAM_v0.2.svg)。


## 2026-12-22 DM02-2 v0.3 計算資産の再現性証跡
- 既存Phase1 P1-03e/04e1監査JSON、Phase2 Technical Report III v1.1/IV、ENV-07e1実行ログ・summary・生成コード保存所在、ENV-07f1既存buildログと利用者ブラウザ合格記録を選択回読。6工程の過去証跡と未確認を分離して登録。P1-03eのExportタスク生成時点は登録保留だが後続Asset Catalogに登録記録あり（時系列として併記）。
- 過去のPhase2 07e1–07e4比較96,624行・1,792,075属性・不一致0は歴史的成果であり今回再実行していない。Mac現在環境・GEEライブ・新規DM-T08/T09試験、科学的受入はHOLD。変更・再計算なし。
- [証跡CSV](DM02_Computational_Inventory_v0.1/REPRODUCIBILITY_EVIDENCE_MATRIX_v0.3.csv)、[MD](DM02_Computational_Inventory_v0.1/REPRODUCIBILITY_EVIDENCE_REPORT_v0.3.md)、[図版HTML](DM02_Computational_Inventory_v0.1/REPRODUCIBILITY_EVIDENCE_REPORT_v0.3.html)、[図原本](DM02_Computational_Inventory_v0.1/REPRODUCIBILITY_EVIDENCE_DIAGRAM_v0.3.svg)。


## 2026-12-22 DM02-3 Method–Implementation整理 v0.1
- Script208・Run175・Workflow37・Computation76行の現行台帳を選択検索し、Phase1/2代表工程の既存ID該当なし（履歴行を含む、全面のID体系受入ではない）。共通Method4候補、Viewer packaging Workflow1候補、GEE/LocalのImplementation関連7行を保存。既存ES計算台帳は不変。
- 多様性のGEE/Local、隣接4近傍のGEE/Localの対応を提案。GEEライブとMac実再実行は未確認、正式Methodへの昇格は保留。凍結データ・コードの再実行なし。
- [Method CSV](DM02_Computational_Inventory_v0.1/METHOD_CANDIDATES_v0.1.csv)・[実装関係CSV](DM02_Computational_Inventory_v0.1/METHOD_IMPLEMENTATION_LINKS_v0.1.csv)・[MD](DM02_Computational_Inventory_v0.1/METHOD_ARCHITECTURE_REPORT_v0.1.md)・[HTML](DM02_Computational_Inventory_v0.1/METHOD_ARCHITECTURE_REPORT_v0.1.html)・[SVG](DM02_Computational_Inventory_v0.1/DM02_3_METHOD_IMPLEMENTATION.svg)。


## 2026-12-22 DM02-3 v0.2 Phase役割境界・共通資産と固有Method
- ユーザー承認：Phase3はPhase2と計算・研究上の性質が異なる。計算資産の低重複を管理欠落と見なさず、共通Core（Data/Knowledge/原単位/Computation）の契約・依存関係を管理し、ES固有Method・シナリオを独立維持する。Phase1とPhase2の同種演算の共通Method検討とは別の問題と明確化。
- [Phase境界CSV](DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_MATRIX_v0.2.csv)、[MD](DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_REPORT_v0.2.md)、[図版HTML](DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_REPORT_v0.2.html)、[SVG](DM02_Computational_Inventory_v0.1/PHASE_BOUNDARY_DIAGRAM_v0.2.svg)を追加。新規解析、再実行、正式Method/Script/Run変更なし。次はCross-phase Interface Matrix。

## 2026-12-22 DM02-4 共通インターフェース契約 v0.1
- 横断仕様v0.7、Phase境界v0.2、Data/Dependency/ES専門指標・原単位台帳を選択照合し、13インターフェース・10事前検証ゲートを設計。既存の原単位IDやPhase1/2/3資産、正式計算台帳は変更なし。Python/GEE/路線価Toolの実行、API/Viewer実装、GIS再計算なし。
- L1 ToolからL2 Dataへの資産登録、L2 Data/Knowledge/原単位DB/ComputationのID連携、L3 Viewerの基準シナリオとoverride分離を提案。GEE現行実体、路線価通貨倍率、係数科学承認、ブラウザ実機は引き続きHOLD。
- [Interface](DM02_Interface_Contracts_v0.1/INTERFACE_MATRIX_v0.1.csv) [Gates](DM02_Interface_Contracts_v0.1/GATE_REGISTER_v0.1.csv) [MD](DM02_Interface_Contracts_v0.1/TECHNICAL_REPORT_JA.md) [図版HTML](DM02_Interface_Contracts_v0.1/TECHNICAL_REPORT_JA.html) [SVG](DM02_Interface_Contracts_v0.1/DM02_4_INTERFACE_ARCHITECTURE.svg)。


## 2026-12-22 DM02 Knowledge-centered AI Dialogue 上位原則
- ユーザー判断：GeoAIはボトムアップ表現学習とトップダウン経験学習を統合し、地理的目的・認知・経験が問題設定と方法選択を方向づける。LITは結果を表示するだけでなく、対話を通じて問い・分析・解読・反例検証・人間判断・知識更新を実現する。
- [MD](DM02_Knowledge_Dialogue_Principles_v0.1/DESIGN_PRINCIPLE.md) [図版HTML](DM02_Knowledge_Dialogue_Principles_v0.1/DESIGN_PRINCIPLE.html) [SVG](DM02_Knowledge_Dialogue_Principles_v0.1/DUAL_LEARNING_DIALOGUE.svg)を新規保存。L1/L2/L3・既存DM02-4契約の拡張方針とし、Knowledge CoreとAI Dialogue Engineは分離。計算資産、原単位DB、既存Viewerは変更なし。AI対話の実装・ブラウザ受入は未実施。


## 2026-12-22 DM02-5 最小AI Dialogue設計 v0.1
- Phase2 Ontology READMEおよび技術報告II・Knowledge Coreの既存状態と、Knowledge-centered AI Dialogue原則、DM02-4契約を選択照合。薄いDialogue Adapterを介しViewerと既存Coreを再利用。6対話インターフェース・7最小受入試験を設計し、MD・図版HTML・独立SVGを保存。
- 自動的な知識承認・全会話保存・複数Agent・グラフDB移行・サーバー新設を初期対象外とする。既存Phase2/Phase3資産・コード・原単位・数値の変更なし。新AI実装・実ブラウザ試験なし。
- [対話契約](DM02_AI_Dialogue_Minimal_v0.1/MINIMAL_DIALOGUE_CONTRACT_v0.1.csv) [受入試験](DM02_AI_Dialogue_Minimal_v0.1/ACCEPTANCE_PLAN_v0.1.csv) [MD](DM02_AI_Dialogue_Minimal_v0.1/TECHNICAL_REPORT_JA.md) [HTML](DM02_AI_Dialogue_Minimal_v0.1/TECHNICAL_REPORT_JA.html) [図原本](DM02_AI_Dialogue_Minimal_v0.1/MINIMAL_DIALOGUE_ARCHITECTURE.svg)。


## 2026-12-22 DM02-5 Pilot A 非破壊Context接続試作
- Phase2 Viewer's `cellAt` がrow/col・attrsを返し、map clickでselectすること、および07c5の許可されたPROFILE_MEAN_V01照会・07c1の知識辞書を元コードで確認。独立ES ModuleとしてcontextFromCell / prepareResearchNoteと単体試験を保存。原Core/Viewerへの適用・再計算なし。
- [ESM](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/dialogue_context.mjs) [test](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/test_dialogue_context.mjs) [MD](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/TECHNICAL_REPORT_JA.md) [HTML](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/TECHNICAL_REPORT_JA.html) [SVG](DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/CONTEXT_FLOW.svg)。保存は常にdraft/persist:false。Node実行は未実施（作業環境からGitHub raw取得不可）、既存ブラウザ統合・AI API接続・知識DB書込みはHOLD。


## 2026-12-22 DM02-5 Pilot B：Read-only Knowledge lookup
- 07c1 Knowledge SQLite class_dictionary / indicator_dictionary / class_indicator_candidate / source_document、07c5 allowlisted照会規則を照合。Pilot Aの選択セルContextから3階層分類・指標メタデータ（上限20）・未検証候補を安全に返すstandalone Python+unittest fixtureと、MD・図版HTML・SVGを作成。
- SQLiteはmode=ro、query_only、固定SQL＋バインド変数。既存正本への書込なし。Python fixtureテストはファイル保存済みだが実行結果未確認（実行環境でGitHub rawを取得できず）。本体ViewerやGEE/LLMへの接続は未実施。
- [コード](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/knowledge_lookup.py) [試験](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/test_knowledge_lookup.py) [報告](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/TECHNICAL_REPORT_JA.md) [HTML](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/TECHNICAL_REPORT_JA.html) [SVG](DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/KNOWLEDGE_LOOKUP_FLOW.svg)。


## 2026-12-22 DM02-5 Pilot C：説明パケット
- Pilot A ContextとPilot B Knowledge resultのsite/grid/classification version/Z03/分類コードを照合し、元辞書を科学的因果説明と混同せず、根拠ID・出典・候補状態・次の検証事項を扱う独立`explanation_packet.py`を追加。
- 合成fixtureの単体試験5件は隔離ローカルPythonでPASS（根拠なしの保留、明示証拠保持、不一致拒否、候補不正承認拒否、出典欠落拒否）。実DB/Viewer/AIの統合や科学的正確性は未検証。知識DB書込・上流再計算なし。
- [コード](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/explanation_packet.py) [テスト](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/test_explanation_packet.py) [MD](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/TECHNICAL_REPORT_JA.md) [図版HTML](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/TECHNICAL_REPORT_JA.html) [SVG](DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/EXPLANATION_GATE.svg)。


## 2026-12-22 DM02-5 Pilot D：合成縦断契約とモバイル運用
- Phase2 Knowledge正本の既存所在 ~/LIT_Environment_Backup/ENV-07c5_20261217_204548_8Dr0i2/lit_fujisawa_knowledge.sqlite、記録SHA6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd を既存Catalog/報告で照合。現在のMac実体へは接続不可。Driveで同名探索は該当なし。
- Pilot Aの契約と同形式の合成Context、Pilot B辞書検索、Pilot C説明制限を結ぶrunnerを新規保存。合成データ試験は実Mac/JS/AI縦断試験の代替ではない。ユーザーはスマートフォンから対話中のためMac操作・ブラウザ実機を要求せずHOLD。
- [Runner](DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/vertical_pilot.py) [MD](DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/TECHNICAL_REPORT_JA.md) [HTML](DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/TECHNICAL_REPORT_JA.html) [SVG](DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/VERTICAL_FLOW.svg)。新規実データ演算なし。


## 2026-12-22 DM02-6 Conversational Viewer UX
- 既存Viewer中心に三領域（地図・選択Inspector・AI研究対話）で構成するUXを設計し、4段階操作・モバイル下部シート・科学的判断の保留/保存を明文化。
- 図版入りHTML、MD、SVGを保存。既存Viewer、Mac Knowledge DB、GEE、原単位、正式Runを変更せず、実装・実ブラウザ・AI統合はHOLD。
- [設計](DM02_Conversational_Viewer_UX_v0.1/UX_SPEC_JA.md) [HTML](DM02_Conversational_Viewer_UX_v0.1/UX_REPORT_JA.html) [SVG](DM02_Conversational_Viewer_UX_v0.1/VIEWER_DIALOGUE_WIREFRAME.svg)。


## 2026-12-22 DM02-6 AI対話UI の追認
AI対話は一つの機能群で統合し、画面に表示するA〜Dを固定モードでなく選択可能な質問ヒントとして扱う。自由質問を優先し、会話中の分析目的の転換を許す。内部Pilot A-Dとは区別。UX設計資料MD・HTMLへ追記。既存ViewerやCoreの実装変更なし。

## 2026-12-22 DM02 五つの連動表現の基本設計決定
- ユーザー明示採用：地図／図表／知識グラフ／解釈／根拠・履歴を共通研究Contextで相互連動。単独の五画面並列としない。KGの正本はKnowledge Core、AIは利用者、Viewerは必要部分を表現。
- [MD](DM02_Linked_Representation_v0.1/DESIGN_DECISION_JA.md) [HTML](DM02_Linked_Representation_v0.1/DESIGN_REPORT_JA.html) [SVG](DM02_Linked_Representation_v0.1/FIVE_LINKED_REPRESENTATIONS.svg)を新規記録。既存原単位・計算・Phase2 Viewer・DBの変更なし。実装・Mac・ブラウザ受入はHOLD。


## 2026-12-23 Phase3-6 P6-02 設計草案
- 既存ESのREADME/指標/45登録値/249研究候補/12移転プロファイル/既存SQLiteビルダーとMaster Catalogの規程を選択参照。新たな係数計算・原DB更新は実施していない。
- 原単位管理の6機能、由来・検証・採否・公開の4独立状態、用途別human approval、地域移転、baselineに対するoverride、版付き影響解析、P6-C01〜C12試験案を作成。
- 成果：../specifications/LIT_Phase3_P6-02_Coefficient_Governance_v0.1/TECHNICAL_DESIGN_JA.md、TECHNICAL_DESIGN_JA.html、COEFFICIENT_GOVERNANCE_FLOW.svg。既存LIT-ES v1.0-rc1、45件、249件、計算結果を保持。実ブラウザ・科学的受入試験は未実施。


## 2026-12-23 P6-03 KG設計v0.1
- P6-02 v0.2、DM02連動表現、DM02 Pilot D、横断仕様v0.7を照合。既存Knowledge Coreを差替えず、Node/typed Edge/Evidence/Scope/Decisionの最小契約を設計。
- EN03/EN04/PR03を段階的Pilot対象とし、P6-K01〜K10を受入試験案として記録。実際のDB読込・科学的受入・browser試験は未実施。既存資産・係数・結果に変更なし。
- 成果: ../specifications/LIT_Phase3_P6-03_Knowledge_Graph_v0.1/DESIGN_JA.md、DESIGN_JA.html、KNOWLEDGE_GRAPH_ARCHITECTURE.svg。


## 2026-12-23 P6-03 EN03 K1 構造照合
- GitHubのINDICATOR_CATALOG、COEFFICIENT_VALUE_REGISTER_BASELINE、EN03_125M_REVISION_CANDIDATE、ES-M02-A08報告を参照し、10項目の読取専用構造整合確認PASS。これはMacのKnowledge SQLite・AI・実Viewer・元ZIP・科学的精度の試験ではない。
- EN03原単位2.38 t-CO₂/世帯/年（2023）、世帯資料2015（小地域）・2015/2020（125m候補）、地域・母集団・年次差を説明。125m候補はHOLD、既存A08/EV01と原単位正本変更なし。
- 保存: ../specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.1/（MD/図版HTML/SVG/チェックJSON）。


## 2026-12-23 P6-03 EN03 Mission K1 v0.2
- 元CSV/JSONの登録状態（2023 2.38t-CO₂/世帯/年、2015小地域/125m原資料2015・2020HOLD）を参照して、読取専用EN03説明パケットPythonソース、隔離テスト11件、技術報告MD/図版入りHTML/SVG/判定JSONを保存。
- GitHubコード回読と静的11チェックPASS。実Pythonテストはraw GitHubのDNS解決失敗により未実行であり、コード稼働PASSとはしていない。既存DB、係数、GIS、K14/A08/EV01計算成果を変更しない。次は同一コードの隔離実行とDM02へのアダプタ接続。


## 2026-12-23 P6-03 K1 v0.2 Python実行追補
- ネットワーク制約を避け、GitHubの本体ソースとGit blob SHA一致の隔離配置コードをPython実行。合成fixtureによる11/11ユニットテストPASS。
- テスト用スクリプトは再構成版であり、GitHub版のテストファイルとはblob SHA不一致。したがってGitHub上のテストスクリプトそのものの実行受入とは区別する。
- 結果は仕様フォルダのPYTHON_EXECUTION_RECEIPT_v0.2.jsonに保存。Mac本体Knowledge/Viewer/AI/元125mには未接続。既存資産・正式データの変更なし。


## 2026-12-23 P6-03 EN03 Pilot K1 v0.3
- 既存DM02 Pilot B/C、EN03 v0.2本体コードとP6-02、P6-03仕様を選択参照。既存のclass_indicator_candidate（景観候補）をEN03原単位適用の証拠とみなさず、別正本のまま説明パケットで結ぶAdapterを新規作成。
- Python合成SQLite/APIスタブ試験11/11 PASS。GitHubコード・試験コードのGit blob SHAは実行コピーと同一。既存DM02実関数・Mac Knowledge SQLite/Viewer/AIは未実行。正式承認や125m計算なし。成果は specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.3/ に保存。


## 2026-12-23 P6-03 K1 v0.4
- 既存DM02 Pilot B/C、EN03 Mission Packet v0.2、K1 Adapter v0.3のGit blob SHA一致を確認したローカル実関数を結合し、合成SQLite/CSV/JSONの隔離試験11/11 PASS（0.108秒）。実Mac正本、実Viewer、AIモデルは未接続。
- 既存資料の変更なし。実行原テストスクリプトは隔離コンテナ側、GitHubには技術報告・図版・実行メタデータを登録。再現用スクリプトの同一版GitHub登録は継続課題。
- 成果：specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.4/。


## 2026-12-23 P6-03 EN03 K1 v0.5
- Mac実DB受入用のread-onlyランナーを新規作成（既存DM02 B/C、EN03 v0.2、K1 v0.3をREUSE）。歴史的Knowledge SQLite所在とSHAを既存DM02 Pilot Dから確認、現物未確認をHOLDとして区別。
- 隔離合成fixtureでランナー同等ローカル版6/6テストPASS。GitHub登録コードの実行同一性は未確定。実Mac SQLite、実Viewer Context、原単位完全系譜の受入未完。成果：specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/。既存DB・EN03計算・125m候補不変。


## 2026-12-23 P6-03 K1 v0.5 Mac実機確認 第一段階
- ユーザーがMac上の既存`lit_fujisawa_knowledge.sqlite`の存在・208K・12/17 20:45・SHA256をターミナルで提示。既存DM02登録SHAとの文字列一致PASS。ユーザー報告を受けた照合であり、こちらが直接Mac現物を取得した意味ではない。
- 証跡：specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_USER_SHA_ATTESTATION_20261223.json。次は既存テーブル・行数・read-only照会の検証。既存DB不変。


## 2026-12-23 K1 v0.5 Mac内部schema確認
- ユーザー提示のMac read-only SQLite結果を受領。PRAGMA integrity_check=ok、class_dictionary=30、indicator_dictionary=85、class_indicator_candidate=1275、source_document=4、SHA before/after一致。実体DBの変更なし。
- 証跡：specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_USER_SQLITE_SCHEMA_ATTESTATION_20261223.json。科学的承認・実lookupは別判定。


## 2026-12-23 P6-03 K1 v0.5 Mac実Knowledge Core検索
- ユーザー実行結果：GitHubのknowledge_lookup.py Git blob SHA照合後、Mac上の実SQLiteへread-only lookup成功。AE大3、中2、細22、候補8件すべてunverified_candidate、原典文書4、DB前後SHA不変。実セル選択なしの診断Contextのため空間対応・ES16区分・EN03統合は未確認。
- 証跡：specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_REAL_LOOKUP_ACCEPTANCE_20261223.json。既存DB・原単位・GIS計算は不変。


## 2026-12-23 P6-03 K1 v0.5 実Mac縦断接続受入
- ユーザーMacターミナル出力：git sparse clone後、既存Mac Knowledge SQLite＋実ES係数台帳＋DM02 B/C・EN03 v0.2・K1 adapter v0.3・runner v0.5でPASS_READ_ONLY_CONTEXT。AE 3/2/22、候補8、EN03=2.38 t-CO₂/世帯/年、5警告、cross_model_relation=not_established、SQLite SHA不変、AI/書込み無し。
- 本試験は診断Context（実Viewerセル/Z03なし）。AE景観15とES用土地利用景観16のCrosswalk、実Viewer、独立科学的検証はHOLD。ユーザー提示ログに基づく受領でありAIによるMac直接操作ではない。
- 保存：specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/MAC_REAL_INTEGRATION_ACCEPTANCE_20261223.json、MAC_INTEGRATION_ADDENDUM_20261223.md/.html、MAC_INTEGRATION_FLOW_20261223.svg。


## 2026-12-23 LIT 1 AE15 と LIT-ES土地利用景観16の区別
- ユーザー明示決定を反映。従前の「15/16が新旧版」という説明を撤回。異なるClassification Systemとして管理し、未承認Crosswalkの自動対応を禁止する。
- 仕様・図版：specifications/LIT_Phase3_Classification_System_Decision_v1.0.md/.html/.svg。既存P6-01/P6-03文書の曖昧表記は追補で訂正、履歴保存。コード・DB・評価成果への変更はなし。


## 2026-12-23 P6-04 Viewer Context設計 v0.1
- DM02のViewer UX/5連動表現、P6-01 Data Core、AE15／ES16分類体系正式決定とP6-03実Mac診断試験を選択照合。
- site・selection・空間単位・分類system/version/code・時点・係数/Scenario・evidenceを共通Contextで連携する契約と受入試験P6-V01〜07を設計。既存MapLibre/DB/係数/GISは不変。実ブラウザ・実セル選択・15→16 Crosswalkは未実施。
- 成果: specifications/LIT_Phase3_P6-04_Viewer_Context_v0.1.md/.html/.svg。


## 2026-12-23 P6-04 選択Context Adapter v0.1
- note Phase2 ENV-07f1 MapLibre v1.1のクリック・cellAt・select・classification参照を選択照合（既存コード無変更）。
- 独立JSモジュールとNode.jsテスト15件、図版HTML・SVG・検証記録を作成。合成metadata/hitで15/15 PASS、GitHub保存blobとのSHA一致。実Viewer表示・ブラウザ実機・真の空間CrosswalkはHOLD。
- AE15=LIT 1、土地利用景観16=LIT-ESを独立体系として扱い、クリック位置と10mセル中心は別フィールド。成果：specifications/LIT_Phase3_P6-04_Selection_Adapter_v0.1/。


## 2026-12-23 P6-04 二Viewer構成の設計変更
- ユーザー明示判断：LIT 1＝AE景観15区分ベースの既存Viewer継承、LIT-ES＝土地利用景観16区分ベースの独立Viewerを追加。各Viewer独立、共通Coreは必要な部分のみ共有。単一画面統合を必須要件から除外。
- 旧仕様v0.1は保全し、設計決定v0.2（MD/図版HTML/SVG）を新規登録。既存LIT 1 Viewer・ES診断・原単位DB・Knowledge DB・GISの実体は変更せず。実Viewer連動未検証。


## 2026-12-23 P6-04 ES Viewer既存資産調査 v0.1
- 選択照合：ASSET/DATASET/LOCATION_REGISTER、A02/A05 RUN_MANIFEST、A05 viewer_template.html/技術報告。A05はMapLibreではなくCanvas式独立HTMLで、Z03・GH50/75、12指標・27変種・単位選択・クリック・欠測状態を既に備える。
- REUSE：A05 Viewerコード・評価結果/UI、A02〜A04診断、A06以後のプロフィール。NEW候補：原単位/ScenarioOverrideと統合Core参照。実ブラウザ、Private Library最新バイト、科学的承認は未確認/HOLD。LIT1は不変。
- 成果：specifications/LIT_Phase3_P6-04_ES_Viewer_Reuse_Audit_v0.1.md/.html/.svg。旧版上書きなし。


## 2026-12-23 P6-04 ES Viewer地図基盤設計の修正 v0.3
- LIT 1 MapLibreの既存地図操作・セル選択・Z03/InspectorをLIT-ESへほぼ継承し、ベース地図のみES土地利用景観16区分に置き換える。LIT1を変更しない独立アプリ方針は維持。
- A05 Canvas ViewerをベースViewerとして使う先の提案を修正し、A05は12指標/比較/診断値状態UIの再利用に限定。A02のGH50/GH75正式採用は未承認。旧記録は履歴保存。
- 仕様：specifications/LIT_Phase3_P6-04_ES_MapLibre_Inheritance_v0.3.md/.html/.svg、設計のみ・実機未受入。


## 2026-12-23 P6-04 LIT1→ES機能53件の証拠別比較棚卸し
- GitHubソース照合：07f1 MapLibre生成実コード、ブラウザ7項目受入、正式Phase2 v1.0限定受入、技術報告II–IVの数値演算、ES A02/A05/A06マニフェストとA05 Viewer実コード。設計仕様と実装/受入を峻別。
- 53件CSV台帳でREUSE（ソース/方法/部品）、RECOVER（未回読のrelease/Private Library）、UPDATE（ES16へ変更）、NEW、HOLDに分類。A05 Canvasは地図ベースにせず評価UIを回収。07f2/07f3/正式APIは未直接照合でRECOVER優先。
- 成果：specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/{FUNCTION_COMPARISON_REGISTER_v0.1.csv,LIT1_ES_FUNCTION_AUDIT_v0.1.md,LIT1_ES_FUNCTION_AUDIT_v0.1.html,FUNCTION_ARCHITECTURE.svg}。既存正本は無変更。


## 2026-12-23 P6-04 機能比較台帳 F54（GEEレポート出力）追記
- GEE Explorer β v13 `buildReportWorkspace`にZ03小地域レポート・CSV、別HTML `LIT-P1-06b_Report_Print_v04.html`にA4印刷UIを実コードで確認。採用記録はPDF印刷統合延期、CSVダウンロード回帰試験未完を明記。
- Phase2 07f1 MapLibreには該当UIを見いだせず、07f2/07f3・最終Release全実装は未回読。ユーザー目視所見を継承漏れ候補として記録、完全不在は未断定。
- `FUNCTION_COMPARISON_REGISTER_v0.1.csv` 54件へF54 RECOVER追加、図版HTML・MD・SVG追補。既存コード・DB不変。


## 2026-12-23 P6-04 レポートとPDF保留の独立管理
- 研究責任者補足：GEE版ではPDF作成不可のため延期。F54レポート生成・CSV（RECOVER）、F55 PDF出力（NEW_HOLD）に分離、機能比較55件。既存印刷HTMLは正式PDF機能の受入済みとみなさない。既存実装は無変更。


## 2026-12-23 ES-M02-A01 凍結成果の読取専用再確認
- 起動時規程・凍結判断・現行manifest・再利用工程を回読。Library原本ZIP、v0.8.0 ZIP、DM01 HTMLの現物SHA256を登録値と再照合し3/3一致。ZIP CRC 2/2、DBF 13,882行・ROSEN_K文字型10桁・PRJなし、HTML内PNG 3/3原本一致。藤沢市公開仕様・全国地価マップの利用留意事項を再確認。Viewer旧コードの送出はv0.1地図中心、v0.2選択格子属性。実Mac・実ブラウザ・撮影中心実測・正式単位・権利・距離閾値は未確認。A02の並列評価を再利用し新規GIS演算なし。凍結判断に従いA01単独の再実行を終了する方針。[回読再確認記録](../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/RECHECK_RECEIPT_20261223.json)（登録コミット 76cb7b0ff26bb30f24eeba43dffab12a9adc26d8）。


## 2026-12-23 LIT Phase3-6 次期開発工程表 v1.0
- 起動時README/MANAGEMENT_POLICY参照、55機能F01–F55、P6-04 Viewer v0.3、ES-A02/A05既存マニフェストを前提に工程R00〜R11を設計。
- LIT1保全/レポート回収とLIT-ES独立Viewer開発の二系統、共通バックエンドを選択共有。最優先R00は正式Release/API/Private ES資産の実体回収。ES16 MapLibre→A05指標連動を初期M1とし、係数/シナリオ/知識/レポート/PDFは段階ゲート。
- GitHub正本保存：roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/{ROADMAP_v1.0.md,ROADMAP_v1.0.html,ROADMAP_DEPENDENCIES.svg,STAGE_REGISTER.csv}。着手・日程・技術合格・科学的承認は未宣言。既存コード/データ不変。


## 2026-12-23 P6-04 共通シェルと名称決定
- 第4案：共通LIT入口・ナビゲーション＋独立LIT-AE（旧LIT 1）/LIT-ES Viewerを正式採用。初期は通常URL遷移、座標Context受け渡しは後続。
- 設計MD・図版HTML・SVG保存。roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0 のR02N追加（13工程）・追補。旧資産ID/ソース/正式Release不変、実ブラウザ未受入。


## 2026-12-23 横断システム開発仕様 v0.8改訂
- v0.7の原文条項を保持した新規版v0.8を作成。D76–D89のLITシェル・LIT-AE/ES・分類・MapLibre継承・レポート・部分共有・受入を追加、P6-T13–20受入ゲート、55機能/13工程への紐づけ。
- 保存：specifications/LIT_Cross_Phase_Specification_v0.8.md/.html、LIT_Cross_Phase_Specification_v0.8_architecture.svg。実ブラウザ/ES16科学承認/再計算は未実施。Phase2原資料や現行Viewerを上書きしていない。


## 2026-12-23 Agent段階実行・人間検収ゲート
- 研究責任者決定：Agent委任は一括ではなく単一工程ずつ。成果・SHA・実行コード・ログ・HTML原図等の親検証後、人間の明示的ACCEPTまで後続を起動しない。R00の実行は未開始。
- 運用記録：roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/AGENT_STAGE_GATE_v1.0.md/.html/.svg。旧工程表・既存Releaseを変更せず、現行工程ごとに適用。


## 2026-12-23 R00開始・第1次読み取り証拠
- GitHub既存RUN_MANIFESTとの照合：Library内A05完成HTML 2,084,330 bytes / SHA e2a985dc576e49be775b72e46bcaff310acf0bac75b0379b1999da593127f6e9 とA02評価HTML 739,442 bytes / SHA b128bc3a707f97b07a7612cc9aaf42791cbce4df8729c44dd7ecf7125729561b、いずれも**実ファイルから再計算したSHA一致**。ローカルReleaseは直接検査不能につき未実施。
- GitHub：reports/R00_Asset_Recovery_Preflight_v0.1の報告MD・図版HTML/SVG・READBACK_RECEIPT.json。STAGE_REGISTER R00=PARTIAL_READBACK_PASS__REVIEW_GATE_HOLD。外部Agent実行なし、実Mac/ブラウザ実行なし、原本変更なし。次工程R01未着手、人間検収待ち。


## 2026-12-23 R00第2次Library実体回収
- ENV-07f2/07f3 ZIP原バイトCRC合格（159/882）、A02 GIS ZIP SHAとCRC（46）、A05統合評価ZIP SHAとCRC（39）実検査合格。既存原本は無変更。
- 07f2統合カルテUI source、07f3 drawing/UI/API、A02 16区分2案 raster、A05 SQLite/JSON実体をZIPから回収。PDF/CSV UIについて調査したソースには実装未確認。Mac正式Release本体・ブラウザ実動作は未実施。
- reports/R00_Asset_Recovery_Readback_v0.2/にMarkdown/HTML/SVGを登録。STAGE_REGISTER.csvのR00はLIBRARY_ZIP_SHA_CRC_PASS__MAC_RELEASE_HOLD__REVIEW_GATE。R01を開始しない。


## 2026-12-23 R00 Mac release監査コード作成
- R00後続としてMac release/のSHA256SUMS（629）、ファイル630件、Viewer/API/Reportコードを読取専用で検査するPythonスクリプトとMac実行手順を登録。
- 実Macの新規ハッシュ照合は未実施、R00検収未完、R01未着手。コードはGitHubへ保存、原Releaseには書込みなし。


## 2026-12-23 R00 Mac正式Release read-only実測PASS
- ユーザー実Mac端末ログ：R00 verdict PASS、manifest identity True、630物理ファイル、629 SHA照合、failures 0、Viewer候補23、API候補14、レポート候補0。
- JSON保存先：~/LIT_R00_Audit_20261223_115417/R00_MAC_RELEASE_READONLY.json。今回JSON全文は未取得。レポート機能0は特定検索パターンの結果。
- R00報告と工程台帳を更新。状態は技術確認主要ゲートPASS、最終検収待ち。R01未着手。


## 2026-12-23 R01 ES16診断地図成果・非公開Library回読
- R00の研究責任者承認後R01実施。A02 GH50/75 TIFF＋A05 Z03元格子から10m分類bin 2案とWebMercator MapLibre用PNG 2案、16型凡例、108サンプル、地図contract、再現コードを新規版として生成。入力ZIPはSHA一致、元データは無変更。
- 出力PRIVATE ZIP 336994 byte SHA f7818fc14f429540cdf021c5b59d0bfe5c9d0e3b4f34d028ecc6d9bb84eb2009、Library `/LIT_R01_Private/` へ保存しByte等価読み戻しPASS。ASSET_REGISTER/LOCATION_REGISTER/DATASET_REGISTERに資産ID LIT-P3-ES-R01-MAP-001と派生D01-D03を登録。GitHubにMD・図版HTML・SVG、私有GIS PNG本体は非公開。
- R01=STATIC_DATA_PASS__LIBRARY_READBACK_PASS__DIRECTOR_GATE、GH50/75科学承認なし、R02 MapLibre実ブラウザ未実装・未受入。研究責任者検収待ち。


## 2026-12-23 R02 ES16独立Viewer静的実装・非公開保存
- 研究責任者のR01→R02移行承認を受け実装。MapLibre依存を利用者環境で取得する独立LIT-ES App、GH50/GH75、16型凡例、Z03グリッド由来GeoJSON、10m bin選択・Inspector・座標、縮退表示。
- 11件UTM対照、1716格子座標往復、108地点の分類/Z03、16型・167245セル・GH差619セル、JS構文、ZIP CRC/内部18件SHA照合PASS。
- Library `/LIT_R02_Private/LIT_ES_R02_Viewer_v0.1_PRIVATE.zip` 379339byte SHA f140775ae05a757c30afb0ca665e033a2eddd4dc64a8e1dcbc3cf3585683f61c、再取得と原ZIP byte一致。ASSET/LOCATION/DATASET登録。
- Chromium環境制限でHTTP/file URLがERR_BLOCKED_BY_ADMINISTRATOR、MapLibre runtime CDNにもアクセスできずブラウザ描画未受入。R02は静的PASS、ユーザーMac実ブラウザ検収待ち、R03未開始。既存LIT-AE Release非変更。


## 2026-12-23 R02 v0.2 ESM修正
- 旧R02 v0.1の`maplibre-gl@6.22.0/dist/maplibre-gl.js`（v6では廃止済UMD）を原因として特定。公式移行ガイドを確認し、ローカルESM `.mjs`＋worker＋CSS方式に変更。
- v0.2 BOOTSTRAP ZIP 382168byte SHA d7217b4b817fd33788e1c7cc426c1fe54d972e7be52e0d3c8c55e9cca3c87f45、Library保存・再取得バイト一致、内部20ファイルSHA・CRC合格。Node静的回帰PASS。
- npm registry到達不可により本体JS/Worker/CSSはパッケージ**未同梱**。Macで別途一度だけ公式固定npm版を取得して初めて完全オフラインViewerとなる。ブラウザ未受入。R02は検収HOLD、R03未着手。旧Release無変更。


## 2026-12-23 R02 v0.2.1修正版
- ユーザーMacでR02 v0.2 installerがPosixPath+str TypeErrorで停止、画面は静的モードのまま。実コード再確認でさらに一時tarball削除後SHA参照バグを発見・修正。
- v0.2.1 private ZIP 382311bytes SHA 837ebd57afd88cbe49b7f6a1443903f1109c8bd6ea09eaa976900e32a114225e、20構成fileのZIP CRC/hash照合PASS、Library保管。模擬npm packによるインストーラ完全実行と再実行上書き拒否PASS、Node格子テストPASS。
- 実npm/Chrome未実行のためR02 HOLD、R03未着手。[R02 v0.2.1報告](../reports/R02_LIT_ES_MapLibre_Prototype_v0.2.1/TECHNICAL_REPORT_JA.html)。


## 2026-12-23 R02 v0.2.1 ローカルMapLibre実ブラウザ復旧
ユーザーのMac ChromeスクリーンショットでMapLibre GL JS 6.22.0のローカル同梱起動・ES16地図描画・Z03表示・セル選択Inspector（row146,col222,code21,Z03=7）を確認。「静的地図モード」は解消。ズーム・パン・シナリオ切替等の全操作の証拠は未取得。基盤実描画PASS、全操作回帰保留。工程台帳・図版HTML・MD更新、次工程はユーザー判断待ち。


## 2026-12-23 R02N 共通シェル実装と回読
- R02Nユーザー着手承認。LIT入口の新規HTML/CSS/JS・設定、R02 v0.2.1を別コピーしたES Viewerに入口リンクを追加。既存LIT-AE正式Release本体、ES A02/A05原本に書き込みなし。AEサーバーの暫定既定URLは127.0.0.1:8765、実起動は未確認。
- NodeシェルURL/ルート、R02の11座標/1716格子・108地点検証、JS構文合格。ローカルHTTP 7 URLs 200、ZIP CRC・manifest 28ファイルSHA/サイズPASS。
- 私用ZIP 390922 byte SHA 23d3157c28874f2183c2262a27f0ee927cc7d6aa43b6de9daf6e1de0a6d1669c、Library `/LIT_R02N_Private/` へ保存し原バイト比較・SHA一致で回読。公開GitHubにMD・図版HTML・SVG登録、ASSET/LOCATION_REGISTERと工程台帳更新。MapLibre本体vendorは未同梱、Mac browser history/AE direct起動未確認。R02N検収待ち、R03未開始。


## 2026-12-23 R02N Mac Chrome共通入口・ES表示確認
- ユーザー提示3画面：`8766/`独立ES(MapLibre/Inspector表示)、`8767/`共通シェル(AE15/ES16カード)、`8767/lit-es-viewer/`R02N同梱ES(MapLibre/16区分/Z03/戻りリンク表示)。ブラウザ実表示PASS。
- 未検証：AEリンク先8765の実起動、LIT戻りリンク実クリック、ブラウザ戻る/進む/再読込。Screenshotから機能試験合格を推定しない。R03未着手。画面原本は公開GitHubに転載していない。


## 2026-12-23 R02N AE接続PASSと表示名称の残課題
- ユーザーMac Chromeの8765画面で正式Phase2 ViewerのAE景観5/10/15分類、地域カルテ、Z03が確認できた。ESは8766。AEクリックの誤接続はポート/リンク設定の是正で解消したとユーザー報告。
- 要望：AE左上ブランド表示を`LIT`→`LIT-AE`。旧Release原本は上書きせず、シェル用派生版に適用する。戻る進むの個別動作ログと表示名の実ブラウザ回読が未了。
- R02N=`MAC_AE_ES_ROUTING_PASS__HISTORY_AND_AE_BRANDING_PENDING__DIRECTOR_GATE`。R03未着手。


## 2026-12-23 R03 A05地図選択評価連動
- ユーザーのR03着手許可を受け、既存R02N Viewerの別コピーへA05元評価payloadを読み取り専用接続。原数値・状態の上書き/再計算なし。10mセル→Z03/同質景観ポリゴンIDで評価値を参照する構成。
- 27変種、12基準項目、81合計、31Z03・7255 GH50・7264 GH75、A05 Z03 gridをR02と173262全件、両polygon gridをA02元TIFF各173262全件照合PASS。Node選択/座標/分類回帰・ローカルHTTP8URL・ZIP CRC/内部34SHA PASS。
- Private Library `/LIT_R03_Private/LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip` 1,949,846bytes、SHA 500456a7981d913674b9dd6db6b7ac510f32dcdb4d1a33e07f7cecf3fd5a4c9a。Library再取得バイト一致。GitHub R03 MD/HTML/SVG登録、ASSET/LOCATION/DATASET/工程台帳更新。
- R03：STATIC_PASS／MAC_Browser_UI_PENDING。科学承認GH50/75と原単位はHOLD、既存AE Release・R02N旧版は不変。研究責任者検収まで次の工程開始なし。


## 2026-12-23 R03 Mac評価パネル初期表示
- 8768/lit-es-viewer/#evaluate のユーザーChrome画面でMapLibre地図・エコシステム評価A05・評価単位選択・27変種ドロップダウンの同時表示を確認。Inspector未選択・評価値未提示のためクリック連動と12指標数値は未検証。
- R03評価データ連動は`MAC_INITIAL_EVALUATION_UI_PASS__CELL_VALUE_LINK_PENDING__DIRECTOR_GATE`。追加のセル選択画像で検収。元のスクリーンショットはGitHubへ転載しない。


## 2026-12-23 R03 地図選択→評価単位のChrome実測
- 8768のユーザー画面でrow361/col217からGH50同質景観unit4909、15セル0.15ha、PR-02水田生産2015基準、非該当・金額ダッシュ・対象量0/適用量0を表示。実ブラウザ連動PASS。
- 15×100m²=1500m²=0.15ha整合。科学的採否、GH75/Z03切替、数値・NULL/HOLD、12基準カルテ全体は未検証。工程R03=`MAC_CELL_TO_A05_UNIT_STATUS_PASS__SWITCH_CARD_REGRESSION_PENDING__DIRECTOR_GATE`。


## 2026-12-23 R03 Z03単位選択・施設農業候補セル画面
- 8768実ブラウザ：row199,col246、Z03=7、GH50/GH75とも160施設農業候補・二案一致。A05評価単位Z03地域、EC-01路線価代理単価基準を選択したUIを確認。評価値と状態はスクリーンショット下外、未検証。GH75切替も未検証。報告MD/HTML更新、研究責任者検収待ち。


## 2026-12-23 R03 Z03 12基準カルテ表示の追加回読
- Mac Chrome画像：Z03対象量/適用量2,356,100m²、適用率100%、EC-01診断値・用途未承認警告、カルテ基準10行（PR01–06、EN01–04）と状態を目視確認。EN04部分評価9.04%。EC-01/02の表行は画像外のため未確認、GH75切替と原A05値との個別照合も未完。
- 表示と科学承認を混同せず、R03=MAC_Z03_VALUE_AND_10_CARD_ROWS_PASS__GH75_AND_REMAINING_GATE。研究責任者検収待ち。


## 2026-12-23 R03 GH50施設農業同質ポリゴン数値の実画面
- MacブラウザでGH50 candidate unit7199 (row199/col246)、code160、45セル=0.45ha、EC-01=51000 raw/m²仮定・診断未承認、適用100%、EC-02=11475000、PR-03=1440688.78、PR-01/02非該当を視認。画面上GH50でありGH75ではないためGH75切替は引続き未検証。
- 工程R03はZ03及びGH50表示確認までPASS、GH75と全操作受入・科学承認を別管理。元画像非公開、GitHubに数値と検証境界のみ記録。


## 2026-12-23 R04原典ソース回読開始
- wyan60/note GEE Explorer β v13（167412文字）にbuildReportWorkspace、Z03レポート、AE分類5/10/15、85指標、6系列CSV、LIT_Z03_Report_v04を確認。印刷HTML v04は別実体として確認、PDF成功未確認F55 HOLD。
- R04はSOURCE_RECOVERY_SPEC_PASS__IMPLEMENTATION_PENDING、専用MD/図版HTML/SVGをGitHubで保存。旧Phase2 Release・既存Viewer未変更。
- R03はユーザーgoで技術検収、GH75実ブラウザ切替の個別回帰はR10へ継承。添付画像は内容・値が確実に確認できたもののみ追加証拠とし、不確かな画像でGH75全項目PASSに変更しない。


## 2026-12-23 R03-UI-01 AE/ES表示位置・ブランド変更
- LIT-AE：正式Phase2 Viewer`viewer_dist`をMacで新規フォルダへコピーして既存#fitを見出し直下へDOM移動（同じボタンを使用しイベント保持）、左上表示のみLIT-AEに変更する補助プログラムを新規作成。旧630ファイル原本は変更しない。
- LIT-ES：R03元試作の新コピーにて既存#fitを地図設定直下へ移し、GH条件/Z03/透明度は凡例より上に維持。A05データ不変更。旧版のmanifestは派生版から除き新UI manifestで管理。
- 11座標/1716格子、108分類、12/27/81 A05評価のNode回帰、AE HTML派生生成fixture、JS構文、ZIP CRC/内部34SHAすべてPASS。Private ZIP 1948230 bytes SHA 0f5975657b9e84163f8dd6178e24ef3ed308f165978c11ba410487bb9f2ac127、Library再取得バイト一致。Mac Chrome実表示は未受入、R04レポート生成は別工程。


## 2026-12-23 新規成果物名の規格化
- ユーザー指示：今後のZIPと展開フォルダ名にコードを付け、版識別と誤上書き回避を徹底。
- LIT_Master_Catalog/ARTIFACT_NAMING_POLICY_v1.0.mdを新設。`<ASSET_ID>_<VERSION>_<YYYYMMDD>_<PRIVATE|PUBLIC>`をZIP/展開フォルダで統一し、台帳・manifest・SHAで追跡。例 `LIT-P3-UI-001_v0.2_20261223_PRIVATE`。
- 従来のR02/R03などのファイル名は改めず、次の新成果に適用。歴史原本・Phase2正式ReleaseのSHA不変。


## 2026-12-23 Mac Chrome UI配置表示受入（LIT-ES）
ユーザー提供Chromeスクリーンショット `http://127.0.0.1:8771/lit-es-viewer/` で、左パネル「地図設定」の**直下**に既存「全域に戻る」ボタンが置かれ、その後GH75条件・未承認注意・Z03地域境界・不透明度・暫定凡例の順で表示されることを確認。MapLibre GL JS 6.22.0ローカル起動、ES16地図、セルInspector（row202/col204、code160）、A05評価パネルへのリンクも画面上で確認。
判定：**ES_UI_LAYOUT_BROWSER_VISIBLE_PASS**。全域に戻る実クリック後の地図フィット、GH切替動作、A05評価再表示はこの画像だけでは未検証。LIT-AE派生版8769での左上`LIT-AE`・ボタン移動も未確認。元Release・元R03は変更していない。


## 2026-12-23 LIT-AE UI派生版 v0.2表示不一致・v0.3診断
- ユーザーMac実読の `~/LIT/LIT_AE_UI_v0.2/index.html` には `LIT-AE` も `ae-reset-top` も存在しない（HTML4657文字）。これにより「ブラウザの古い表示」という推測より先に、**配信元HTMLが未パッチ**であることが確認された。配信8773の `GET /health` 404は静的http.serverにAPIヘルスエンドポイントがないためであり、ブランド修正とは無関係。
- 既存v0.2を上書きしない `LIT-P3-UI-001_v0.3_20261223_PUBLIC.zip`（Pythonパッチスクリプト/README）を新規作成。07f3の保存済本物のViewer index.htmlをfixtureとして、派生index.htmlに `LIT-AE</strong>` および `#fit`が `#site` より前のHTMLで生成されることと原版index SHA不変をテストPASS。
- 実Mac v0.3起動未実施。既存正式Release・v0.1/v0.2派生版は非改変。実画面検収まで全項目PASSとはしない。


## 2026-12-23 LIT-AE UI v0.3 Mac表示PASS
- ユーザー実機 Chrome `127.0.0.1:8774`：左上 `LIT-AE` 表示、左「景観地図」直下に「全域に戻る」、AE5景観地図・Z03境界・地域カルテを確認。LIT-ESの左パネル配置も既報の8771実画面で確認済。
- v0.3当初は派生index.htmlがwrite protectedでPermission denied。ユーザーMacの**派生ファイルだけ**をwrite可能にしてHTMLパッチ成功、同URL画面で反映確認。過去のv0.1/v0.2の不具合は履歴として保持。
- **判定 UI_VISUAL_ACCEPTED_BOTH**。全域に戻るボタンの実押下試験は未実施。正式Phase2の630件の新規SHA再照合は今回未実施（前回R00で検証済）。


## 2026-12-23 UI成功版の実体保全・未完了ゲート
- LIT-AE 8774のv0.3成功画面、LIT-ES 8771のUI配置成功画面はGitHub技術報告に記録済み。LIT-AE Mac上で当日実際に修正された `~/LIT/LIT_AE_UI_v0.3/index.html` の原バイト・ディレクトリ全件のSHA・バックアップZIPは**未回収**。コード原本（作成スクリプト）と実機成功状態が同じとは仮定しない。
- 成功版を読取専用で全件ZIP+SHA+manifestへ封入する監査スクリプトを会話添付として用意。模擬AEディレクトリでSHA/ZIP CRC/再読検査PASS。本物のMacディレクトリへの実行・Libraryへの正式回収は**HOLD**。既存版上書き・削除はしない。


## 2026-12-23 LIT-AE v0.3成功版のMacアーカイブ作成PASS
- ユーザーMac端末実行：`python3 ~/Downloads/archive_verified_ui.py` → `UI_ARCHIVE_READBACK_PASS`。対象LIT-AE、47 files。アーカイブ：`~/LIT/LIT_Archives/LIT-P3-UI-001_v0.3_20261223_PRIVATE.zip`。SHA256=`cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe`。Receipt同名`.sha256`。元フォルダbefore/after SHA一致。
- **判定：Mac local archival and local readback PASS（研究責任者提供ログ）**。この会話ではZIP原バイトを直接取得していないため、ChatGPT Library/Driveへの遠隔複製および遠隔SHA回読はNOT_DONE。場所とハッシュをASSET/LOCATIONへ追加。過去の未保存HOLDは本項でMac保存に限って解消、別拠点保全HOLDは継続。


## 2026-12-23 成功UIの独立拠点バックアップ準備
- AE v0.3 Mac archive 47files/SHA cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe は研究責任者端末ログでPASS済。Library検索では当該zip実体未取得、未複製。
- ES用`archive_working_lit_es_ui.py`を作り、保存済ソースfixture 32filesでZIP/内部ハッシュ/原ソース前後一致をテストPASS（fixture結果をMac実測とはしない）。ユーザーMac上の実働`lit-shell`を対象にした実行待ち。ASSET_REGISTERで `LIT-P3-UI-ES-001` をPENDINGとして登録。
- ソースフォルダ、既存Release、旧ZIPは未変更。成功ZIPをLibraryに持ち込んだ後、元SHAとバイト一致を回読して別拠点保存PASSとする。


## 2026-12-23 LIT-AE v0.3 成功版の非公開Libraryバックアップ検収完了
- 添付Mac成功版ZIPを実際に取得し SHA `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe`、3469290byteでユーザーMac記録と一致。zip CRC全件PASS、PACKAGE_MANIFESTの47件についてbytes/sha256全件PASS。
- Private Library `/LIT_UI_Private/Accepted_MAC_Archives/LIT-P3-UI-001_v0.3_20261223_PRIVATE.zip` へアップロード成功、Libraryからraw-byte再取得して元ZIPとのバイト単位一致、SHA一致、CRC合格。LOCATION_REGISTERを更新。
- **LIT-AEの復元可能な保存コピーはMacとLibraryで検証完了。** LIT-ES実稼働UIのMac状態は依然ローカル別途回収が必要。データは非公開、GitHubへZIPを置かない。


## 2026-12-23 LIT-ES UI実働成功版Macアーカイブ検証PASS
- Mac実行：`archive_working_lit_es_ui.py --source "$HOME/LIT/LIT-ES/LIT_R03_UI_Layout_and_AE_Brand_v0.1_PRIVATE/lit-shell"` → `ES_ARCHIVE_READBACK_PASS`。ソースの37ファイルを`~/LIT/LIT_Archives/LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip`に保存。元フォルダは前後SHA一致で不変。
- ZIP SHA-256 `5c475f9744526236136050c8d73d4a79a08415d07cace7ee9b6297c954a095be`、別置き同名`.sha256` receipt。**ユーザーMac出力ログに基づくローカルアーカイブ検証PASS**。本チャットではZIP実バイト未取得、Private Libraryへのアップロードと再読照合は未実施。対応したASSET/LOCATION_REGISTERを更新。ZIPの存在をLibrary保存済みと誤記しない。


## 2026-12-23 LIT-ES成功版ZIPのLibrary原バイト照合完了
- ユーザー添付：`LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip`、対応`.sha256`。実バイト2,421,958、SHA-256 `5c475f9744526236136050c8d73d4a79a08415d07cace7ee9b6297c954a095be` はMac端末ログ・添付receiptと一致。
- ZIP CRC PASS、PACKAGE_MANIFEST 37ファイルの個別サイズ・SHA一致、38 ZIP members。
- Private Library`/LIT_UI_Private/Accepted_MAC_Archives/LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip`に保存後、原バイト再取得・完全byte一致・SHA・CRC PASS。ASSET/LOCATION_REGISTERをLibrary照合完了として更新。
- LIT-AE成功UI v0.3（47ファイル）も既にMac/Library両拠点保存・再読PASS。**両Viewerの成功版復元可能な保存コピーの確保は完了。** 今回ファイルは非公開のため公開GitHubへ本体を複製しない。研究上の正式承認やUI全操作試験と区別。


## 2026-12-23 Phase3-6全13工程レビュー v0.1
- README・MANAGEMENT_POLICY・STAGE_REGISTER・ロードマップv1.0・R00〜R04技術証拠を選択照合し、R00/R01検収、R02/R02N主要Mac実画面PASS、R03 A05技術検収（GH75ブラウザ回帰保留）、R04旧GEE回収仕様のみ、R05〜R10未着手、R11将来保留を整理。
- R02N台帳に残るAE branding pendingの古い記載、R10の依存にR02N/R04が明記されないこと、R04とR08の報告機能重複可能性を監査上の修正候補として指摘。正本の工程状態は研究責任者判断前に変更しない。
- LIT-AE 47ファイル・LIT-ES 37ファイルのMac/Private Library二拠点SHA検証済み。全UI操作・科学承認・R11公開は別gate。
- 報告：reports/P6_All_Stages_Review_20261223_v0.1/REVIEW.md、REVIEW.html、STAGE_STATUS.svg。実装・計算は今回行わず。


## 2026-12-23 R04-A1 Agent工程委任準備
- Phase3-6全13工程レビューの次工程として、GEE Explorer βv13 Z03レポート/6CSVの既存資産・差分だけを調査するAgent指示書を `agent_handoffs/R04_AE_Z03_REPORT/AGENT_TASK_v1.0.md` に保存・回読。
- A1成果：GEE→Release差分表、CSV契約表、実在API/DB method map、技術報告MD+図版HTML/SVG、Run manifest、残課題。原本保全・検索選択・科学承認と実装試験の区別・研究責任者検収時停止を要求。
- **Agent実行環境は当チャットで起動可能なものがなく、実際の委任実行は未開始**。指示書は `ASSIGNMENT_PREPARED`。Workで開始する場合、作業範囲はR04-A1のみ。R04のローカル実装・R05は未着手。


## 2026-12-23 R04-A1 既存Z03レポートデータの実査結果
- 事前のAgent指示書`agent_handoffs/R04_AE_Z03_REPORT/AGENT_TASK_v1.0.md`のA1範囲に限定し、独立Agentは起動できないため現チャットの直接ツール監査として実施。古いPhase2/GEE実コードとMac受入AE UI ZIPの資産を再利用、元Release/元入力不変。
- `Z03_1..32.json`にGEE6出力相当の実テーブル6種が32地区すべて固定行数・期待列完全一致。85指標2635行×32地区=84320行の`N_valid+N_missing=N_class`を全件確認し不一致0。Z03=3は有効格子0でも表行数を維持。
- 元GEE CSVのダウンロード/原サービスとの値等価性、API現稼働、PDF、研究上の科学認証は**未検証**。R04-A2は未開始。
- `LIT-P3-R04-A1-001_v0.1_20261223_PUBLIC.zip` 19711 byte SHA `47e6867a34a51b7661daf5fd5e7861e6672964b42fbe974b7c9071bbe26ffdb3`（監査コード＋3CSV＋source map/報告＋図版＋run manifest）をLibrary `/LIT_R04_Private/`へ保存、再取得完全バイト一致/CRC/内部11 SHA PASS。ASSET・LOCATION・工程台帳更新、GitHub図版HTML/Markdown/SVG登録。R04は`A1_32ZONE_6SERIES_84320_PASS__A2_NOT_STARTED__DIRECTOR_GATE`で停止。


## 2026-12-23 R04-A2 Z03レポート派生Viewer実装・私用アーカイブ
- ユーザー「go」によりA1技術検収、R04-A2着手。Phase2 LIT-AE成功UI v0.3(47files)から46元ファイルbyte不変、index.htmlのみ派生リンク追記、新規report/ HTML/CSS/JSを追加。旧正式Releaseおよび元UI ZIPは非変更。
- 保存済みZ03全32地区の6系列行数/列および84320指標データをNode純関数テストで検証。UTF-8 BOM、CSV quoting、NULL≠0の確認、JS構文PASS。9実ファイル存在PASS。ローカルHTTPへのアクセスは本実行環境では拒否されるためHTTP200やChromium動作をPASSとしない。
- R04-A2 PRIVATE ZIP 3481474 bytes、SHA `975f465880eb9f4ed6c4664381168b12c9c646548b0008b2553cd54979cbdf79`、55 ZIP members / 内部54ファイルmanifest SHAとCRC一致。Library`/LIT_R04_Private/Accepted_Prototypes/`へ保存し原バイト再取得、完全一致・SHA PASS。ASSET/LOCATION_REGISTERと工程台帳更新、図版HTML/Markdown/SVG報告保存。
- 今後のユーザーMac検収：8775/report/で実画面、Z03=7/3、AE5/10/15、6CSVの実保存、地区切抜き地図との差分・未承認情報確認。R04完了やPDF成功を主張せず、R04-A3/R05は未着手。


## 2026-12-23 R04-A3 LIT-AEレポートモジュール統合・静的検収
- ユーザーがR04-A2検収後「レポート・出力をLIT-AEモジュール内に統合」を採用、goでA3を承認。元A2の別レポートページを独立閲覧用に保存しつつ、同一HTMLヘッダーに地図/レポートの2モジュール、Z03・AE分類選択引継ぎ、URL hashとCSSスコープを新規追加。
- R04-A2から48元ファイルをbyte一致継承。Nodeで32 Z03×6系列・84320指標、CSV BOM/escape/NULL、モジュール構造・CSSスコープ・JS構文PASS。localhost HTTPは本環境から接続不能、実Chrome未試験。
- Private ZIP `LIT-P3-R04-A3-001_v0.1_20261223_PRIVATE.zip` 3,446,166bytes SHA `d49611e145ecaf803eb2f00cac7157d9a79928446be2cb92d701cb2ae4851a0c`、58 ZIP entries・manifest57ファイル個別SHA/サイズ・CRC PASS。Library `/LIT_R04_Private/Accepted_Prototypes/`へ保存後の再取得と元バイト一致PASS。ASSET/LOCATION/工程台帳、MD＋図版HTML＋SVGを登録・回読。
- **R04-A3=STATIC_PASS__MAC_BROWSER_HOLD__DIRECTOR_GATE。R05未着手**。AE正式Releaseは不変。PDF・科学的承認は別ゲート。


## 2026-12-23 R04-A3 v0.2 UI再設計：右側地域カルテ内レポート
- ユーザー指示「地図・景観探索はメイン、ヘッダの別タブ不要。レポート・出力→レポートとして景観分析モジュールと同列に」従い既存R04-A3 v0.1ソースから独立派生版v0.2を作成。
- Header二択を除き、右`#carteTabs`に「レポート」ボタンを1つ追加し、元のMapLibre地図を常時表示。レポート85指標/6CSV engineを右パネル内に置き、元カルテタブを維持。旧Phase2 JS bundleに変更なし。
- HTML構造、JS構文、Z03/AE入力の渡し方・CSS scoping、既存32地区/84320指標・CSVテストPASS。**Mac実ブラウザ操作は未実施**。
- private ZIP 3490801 bytes SHA `6f216f298f9f08ac9238290b570053ae2e8788fae4669458f5b18a2430b0a145`、ZIP内57ファイル＋manifest SHA/CRC PASS。Library `/LIT_R04_Private/Accepted_Prototypes/`へ保存・再取得 byte一致、ASSET/LOCATION/工程台帳と報告MD/図版HTML/SVGを更新。R05未着手、研究責任者のR04-A3 v0.2検収待ち。


## 2026-12-23 R04-A3 v0.3「レポート」新タブ化
- ユーザーからの追加判断：右地域カルテの「レポート」ボタンは維持し、クリックで詳細を別ウィンドウ/新タブに開いてよい。狭い右カルテに詳細表を詰め込まない。
- v0.2から派生v0.3を作成。地図はメインのまま、ボタンの直接クリックで`report/?zone=<Z03>&level=<major|small|fine>&autoload=1`を開き元タブを保持。Z03以外の選択時はレポートで手動地域選択、noopener/noreferrer指定。standalone.mjsにURL引継ぎと自動作成を追加。
- Nodeテスト：モジュール構造と新タブ/文脈連携、32地区×6系列/84320指標・CSVエスケープPASS。ESM構文PASS。ZIP内57ファイル＋manifestのSHA/CRC PASS。Private Libraryへ保存後の完全バイト一致、SHA `4036c58eace135c6e687984afc9b0cbde276f35deb11d58835d2e67da4adec90` を確認。
- GitHub MD/図版HTML/SVG、ASSET/LOCATION、工程台帳を更新。**Mac実Chromeと実CSVの検収待ち、R05未着手**。


## 2026-12-23 R04-A3 v0.4 PDF印刷UIの実装と受入留保
- ユーザー添付の既存印刷PDF（Z03=7打戻・小分類10の3ページ）を参照。これ自体はv0.4機能の動作検収ではない。
- 別タブのレポートを初期表示/地区変更時に自動生成。従来「レポートを作成」を「PDF印刷」に置換し、成功読込時だけ有効。クリックでwindow.print()。beforeprintで85指標6分野を展開、afterprintで開閉を復元。A4縦、sidebar非表示など印刷CSSを追加。6CSV元処理・保存済Z03 JSON・正式Release無変更。
- v0.3から53ファイルbyte一致、Nodeテスト3件PASS、JS構文PASS。新ZIP 3,491,983 bytes SHA `331981cf8d4d5e5868a16d4efb3d95c4d412ac43948bab6b90cf41eafeac08e6`、内部58ファイルSHAとZIP CRC/Private Library保存後の元バイト再取得一致PASS。
- 工程 R04=`A3_V04_PDF_PRINT_STATIC_PASS__LIBRARY_BYTE_EQUAL__MAC_BROWSER_PRINT_HOLD__DIRECTOR_GATE`。Mac Chromeで印刷ダイアログ、「PDFに保存」、全85指標のPDFページを確認後の検収待ち。R05は未着手。


## 2026-12-23 R04-A3 v0.5 選択Z03領域の中央表示と周辺マスク
- ユーザー採用A案：選択Z03地域だけ景観分類をカラーで中央に表示、外側薄灰＋Z03境界。OSMを追加しない。R04-A3 v0.4の独立コピーにのみ表示スクリプトを追加。
- 既存10m分類属性からEPSG:3857表示マスクPNG（8,011 bytes）を生成。元の分類PNG3階層・属性bin・レポート元値は不変。選択地域の表示ピクセルbbox→4:3のCanvas中心、外側透明・周辺既存Z03輪郭。Z03-3の有効画素0は欠測として表示。
- 400表示ピクセルの元UTM10m分類Z03逆投影検査PASS、Node選択色/境界/OSM依存なし、85指標84320行/CSV6系統/印刷準備回帰PASS。ZIP64 entries（63 files+manifest）CRCと内部63件SHA PASS。
- 非公開ZIP 3,506,302 bytes SHA `ea97597c8f5cbd6b84a846e87caccdbaed914599150aa46e17bb73638bc6789e`をPrivate Library `/LIT_R04_Private/Accepted_Prototypes/`へアップロード・再取得して完全byte一致（cmp exit 0）。図版MD/HTML/SVG報告、ASSET/LOCATION/工程台帳へ登録。
- **Mac Chromeでの焦点図・他Z03・PDF印刷は未受入、研究責任者検収で停止**。旧Release原本・GH分類・係数の科学的承認は別ゲート。


## 2026-12-23 R04-A3 v0.6 選択地区カラー・周辺同一景観の薄灰化
- v0.5派生Viewerを別版でコピー。z03-focus.mjsの表示合成のみ修正し、選択Z03は元AE分類RGBA維持、その他の有効分類画素は元輝度から低コントラスト灰色、元アルファ変更なし。Z03の輪郭・中央配置は維持、OSMや外部タイルなし。
- Node既存テスト4件PASS、元PNG+maskを使った独立ピクセル検査：Z03-7内142205カラー画素すべて元色一致、周辺866909画素灰色化、1080511画素全アルファ一致。ブラウザlocalhostはERR_BLOCKED_BY_ADMINISTRATORで実レンダリング未試験。
- private ZIP 3506344 byte SHA `caa9b7b59d4f7bc2d321221656fb8bf8c7ba9adf2a20b2888eb4edf402d3f133`、63ファイル+manifest、内部個別SHA/CRC PASS、Library保存・raw再取得byte一致。ASSET/LOCATION/工程台帳、MD/図版HTML/SVG保存・回読。**R04-A3 v0.6 Mac ChromeとPDF検収待ち、R05未着手**。


## 2026-12-23 R04-A3 v0.7 グレー背景の視認性修正
- v0.6の研究責任者Chrome画像で周辺の分類グレースケールがほぼ白。元実AE景観major.pngとZ03 maskを分析するとv0.6灰色RGB228〜244/σ6.1（周辺有効画素約780385）で階調設計が弱すぎると確認。
- 元AE分類の色別に輝度順位を割当てRGB160〜224のカテゴリ灰色へ変換し、選択域の元RGBA・NoDataアルファを不変とするv0.7を別版作成。AE5/10/15×Z03-6/7/15の9組の画素試験とNode地図/CSV/PDFコード4試験PASS。表示用診断PNGで周辺景観の明暗パターンを確認、Mac実ブラウザ描画とは区別。
- private ZIP 3541135 bytes SHA `b319c0e784456f6c62186f78d9f154abc74a2a94dab548436315e2dad2768448`（65 files+manifest）CRC/個別SHA/サイズPASS、Private Library `/LIT_R04_Private/Accepted_Prototypes/`へ保存後のraw取得とbyte一致、SHA PASS。GitHub MD/図版HTML/SVGとASSET/LOCATION/工程台帳を更新。
- v0.6以前・Phase2正式Releaseを変更せず、Mac Chromeでのv0.7画面とPDF印刷が検収されるまでR04 HOLD。R05未着手。


## 2026-12-23 R04-A3 v0.7 Mac実Canvas診断：グレー未描画
- ユーザーMac実画面8783/reportにてZ03-7/15の選択地区カラーは表示されるが、周辺分類グレーは欠落。
- ユーザーによる8773?ではなく8783実HTTP配信の`report/z03-focus.mjs`とMacファイルSHAは両者`8980d698b1d9fa604558b59574f723bd13ec3d45683b4a45db358d3c6b54292b`で一致。サーバーの古いディレクトリ配信は除外。
- Chromeレポート用`canvas.z03-landscape-focus`をgetImageData計測：canvas640x480、gray=0、color=96732、light=210468。グレー色域140..225かつR=G=Bの画素が0。元PNGの約78万画素の地域外有効画素やNode/Pythonの静的PASSから実ブラウザPASSへは昇格不可。
- これらの証拠は「灰色が薄い」ではなく「Canvasに灰色がない」を示す。Chromeのmodule cache／ロードされた描画コードの版／オフスクリーンCanvas合成を段階的に切り分ける。原因未確定でv0.7を正式検収にしない。R05未着手。


## 2026-12-23 R04-A3 幾何整合性の実測・カラーテーブル案撤回
- ユーザー指示でカラーテーブル追加なし、現行AE分類の色と凡例を維持。投影に伴うROI/Z03線の傾きを元座標から判定する工程に着手。
- 既存R04-A3 v0.7の10m元UTM格子（32654）、Web Mercator表示用PNG/mask（3857）、Z03境界GeoJSONを読取専用確認。元UTM矩形の上辺をWeb Mercatorへ投影すると水平から0.9204°の傾き。画像はWeb Mercator水平枠。自然な方向差のため、境界/画像の強制回転や新規セル補充は不要と判定。
- Z03-6/7/9/15表示画素を各2万点、座標をEPSG3857で評価。マスク選択画素のうちポリゴン外にある割合0.335〜0.595%、その境界からの最大距離は6.805m。5m表示画素/10mUTMセル中心の離散化による境界差の範囲。全エリア完全一致を主張しない。
- 公開可能な監査ZIP `LIT-P3-R04-GEOM-001_v0.1_20261223_PUBLIC.zip` 9879 bytes SHA `f787a1dfe73310583a91c4b28e6e5f7d5e167a42b135b8c0c0fb90d8ccca5015`、CSV/JSON・実四隅SVG・MD/HTMLと再現スクリプト、manifest。Private Library原バイト保存・再取得完全一致/ZIP CRC PASS。GitHub技術報告MD/図版HTML/SVGおよびASSET/LOCATION登録。元Viewer/正式Releaseの書込みなし、R05未着手。


## 2026-12-23 R04-A3 v0.7表示・幾何の研究責任者PASS
- 研究責任者が「今回、このままpassとしましょう」と明示。対象：LIT-AE Z03レポートの選択区域カラー／周辺グレースケール表示、およびUTM54 10m格子(EPSG:32654)とWeb Mercator表示画像・Z03境界の投影方向差。幾何監査0.9204°・最大約6.8mの比較結果を受け入れ、見た目の角度補正、EPSG:2451への変更、分類再計算・格子追加は実施しない。
- カラーテーブル追加は不要（研究責任者指示）で撤回済み。R04-A3 v0.7は表示・幾何についてDIRECTOR_ACCEPTED。元Phase2 Release・既存成功版の保全を継続。
- 科学的な全データ承認やPDF/CSV全地区・全ブラウザ回帰を意味しない。既存未試験の印刷詳細・CSV実ダウンロード・異常系はR10総合受入に残す。R05の着手許可は今回の発言だけでは得ていない。


## 2026-12-23 R05-A1のAgent委任準備（未実行）
- 研究責任者がR04-A3 v0.7の表示・幾何をPASSとし、次工程R05をAgentへ委任すると決定。
- Master Catalog管理規程・工程R05・ES evidence_catalog READMEと指標12件、baseline登録値45件、K18u研究候補249件の実ソースを選択回読。
- R05全体を一括実行せず、A1「指標/係数/規則/出典/Runの実証済み来歴照合とread-only Adapter仕様」だけを委任。DB書込なし、研究候補の昇格なし、R05-A2/R06着手禁止。
- 正式指示書 `agent_handoffs/R05_ES_Coefficient_Provenance/AGENT_TASK_v1.0.md` と GitHub Issue https://github.com/wyan60/LIT/issues/2 を作成。納品はCSV3種/JSON契約/fixture/Run manifest/MD・図版HTML・SVG・SHA、ユーザー検収でSTOP。
- この会話で独立Agentの実行は開始していない。R05工程台帳のNOT_STARTEDはそのまま維持。外部Workなどで実行する際に指示書を利用する。


## 2026-12-23 R05-A1第一段階の実査・証拠保全
- GitHub Master Catalog/Policy/R05-A1指示書とES evidence_catalogの指標12、baseline登録45、研究候補249、移転プロファイル12の実レコードを読み取った。45 baseline status candidate38/legacy7、K18u status 164/68/5/12。12指標のうちEN-04 baseline値0件、45のcoefficient_id全行が指標IDと照合、value_id重複0。
- R00保存済Private A05元ZIP（SHA79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f）を解凍し、27変種・12default・Z03/GH50/GH75・81 totalsを実バイト確認。変種のsource_stage、単位、分母、noteを27行の公開可能なCSVに保存。個別value_id/Rule/Source/Runの実際の適用経路は**未立証、HOLD**、決してindicator_id一致だけでVERIFIEDにしない。
- `LIT-P3-R05-A1-001_v0.1_20261223_PUBLIC.zip` SHA `31abe7f180d4034ff649ad4be2427b2a6ed9f77a66f21d736fdcc89bea64987f`、ZIP CRC/manifest SHA PASS、Private Library `/LIT_R05_Private/`へ保存後に同一原バイト再取得・cmp exit0・SHA一致。MD/図版HTML/SVG報告とASSET/LOCATION/STAGE登録。
- R05状態は第一段階監査PASS・個別来歴HOLD・研究責任者検収待ち。独立Agent実行の主張はしない。R05-A2/R06/R07は未着手。


## 2026-12-23 R05-A1 v0.2 既存監査の発見とHOLD限定
- GitHub Master Catalog RUN/Script/Locationを該当レコードだけ確認。既存ES-K19監査にbaseline45/45の規則対応、lineage312/312、原典SHA23/23、算術41一致・1不一致（EN03）・3保留（GH）が記録されていることを確認。元DBの新規再照合はせず、既存Mac実測の回収として証拠参照。
- A03 `config.json`の9シナリオに記載された15 value_idを、登録45原単位のvalue_idと直接照合し15/15一致。A05のconfig/manifestはPR03訂正アーカイブ適用を明示し、A04 EN04はK18u候補統計であり正式登録採用ではない。したがってA05実使用係数の27変種全件追跡はHOLD維持。
- 公開可能な追補ZIP `LIT-P3-R05-A1-001_v0.2_20261223_PUBLIC.zip` SHA `d8bf0dcf09dac840057a012b98fd7d0ee1341785b83e0e4ea6f67996e912bedd`をLibraryに保存・raw再取得一致。GitHub MD/HTML/SVG/CSVとASSET/LOCATION/工程台帳を登録。Agentの独立実行ではなく直接調査。R05-A2未開始、研究責任者の検収ゲートで停止。


## 2026-12-23 R05-A1 v0.3 実コードによる27変種の上流来歴追跡
- ユーザー継続承認を受け、A05実ZIPの`workflow/integrate.py`とconfigを直接read-onlyで解析。Private A05元ZIP SHA `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`、ZIP CRC PASS。
- 27変種の上流ソースはA02(5)/A03(8)/PR03訂正(1)/A04環境(3)/K14(3)/K18u候補(7)。コードでA05のA03旧PR03排除と訂正版上書き、EC02 3/5/7%数値仮説、EN04 Q1/median/Q3とCO2欠測、EN03 Z03のみを確認。A03 config15件ID存在とK19既存312系譜リンクを混同せず、A05最終結果行の`value_id`欠損＝行単位実使用値証明HOLD。
- 公開可能な監査ZIP 19011bytes SHA `e001eea57b6c855a41514ed4cf3464f50f48db328ab18cc1feb91a703e4aa771`（メタCSV・実コード監査・MD/図版HTML/SVG・manifest）、Private Libraryに保存し同一原バイトを再取得、完全一致/CRC/SHA PASS。GitHub報告v0.3/27行台帳とASSET/LOCATION/STAGE更新・回読。
- **R05-A1上流経路コード監査PASS、完結した個別原単位lineageは未達。R05-A2と科学承認は未着手。研究責任者判断で停止。**


## 2026-12-23 R05-A2原単位来歴read-only Viewer作成（Mac検収待ち）
- ユーザー「はい」によりR05-A1の技術的区切り検収を受入、次小工程R05-A2開始。Private Libraryに受入保存済みLIT-ES成功版の実バイトZIPとR05-A1の27変種上流追跡CSVを再利用。Phase2正式Release、元ES UI、係数DB/A05本体は変更なし。
- LIT-ES評価パネル直下に「原単位・根拠（読取専用）」を追加。係数ID、元台帳登録数、単位、原単位/評価の各分母、上流Source、研究候補と学術未承認の警告、公開原典・移転/K19のリンクを表示。A05行の実使用value_idは全27件UNVERIFIED。登録例7行は本採用値と誤解されないよう分離、EN04 baseline0件も明示。
- 新R05 Node(12/27 IDと全27未確認)、元R03 A05(27/12/81)、R02データ(108)、元grid(11fixture/1716) PASS。JS構文PASS、元A05 gzip byte一致、元32構成ファイルbyte一致。ZIP `LIT-P3-R05-A2-001_v0.1_20261223_PRIVATE.zip` 2438124bytes SHA `1da9f7f6194e0b7a69eb52b492a4968ab45000d7b2c20aede5944d8e284e3e53`。内部44ファイル個別SHA+ZIP CRC、Library `/LIT_R05_Private/Accepted_Prototypes/`から再取得完全byte一致PASS。
- GitHub報告MD/図版HTML/SVG、ASSET/LOCATION/工程台帳を登録。**実Mac Chrome表示とGH50/GH75切替の操作・リンクはHOLD、R06は未開始**。外部独立Agentの起動ではない。


## 2026-12-23 表示名称辞書の設計採用と初期登録
- 研究責任者が内部IDを変更せず利用者向け表示名称の共通辞書を作ることを承認。原典のINDICATOR_CATALOG.csv（12件）とR05-A1 27変種の既存台帳から`DISPLAY_NAME_REGISTER_v0.1.csv`39件を登録。すべて名称案（proposal）で、名称の個別承認や画面一括適用は未実施。
- `DISPLAY_NAMING_POLICY_v0.1.md`で内部ID/研究・管理名称/表示名称を分離。短縮表示、注意/研究状態、原典、名称検収状態をフィールド管理。旧藤沢係数は主表示名から出し、管理由来/適用制約に保存する案、露地畑作などの候補を提起。分類名はAE15とES16を別管理し、既存正式ReleaseやCSV IDは不変。
- `OPEN_ISSUES.csv`のP6-DISPLAY-I01、`ASSET_REGISTER.csv`のLIT-P6-DN-001、`LOCATION_REGISTER.csv`を更新し、[Issue #3](https://github.com/wyan60/LIT/issues/3)で横断管理。R07部分PoC→R08一括適用→R10検収。現行のR05-A2読取Viewerは変更なし。


## 2026-12-23 GH50/75 UI配置とLIT-ES 6モジュールの予定登録
- 研究責任者はGH50/GH75を主画面上部に長く出すことに疑問、50%で十分だった可能性を提示。元A02報告を再確認し、GH50 2121/21.21ha vs GH75 1502/15.02ha、差619/6.19ha（全体の0.370%、GH50施設農業セルの29.18%）、同質ポリゴン7255 vs 7264を再確認。全域差が小さいことだけで施設農業の科学的閾値を正式承認しない。
- UI情報設計提案としてGH50を通常代表案、GH75は詳細・感度分析で保全、未承認警告は残す。LIT-ES地図常時表示＋6右モジュール「ES概要/ES構成/ES地域特性/ES地域比較/レポート/AIに聞く」、R07〜R09で段階設計・実装。名称辞書はR07 PoC→R08一括適用→R10検収をロードマップ追補にも明記。
- [仕様案](../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.1/DESIGN_NOTE.md) MD・図版HTML・SVGを作成、ASSET/LOCATION/OPEN_ISSUES登録、[Issue #4](https://github.com/wyan60/LIT/issues/4)を起票。内部ID・原単位・GH診断・旧Viewer・Runを一切変更せず、現在の工程ステータスも維持。


## 2026-12-23 LIT-ES Z03地域選択：LIT-AE方式の継承を決定
- ユーザーが、LIT-ESメイン画面のZ03選択は「LIT-AEと同じ仕組み」と明示。独立した新地域選択を設計せずAEの固定地域/Z00/Z03、地図fit、地域カルテ更新、全域復帰の操作を再利用する。実コードを確認し移植可能なイベントとES固有A05評価状態を分離する。Z03とGH同質ポリゴンの評価単位を混同しない。
- 仕様v0.2 MD/図版HTMLへ追補、ロードマップv1.0へR07冒頭の小工程として登録、Issue #4へ追記。R05-A2はMac検収待ちであり、今回Viewerコードや旧Releaseは変更していない。


## 2026-12-23 Knowledge CoreをES地域特性／相関・比較／AIへ共有する設計決定
- ユーザーが「Knowledge基盤が反映されるように」と指示。EV02・EV03・EV03A原報告を回読。EV03の型間・型内相関、共有分母・ゼロ処理・空間依存・科学的非承認、EV03Aの水田/露地畑作/施設農業と地価代理の比較を既存成果として確認。
- 6モジュールを維持し、地域比較は第4モジュール`ES相関・比較`の機能として継承する設計案をv0.3仕様MD/図版HTML/SVGに登録。ES地域特性は根拠付き説明カード、相関・比較は診断統計と地域対照、AIに聞くは同一ファクト/知見を対話検索する。実使用値IDや未承認関係の自動確定は禁止。
- R07部分Knowledge Core + 地域特性/相関、R09 AI、R10証拠整合検収をロードマップに追補。現行R05-A2、K19登録原単位、A05/EV成果は不変更。仕様登録のみでモジュール実装未開始。


## 2026-12-23 Phase3-6 Master Catalog実地棚卸し v0.1
- README・MANAGEMENT_POLICYを開始時各一度参照し、ASSET/LOCATION/OPEN_ISSUES/STAGEとES専門A02/A05/EV02/EV03/EV03A及び表示辞書・ES設計v0.1〜v0.3を**実GitHubファイル**で選択的に照合。
- 棚卸し開始時ASSET 62版別行相当→v0.2/v0.3追加後64版別行/54固有ID、LOCATION 141所在行、OPEN_ISSUES 56課題、13工程（R00〜R11 + R02N）。本監査報告自体を後からASSET/LOCATIONへ新資産登録したのでその後の総数は1件ずつ増加。
- AssetのLIT-AE v0.3 Library保存済み・R04-A3 v0.7人間表示/幾何PASS・R05-A2 PR05 Mac PDF表示PASSを更新。R02N名称旧HOLDを修正、R10のdepends_onにR02N/R04を明示、R05-A2のGH75/リンク/全操作とA05実使用value_idの未確証はHOLDとして残す。
- ES情報設計v0.2（AE方式Z03選択）とv0.3（Knowledge Core共有、ES相関・比較）を版別にASSETとLOCATIONへ登録、v0.1履歴保存。表示名39候補はproposal。Issue #4の範囲をv0.3の6モジュール案へ改訂。GH50はUI代表候補のみで科学的未承認。
- DM02系の11資産IDがASSETに存在する一方、同じIDのLOCATION行はない。ファイル欠如ではなく**所在索引不足**としてOPEN_ISSUES `P6-CATALOG-I01`へ登録。古い登録の広範囲置換・原本削除・計算再実行は行わない。
- 公開GitHubの監査報告 `reports/P6_Catalog_Inventory_Audit_20261223_v0.1/AUDIT_REPORT.md`、図版HTMLとSVGを保存・回読し、資産ID `LIT-P6-CAT-AUDIT-001`をASSET/LOCATIONに追記。**Catalog整合：主要成果PASS／DM02所在11件HOLD／Mac・Drive全件再hashは対象外**。


## 2026-12-24 P6共通Mapレイヤ管理の設計採用・工程登録
- ユーザーはLIT-AE/ES双方のZ03境界チェックを折畳み地図レイヤ管理へ発展させ、他のGIS参照レイヤも選択重ね合わせ可能にする方針を採用。GEE β v13実コードで主題12種・overlay 3種・透過調整が実装されていたことを確認（ローカル移植状況の確定ではない）。
- 共通仕様`specifications/LIT_Phase3_P6_Common_Map_Layer_Control_v0.1/`のMarkdown・図版HTML・SVGを保存。独立AE5/10/15・ES16、Z03地域選択、GH分類閾値、元A05評価と係数の意味を保全。R07-L0で実データ所在/ライセンス/CRS監査、L1で共通UI、L2で利用可能な参照レイヤ追加。R08報告・R10回帰検証。
- ROADMAP_v1.0.mdへ追加、R07工程行のdeliverables/acceptanceを拡張（statusはNOT_STARTEDのまま）。ASSET/LOCATION/OPEN_ISSUESへLIT-P6-MAP-LAYERS-001/P6-MAP-LAYERS-I01を登録し、[Issue #5](https://github.com/wyan60/LIT/issues/5)作成。元Viewer、元データ、Phase2 Releaseは変更せず。科学・利用許諾が未確認のレイヤはHOLD。


## 2026-12-24 R07-L0 GEE・AE/ESレイヤの選択的実資産照合
- Master Catalog README/Policy開始時参照、DATASET/ASSET/LOCATION/SCRIPT/OPEN_ISSUESと共通Map仕様のみ選択取得。GEE P1-06b Explorer β v13実コードで12主題＋3 overlayを確認。
- 元保管LIT-AE R04-A3 v0.7 private ZIP、ES R05-A2 v0.1 private ZIPを読取専用ZIP CRC検査。AE3 PNG + grid i32にOriginalFine15/GISFine15/Z01_Z03_mismatch/Z03、ES GH50/75 PNGとZ03境界・10mコードが存在。H27土地利用/DEM/LST/制度のGEE用アセットは現行Viewer ZIPには表示データ無しと判断し、Private原典/ライセンス回収はHOLD。
- 監査成果`LIT-P6-MAP-LAYERS-001_v0.2_20261224_PUBLIC.zip` 10488bytes SHA `719c9e0afb0867a6924eafc4c618a3efb7ddac4a69f0d7c20602b1540990e608`、16層台帳/静的9試験/入力アーカイブSHA、MD/図版HTML/SVG/manifest。ZIP CRCと内部ファイルSHA PASS、Private Library `/LIT_R07_Private/`に保存・再取得byte一致。公開GitHub図版報告+CSV、ASSET/LOCATION/STAGE更新。
- R07 Status＝L0 source PASS、L1/L2 NOT_STARTED、科学的/ライセンスHOLD。元のAE/ES Viewerと正式Phase2 Releaseへの書込みなし。独立AgentやMacの今朝のChrome描画試験は実施していない。


## 2026-12-24 R07-L0 v0.2：地価・ES生成レイヤの棚卸し追加
- 研究責任者より、GEE由来レイヤの棚卸しにPhase3生成地価データ等を含める指示。既存Master CatalogのDATASET/ASSET/LOCATIONとA01 v0.8.0/A02等のRUN_MANIFEST、DM01 SERIES_LOCATORの原アーカイブ内member参照を直接読み、重複GIS再計算なし。
- 15追加候補を`reports/R07_L0_Common_Map_Layer_Asset_Audit_v0.2/PHASE3_LAYER_CANDIDATES.csv`に登録：藤沢R8原道路線価、統合道路価格セグメント、10m地価代理面、距離、原典由来、茅ヶ崎地番照合、A02地価評価、GH連続面積、PR/EN空間レイヤ、A07/A08更新候補、A05評価単位、A06プロフィール、EV03相関（後者はMap overlayではなく分析チャート）。
- A01 `ES-M02-A01_PRIVATE_landprice_surface_v0.8.0.zip`の登録SHA `2b75ef8fce624408651db9bbc41dad5c346b7df0d77c43eaf7b620cf3a202fdd` と10m frozen surface SHA `fc2344d8203600514b6849c6b51d2f02ca8ef713cdaa3eca9d9eb3ed1f8cc4de`を既存manifestから確認。**今回private原ZIPの実バイト再取得・再SHAは未実施**であり、登録済み履歴を再利用。
- Markdown・図版HTML・SVG・15行CSVをGitHubへ保存、ASSET/LOCATION/OPEN_ISSUES/工程台帳を更新。新課題`P6-MAP-LAYERS-I02`で利用許諾・単位・未移植・科学的承認をHOLD。現行Viewersと解析結果は不変更。R07-L1/L2未着手。


## 2026-12-24 R07 共通地図レイヤ：ベクトル原本をネイティブ表示する決定
- ユーザーはPhase3地価・ES派生GIS棚卸しの後、ベクトルはベクトルレイヤとして保持することを明示。道路線価（公式R8/統合候補）、Z03/行政/制度境界、GH同質景観ポリゴン、筆界・施設はMapLibreのGeoJSONまたはVector Tilesとして表示。10m地価代理面、土地利用景観・DEM/LSTなどはラスタとして保持し、元道路線価と条件付き代理面を混同しない。
- 共通仕様MD/HTMLとロードマップに追補。Layer Registryのgeometry_type/source_crs/render_source_type/attribute_id/公開条件をR07-L0bで照合し、R07-L2で選択ID・属性・画素/ベクトル重畳・未承認/欠測/権利・元数値不変を検収する。既存Viewer/原GISは不変更。


## 2026-12-24 R07-L0b 31レイヤ台帳とR07-L1独立派生パネル実装
- 原本を保持するルールのもとでGEE由来16候補＋Phase3生成15候補を`LAYER_REGISTER_v0.1.csv`31件として統合。原本geometry_type/CRS/原ID、表示source、利用権利/科学的承認を分離し、未確定はVERIFY/HOLD。GitHub MD+図版HTML+SVGへ方法と限界記録。
- Private Libraryで既存AE R04-A3 v0.7（ZIP3541135byte）とES R05-A2 v0.1（ZIP2438124byte）を実バイト取得し、**元フォルダ改変なし**で派生Viewerを生成。AEの元radio inputをDOM内に隠して新主題selectからchange eventで連動、AE zoneToggle/opacity、ES z03/opacityを同形の折畳み「地図レイヤ」に収める。ES景観16区分以外の原レイヤや新たな架空のcheckboxは表示しない。
- R07-L1 ZIP `LIT-P6-MAP-LAYERS-001_v0.5_20261224_PRIVATE.zip` 5,927,796bytes SHA `2d0eba81560abe090c98d7b36b6f1360c58679bf9c4b0894b66f3ab4f3b84b57`、95 ZIP entries CRC PASS、元AE/ES data全ファイルSHA不変、ES元Node4件 exit0、AE新橋渡しJS node --check PASS。Private Library `/LIT_R07_Private/Prototypes/`に保管後、実ZIPの再取得/byte一致 PASS。派生ビルドscriptも別保管・Libraryバイト一致（SHA `8a14718fa62ed8db90d429eb2a0cd1e066a99dbb8e2ad045ca1570d0427954be`）。
- ASSET/LOCATION/STAGE台帳とGitHub技術報告を追加・読戻検証。**Mac実ブラウザでのAE5/10/15・Z03・opacity・カルテ/報告、ES Z03・評価・GH感度は未検収**。R07-L1静的PASS・実画面HOLD、R07-L2未着手、正式ReleaseやGIS/DB原本書換なし。


## 2026-12-24 R07-L1 v0.5 Mac画面確認（表示のみPASS）
- ユーザーが同一のlocalhost:8786試作からLIT-ESとLIT-AEのスクリーンショットを提示し、両画面が更新されたことを確認。AEはレイヤ折畳み内に5/10/15選択・Z03チェック・主題不透明度、ESはES16主題選択・Z03チェック・主題不透明度が表示され、基本景観図と右Inspector/カルテは画面上維持されている。
- **MAC_VISUAL_PASS**（パネル描画と基底景観表示に限定）。Z03チェック切替、AE分類5/10/15選択、opacity変化、クリック連動、レポート、A05数値/警告、GH50/GH75切替、再読込と履歴はまだ操作証拠不足でHOLD。R07-L1全面検収とはしない。R07-L2未着手。元正式版・評価値・分類GISは変更なし。


## 2026-12-24 R07-L1 v0.5 操作検収の追補
- 研究責任者から「重ね合わせのon/off、透明度調整は問題ありません」と実Mac操作結果が報告された。R07-L1共通パネルの **overlay visibility ON/OFF + thematic opacity をユーザー操作確認PASS** と記録。前回のMac画面表示PASSと合わせ、該当操作のゲートを解除。
- AEの5/10/15分類切替、セル・Z03選択/Inspector連動、レポート、ES A05値/原単位、GH50/75、再読込・履歴はこの報告には含まれず、別操作の検収HOLDを維持。R07-L1全機能PASS、R07-L2開始済みと扱わない。元Viewer・計算結果・資産SHA不変。

- 追加の研究責任者実操作報告：「地図レイヤの開閉も問題ありません」。**折畳みパネルの開閉PASS**を前記overlay ON/OFF・opacity PASSに追加。分類切替/カルテ・A05連動/報告/再読込など他の検収は未完了。


## 2026-12-24 R07-L2 v0.6：元A01地価ベクトル・地価代理面からの非破壊派生
- ユーザーの「行きましょう」でR07-L2の地価先行工程を開始。LibraryのA01 v0.8.0元ZIP（SHA 2b75ef8fce624408651db9bbc41dad5c346b7df0d77c43eaf7b620cf3a202fdd）とA02 v0.1原ZIP（SHA 702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9）を実バイト回収。GIS原本GPKGのEPSG32654 MultiLineString 14,417、TIF 431×402 EPSG32654 5band（raw価格、距離、セグメントID、出典、行政コード）、NODATA -9999、元有効格子167245を確認。A02 GPKG gh50=7255, gh75=7264を再読（表示は今回未追加）。
- R07-L1 v0.5から非破壊に独立ES派生v0.6を作成。ROI表示矩形＋200mに交差する道路2413件（元seg_idx+全MultiLineString geometry）をEPSG4326 GeoJSONとしてPrivate ZIPに収録。価格10m rasterは最近傍でEPSG3857 display 1073×1007 RGBAへ変換、NoDataを透明処理（有効1,009,108表示画素）。
- ES地図レイヤに道路vector、価格代理rasterの独立チェックと価格opacity、道路クリックraw診断値の警告を追加。**元A05 27指標変種/81集計、GH50/75、Z03、AE v0.5は不変更**。元Node4件、ES JS構文、派生GeoJSON ID/geometry、PNGと透明NoData、99ファイルmanifest、100 ZIP member CRC PASS。
- Private ZIP `LIT-P6-MAP-LAYERS-001_v0.6_20261224_PRIVATE.zip` 6359991bytes SHA `92d0fba0f141c80a3745bf25aef7d7bba3d6bb9e7c2193381749994b130cec47`、ビルドscript SHA a8e250703125ebe2f783360cac5c4e301a7e5a095573543c8824521a961f22ec、検証script SHA aa9823bfab7b1ebc71a273a98f3eaefa07384180b369dd1e9694cc7398d4ed0b。Library `/LIT_R07_Private/Prototypes/`に3件保存し再取得全byte一致。GitHub公開可能なMD/図版HTML/SVG報告、ASSET/LOCATION/STAGEとLayer Registry v0.2を登録し回読。
- **Mac実ブラウザの地価道路描画/クリック/opacityは未検収HOLD**。価格の単位・再配布許諾・GH科学閾値もHOLD。原路線価/元地価TIF/A05評価・正式AE Releaseは改変せず、原GISデータ自体はGitHubへ公開していない。


## 2026-12-24 R07-L2 v0.6 地価レイヤMac表示の部分検収
- 研究責任者がLIT-ES地図レイヤ折畳み内に地価・道路群が収まっているスクリーンショットを提示。地価代理ラスタON/opacity100%で青黄橙の代理面が実表示され、Z03境界OFF・道路セグメントvector OFF、右セルInspectorは表示維持。**折畳み内の地価コントロール表示と地価代理ラスタ描画はMac視認PASS**。
- 道路ベクトルON/OFF、道路線geometry・原ID/raw値・由来のクリック、地価opacity変更の実操作、地図選択とA05数値・GH50/75の回帰は今回の証拠では未検収HOLD。価格の単位・再配布権・科学承認もHOLD。R07-L2全体のPASSとは扱わない。


## 2026-12-24 R07-L2 v0.6 道路ベクトル・地価代理面操作の研究責任者PASS
- 研究責任者が「地価代理ラスタの実ブラウザ表示はPASS。道路ベクトルの描画や属性クリックは、まだ別途検証が必要です」という前段の助手による留保を明示的に訂正し、**「全部pass」**と報告。対象はv0.6地価関連の地図レイヤ折畳み、ベクトル道路線表示/ON・OFF、道路属性クリック、地価代理ラスタ表示/ON・OFF、透明度調整。ユーザー実機操作に基づき**DIRECTOR_MAC_UI_PASS**へ更新。
- 先行スクリーンショットでは道路OFFだったが、今回の明示的な実機操作PASS報告を新しい検収証拠として採用。個別のクリック結果・操作動画や追加スクリーンショットは回収していないため、証拠種別は`director_reported_mac_interaction_pass`と明記。
- このPASSは**R07-L2 v0.6の地価表示・操作機能**に限定し、価格単位、実取引価格との同一性、原単位の科学的承認、価格データの外部再配布許諾、L2の全予定レイヤ移植、R07全工程の完了を意味しない。基底GISと既存LIT-AE/ES Release・A05評価データ不変。研究科学/利用条件のHOLDは維持。


## 2026-12-24 R07-L2 v0.6 の直前PASS記録を訂正（最新版・優先）
- 研究責任者が実画面の再確認後、**道路セグメントと地価面は地図クリックに反応しない**と明示。アクティブレイヤになっていない可能性を指摘し、複雑になるためクリック照会機能の追加入力を**見送る**ことを決定。
- この記録は前段の「全部PASS」をクリックまで拡大解釈した助手の記録を**取り消す**。直前の`DIRECTOR_MAC_UI_PASS`記述は履歴として保存するが、**最新判定：表示・チェックON/OFF・不透明度PASS、地価ベクトル／ラスタのクリックによる属性取得FAIL/未接続・開発延期（HOLD）**。元のセルInspectorが表示されることは地価面の属性照会PASSではない。
- 右側の既存10mセル照会とA05評価は現在どおり維持。表示のON/OFFだけではactive inspection targetを変えない。将来の独立工程でレイヤ選択・ヒットテスト・クリック優先順位・重なり・価格属性と診断警告・UI検収を設計。今は追修正しない。
- STAGE_REGISTERのR07を`CLICK_INSPECTION_NOT_WORKING_DEFERRED`へ修正、OPEN_ISSUES `P6-MAP-LAYERS-I03`追加。元R07-L2 v0.6 ZIP・登録済みSHAや地価元GISは不変更。科学的単位・ライセンスHOLDも継続。


## 2026-12-24 R07-L2 v0.7 14 GISレイヤ一括追加の資産回収と表示派生
- GEE中心の旧レイヤ群とPhase3の地価・ES原成果を棚卸しした上で、実体回収可能なA01/A02/A03/A04/A07/A08の元6 ZIPをPrivate Libraryから取得。各元ZIPのSHA実照合PASS（一覧は`reports/R07_L2_Batch_14_Layers_v0.1/TECHNICAL_REPORT_JA.md`）。対象は地価の距離・由来、GH A/B・C、PR01/02/04分母、A07 PR05/06候補、EN01/02/04、A08 EN03/04候補の**14種類**。
- 旧R07-L2 v0.6（ベクトル道路＋地価面の表示、クリック照会延期）の独立派生v0.7へ、追加解析レイヤSelect（同時1枚）とopacityを追加。各元TIF指定bandのEPSG32654 431×402 10mからEPSG3857 1073×1007 RGBAへ再投影。表示色に正値2-98%分位を採用、ゼロを表示透明、NID CO₂吸収元負値は濃淡用にabs利用。元GISの値・NULL・符号・A05 27変種/81集計・GH50/75を変更していない。アクティブレイヤ別クリックは追加せず。
- Sourceの6 SHA、14 PNG寸法/SHA、元v0.6 data全ファイルSHA、JS構文、既存Node4件、ZIP122member CRC・内部manifest PASS。Private Libraryへ`LIT-P6-MAP-LAYERS-001_v0.7_20261224_PRIVATE.zip`（6,692,074bytes SHA `1e502ca1a6bbe9ceeb5628c071d477c827e7bc81352cf4443177d551671370cb`）保存・raw再取得完全byte一致PASS。再構築Python、元ZIP SHA、14一覧、MD/図版HTML/SVGを同Private成果へ記録。GitHubには公開可能なメタ情報と報告のみ。
- レイヤ台帳は`LAYER_REGISTER_v0.3.csv`へ45行（旧31＋派生14）に更新し、v0.2の誤った最終列ヘッダを**新しい版で**訂正（元版不変）。ASSET/LOCATION/STAGEとIssue #5を更新。**実Mac Chromeの選択と画像表示は未検収、コンテナChromiumはGPU初期化失敗**。科学的採用・単位・許諾HOLD、GEEのH27土地利用/DEM/LSTは原本確認待ち。元正式Release変更なし。


## 2026-12-24 R07-L2 v0.9 GEE参考のベクトル重ね合わせとラスタ主題の分離
- ユーザー追補指示によりv0.8の道路vectorを単一主題Selectから外し、共通「ベクトルレイヤ」（Z03境界＋道路）の独立チェックリストへ移設。追加GISラスタは元14解析バンド＋価格代理面15種をSelectで排他的に選ぶ。GEE v13の主題Select＋overlay Checkbox＋Opacity思想を継承。道路・ラスタクリックで個別値を取得する機能は研究責任者判断どおり**延期/HOLD**。
- 元v0.8私用ZIPからv0.9を別フォルダ非破壊構築。元データ29ファイルのSHA一致、ES既存Node4テスト、JS構文、模擬MapLibre DOMイベントによるチェックの独立性とroad/rasters切替試験PASS。ZIP `LIT-P6-MAP-LAYERS-001_v0.9_20261224_PRIVATE.zip` 6692832bytes SHA `bc35b41bb8a1b4add19fb065f0df49c049587ce0ae5ad61dac20f4fc02cf934e`、CRC/内部manifest PASS。
- Private Library `/LIT_R07_Private/Prototypes/`にZIP、ビルドPython（SHA662f798305d2b32a6c6ac1cdc20c5007fefe14702a13e4e1dcb32a395f947008）、イベントテストNode（SHA0eee32b23873f565f545a1b250515b2e5ab12809e39552d50a3bd462336967ec）保存。再取得ZIP同一原バイト/sha256 PASS。GitHub公開MD/図版HTML/SVG、ASSET/LOCATION/STAGEを追加・回読予定。
- **v0.9 Mac Chrome実操作は未検収HOLD**。v0.8中間版、v0.7 14レイヤ、v0.6価格面・道路、AE正式派生、ES A05評価/原単位、GIS原本不変更。価格単位/公開許諾/科学的採用のHOLD継続。


## 2026-12-24 R07-L2 v0.9検収・レイヤ登録の自動発見へ
- ユーザーがMac Chromeのv0.9スクリーンショットを提示。Z03境界と道路ベクトルが同時表示され、解析ラスタ選択プルダウンがあり、研究責任者「確認しました。ok」。**GEE方式の画面構成と実描画はMAC_VISUAL_PASS**。クリック地価/道路値取得は依然として開発延期。
- ユーザーの次の要求「新規に生まれるベクトル、ラスターレイヤが登録されればそこに選ばれるようになる」に合わせ、Layer Registry登録とViewer公開可否ゲートを分離した`LIT_Phase3_P6_Layer_Auto_Discovery_v0.1`仕様MD/図版HTML/SVGを追加。登録だけでは配信せず、表示ソース・SHA・CRS・権利・科学的statusがそろう候補のみmanifestから動的ベクトルcheckbox/ラスタSelectを作るR07-L3を新小工程として予定。
- 工程台帳でv0.9実画面PASS／L3設計のみ・未実装、OPEN_ISSUESのP6-MAP-LAYERS-I04、ASSET/LOCATIONのLIT-P6-MAP-AUTO-001、ロードマップを更新。元A05/AE/ES/GISデータ、版別履歴不変更。科学的承認・配布権限は従来どおりHOLD。


## 2026-12-24 R07-L2 茅ヶ崎画像由来道路セグメント位置・欠落監査（優先新記録）
- ユーザーMacスクリーンショットと追補観察：藤沢公式R8線は概ね一致、茅ヶ崎の生成線が北に偏り、南側に欠落。過去のv0.9「OK」は**UI表示の合格**であり、絶対位置・道路線の網羅の科学的検収ではない。
- GitHub A01 v0.7.3`summary.json`のfixed shift 東西−285.202762m/南北＋368.226355m、合成465.758804m、formal_position_approved=falseを実読。v0.7.3のQGISは補正された画像と既存抽出ベクトルの**相対整合**のみ合格。道路ベクトルを一律466m動かす根拠ではない。
- A01 v0.8`build_surface.py`でimage_v072を市町界にintersectionして統合した実コード、R07-L2 v0.6 buildで表示ROI+200m bbox後に32654→4326変換する実コードを読取。現在のv0.9 GeoJSONは総2,413（official_R8 1,878 / image_v072 535；茅ヶ崎240・寒川275・海老名20）。Viewerで独自466m移動は行っていない。市町界clip済み線の南部欠落、BBoxでの選外、源泉原点の可能性をそれぞれHOLD。
- `reports/R07_L2_Road_Vector_Alignment_Audit_v0.1/`へMD/図版HTML/SVGを保存、`LIT-P6-MAP-ALIGN-001`をASSET/LOCATION、`P6-MAP-LAYERS-I05`をOPEN_ISSUES登録。R07工程は表示MAC_VISUAL_PASSと生成幾何HOLDを明示して分離。元価格GPKG/地価TIF/ES A05/成功Viewerは**無変更**。次は切断前画像由来候補の絶対位置比較を独立監査し、補正方向を検証してから次の派生判断を行う。


## 2026-12-24 Phase3-6 Master Catalog・13工程再監査 v0.2
- 起動規程に従い`README.md`と`MANAGEMENT_POLICY.md`、選択したSTAGE/ASSET/LOCATION/OPEN_ISSUES/LAYER台帳と既存ロードマップ、Issue #3〜#7を回読。R07-L3 v0.4のMac Chrome TESTベクトル＋ラスタOFF→ON→OFF（16→18→16）を研究責任者技術ACCEPTとして再確認。
- `STAGE_REGISTER.csv`のR07ステータスを更新。L0/L1/L2のMac表示・L3 Manifest E2EはPASS、ただしR07全体は**部分完了**。Z03地域選択同期、ESプロフィール・相関/比較、AE汎用overlay等は未実施・HOLD。R06/R08/R09/R10は未着手、R11将来HOLD。R00/R01/R03/R04の限定ACCEPT、R02/R02N/R05の保留を維持。
- `OPEN_ISSUES.csv`のI04をL3技術検収済に更新、I05を研究責任者指示どおりIssue #6の将来増分更新テストへ延期。466mのずれは原因未確定で、A01 v0.8.0地価面・元道路GIS・現行Viewerは変更しない。
- [13工程・台帳監査報告](../reports/P6_Master_Catalog_Stage_Review_20261224_v0.2/TECHNICAL_REPORT_JA.md)・[図版入りHTML](../reports/P6_Master_Catalog_Stage_Review_20261224_v0.2/TECHNICAL_REPORT_JA.html)・[原図](../reports/P6_Master_Catalog_Stage_Review_20261224_v0.2/STAGE_OVERVIEW.svg)・[13工程CSV](../reports/P6_Master_Catalog_Stage_Review_20261224_v0.2/STAGE_STATUS_SNAPSHOT.csv)を新規GitHub保存。
- 監査前台帳件数：ASSET83版別/59固有ID、LOCATION177、OPEN_ISSUES62、LAYER45、STAGE13。監査報告自身のASSET/LOCATION1行追加後はASSET84/LOCATION178、件数自体は科学的受入・Mac/Drive全数ハッシュ検証を意味しない。
- Master READMEに報告索引追記、ASSET/LOCATION登録。関係GitHubファイルを再読し整合確認。技術報告のブラウザ描画を実機で全検査したわけではなく、HTML/SVG構成と相対リンクのソース照合にとどまる。研究責任者が次工程を選ぶまでAgentは自動進行しない。


## 2026-12-24 R06-0 系譜監査（R06-1未着手）
- Master README/管理規程・R06工程表、ES専門台帳、A03/A04/A05/A07/A08既存config/RUN_MANIFEST、K19既往検証、R05-A1 v0.3系譜、Master Script/Run/Computationを選択照合。新GIS計算・DB更新は0。
- A05 27変種をA02=5/A03=8/PR03 v0.1.1=1/A04=3/K14=3/A04-K18u=7に区分。A03 configの9シナリオ・15個value_idは登録45値に15/15存在。ただし**最終A05出力行に個別value_id/rule_id/run_idを記録していないため0/27証明**。その欠落を修復推測せずHOLD。
- 既往K19監査45/45規則・312/312系譜、41算術一致/1不一致/3保留は今回再実行していない。A07/A08の9新指標候補はA05旧27に自動統合しない。
- [R06-0 MD](../reports/R06_0_Provenance_Audit_v0.1/TECHNICAL_REPORT_JA.md)／[図版HTML](../reports/R06_0_Provenance_Audit_v0.1/TECHNICAL_REPORT_JA.html)／[系譜CSV](../reports/R06_0_Provenance_Audit_v0.1/A05_27_LINEAGE_MATRIX.csv)／[チェックJSON](../reports/R06_0_Provenance_Audit_v0.1/SOURCE_CHECKS.json)をGitHub保存し、ASSET/LOCATION、README、STAGE R06、OPEN_ISSUES I01へ登録。Private A05 ZIP原バイトの今回独立回読は未実施。
- 状態：`R06-0_SOURCE_LINEAGE_STRUCTURAL_PASS__FINAL_ROW_LINK_HOLD__DIRECTOR_GATE`。R06-1以降は研究責任者の明示的ACCEPT待ち。

## 2026-12-24 R06-1 ScenarioOverride契約試作
- R06-0検収後、R06-1単独工程としてPython ScenarioOverride検証/保存コードを独立生成。P6-02 v0.2、R06-0系譜、12指標台帳を選択回読。A05最終係数・規則・Runの未確認を補完しない。
- hard gate：単位、係数/指標ID、分母、stock-flow、NULL・秘匿、権限、根拠。soft warning：年次、地域、来歴不足。正式承認の自己申告を拒否しapprovedモードは外部検証までHOLD。計算Runnerなし、既存DB・GIS・Viewer不変更。
- 合成EN03 fixtureのPython14/14試験PASS、create-only重複拒否・canonical SHAを検証。公開可能ソース/ログ/図版入りHTML/MD/SVGをZIP化（12260 bytes、SHA `5a43b9e61fe86f9705c497367a4355a2a7aec96fdf329e11c39ac26235fcc283`）。Library再読byte一致・ZIP CRC/個別SHA PASS。
- [R06-1 MD](../reports/R06_1_Scenario_Override_Contract_v0.1/TECHNICAL_REPORT_JA.md)・[HTML](../reports/R06_1_Scenario_Override_Contract_v0.1/TECHNICAL_REPORT_JA.html)。ASSET/LOCATION、STAGE R06、OPEN_ISSUES I02とIssue #9登録。R06-2は未着手、研究責任者検収HOLD。


## 2026-12-24 R06-2 合成診断Runner実装・段階検収
- 既存R06-1 `src/scenario_contract.py`を入力として独立Runnerを作成。Decimal計算・活動量の分母/単位・欠測/秘匿・正確な入力fingerprint・Run SHA・create-only保存を実装した。Trusted resolverがないため実データは拒否しA05基準との厳密な比較も拒否。
- `python -m unittest discover -s tests -v` 19/19 PASS。仮想例2600、合成基準2380との差220。**研究実績値ではない**。
- ZIP 12157bytes SHA `2c246e44ff4f04c3f890884417aa2ea702b066ed15a1f5b074b395fcd4329df9`、内部CRC/7 SHA PASS、Private Libraryに保存後再取得byte一致。MD・図版HTML・原図をGitHubへ保存・登録。
- 工程R06はR06-0構造、R06-1契約、R06-2合成Runnerの部分PASS、R06-3 Viewer・実データ接続は未着手。R06-2研究責任者検収待ち、旧DB/Viewer/地価面/A05不変。


## 2026-12-24 R06-3 Viewer診断操作の別派生試験
- R07-L3 v0.4 Mac受入済Viewer ZIP、R06-2合成Runner公開コードを既存Libraryから選択取得。元Private Viewerを別資産ID `LIT-P3-R06-3-001` v0.1へ複製し、右A05パネルに架空シナリオ入力/差分/リセットを実装。JS BigIntで小数演算し、A05実データやR06-2 Python Runnerは参照・呼出・上書きしない。
- 元Viewerの3ファイル（index.html/style.css/evaluation_panel.mjs）を変更、その他byte一致。JS構文3・Node既存5＋追加1 PASS。コンテナPlaywrightでのlocalhostページ試験は `ERR_BLOCKED_BY_ADMINISTRATOR`のため未検収、Mac Chromeも未実施。画面が動作したと断定しない。
- Private ZIP 6777736byte SHA256 `4124b7849562e10d2ad6bd308409d1b54034bfbc27e3a802190d6d5a43ce826c`、ZIP CRCと内部sha、Library保存後raw取得byte一致。図版[HTML](../reports/R06_3_Scenario_UI_Prototype_v0.1/TECHNICAL_REPORT_JA.html)・[MD](../reports/R06_3_Scenario_UI_Prototype_v0.1/TECHNICAL_REPORT_JA.md)。ASSET/LOCATION/OPEN_ISSUES/STAGE/Issue #11登録。研究責任者検収待ちで停止、R06-4実行なし。


## 2026-12-24 R06-3 Mac Chrome画面受領
- 研究責任者がMac Chrome `127.0.0.1:8790/lit-es-viewer/#evaluate`の画面を提示、「ok」と応答。TESTパネル、架空1000世帯、係数2.38/2.60、基準2380/変更2600/差220の表示、既存R05読取専用情報・警告の保持を視認。これは**Mac画面・既定値の限定PASS**。
- 係数2.80変更後の再計算、負値拒否、リセット、地図セル/GH50/GH75回帰は画像から独立検証できないためHOLD。実係数DB/A05・R06-2 Python Runner結合、正式Run生成・科学的承認は未実装。
- [Mac Chrome受入記録](../reports/R06_3_Scenario_UI_Prototype_v0.1/MAC_CHROME_VISUAL_ACCEPTANCE_20261224.md)をGitHub保存、Issue #11、STAGE_REGISTER R06、OPEN_ISSUES I04を更新。旧Viewer/GIS/係数/評価は不変、R06-4未着手。


## 2026-12-24 R06-3 Mac操作試験の最終追補
- 研究責任者Mac Chromeの一連の画像から、既定1000×2.38/2.60、変更後の+400/-800差分、GH75/GH50文脈追随、負数`-1`の拒否`VALUE_FORMAT_OR_NEGATIVE`、初期値復帰1000/2.38/2.60、2380/2600/+220を確認。先の「負値拒否判読不能」は誤判定として訂正。
- [Mac操作検収](../reports/R06_3_Scenario_UI_Prototype_v0.1/MAC_CHROME_INTERACTION_CLOSEOUT_20261224.md)、Issue #11、STAGE_REGISTER R06、OPEN_ISSUES I04を更新。**架空シナリオUI操作PASSと実A05・係数DB・Python Runner・正式Run統合HOLDを分離**。研究責任者が次工程を明示するまで停止。


## 2026-12-24 R06-4 Agent作業契約の登録（実行前）
- 研究責任者の「そうしてください」を受けR06-4を合成fixture限定の増分再計算・再現性検証Agent作業として切出し、GitHub [Issue #12](https://github.com/wyan60/LIT/issues/12)に既存R06-2 Runnerの回収/SHA、依存グラフ、dirty-set更新、変更外SHA一致、full対incremental差分、異常入力、MD/図版HTML/原図、Script/Run/Workflow/Asset/Locationの登録と研究責任者ゲート停止を定義。
- 本操作は**委任契約の登録のみ**。Work Agentの外部起動・合成再計算・新Runnerの生成は未実施。R06-4の状態を成果PASSに変更しない。元A05、SQLite、GIS、Viewer、既存Run一切不変。


## 2026-12-24 R06-4 増分再計算・再現性検証（合成限定）
- R06-2既存ZIP実体をLibraryから回収しSHA一致、`scenario_contract.py`と`diagnostic_runner.py`をバイト不変REUSE。新規DAG `incremental_graph.py` と合成fixture、dirty-set Runを別版作成。リアルなA05/SQLite/GIS/Viewerは対象外。
- 既存19テストと新規21テスト、40/40 PASS。依存ノードA/AB/TOTALのみ変更、B/Cをキャッシュ再利用しノードSHA完全一致。full/partialの値/Run fingerprint一致、別空ディレクトリでの4JSON再実行バイトSHA一致。
- 初回4失敗はテストのpreviousにbaseline全体を渡した契約不一致で修正。DECISIONSに記録、修正後再テストPASS。合成5ノードにおける更新対象3、再利用2（40%のノード再計算省略）。実GIS計算量・性能改善を証明したわけではない。
- `LIT-P3-R06-4-001_v0.1_20261224_PUBLIC.zip` 28031bytes SHA `4be154f84e99df344926d5be0d1a6359e52c2e2b264d7d0c014afca59ff91f80` ZIP CRC/22ファイルSHAとLibrary raw byte一致。GitHub [図版HTML](../reports/R06_4_Synthetic_Incremental_Validation_v0.1/TECHNICAL_REPORT_JA.html)、[MD](../reports/R06_4_Synthetic_Incremental_Validation_v0.1/TECHNICAL_REPORT_JA.md)。MasterのAsset/Location、Script2、Run3、Workflow1、Computation1、Issue I05と工程表R06更新。
- **R06-4_SYNTHETIC_INCREMENTAL_AND_REPLAY_PASS / REAL_A05_HOLD / DIRECTOR_GATE**。実A05最終行係数・規則・Run系譜未確認、科学的承認・一般公開の権利未決。研究責任者が検収するまで次工程へ進まない。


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
