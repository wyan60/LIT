# R04-A1 Agent委任指示書 v1.0：LIT-AE Z03レポート既存資産・差分調査
2026-12-23｜Phase3-6 R04｜状態：HANDOFF_READY / AGENT_NOT_LAUNCHED

## 目的と今回の作業範囲
研究責任者が決定した「一工程ずつAgentが作業し、人間の判断・検収で必ず停止」を遵守する。R04全体を一気に実装せず、**R04-A1：GEE Explorer β v13 Z03レポート機能をLIT-AE Phase2正式Releaseの既存資産へマッピングし、再利用可能なソース・表・差分を回収**するところまでを1回の委任対象とする。既存証拠を探す前に新規集計・大規模再計算をしない。

## 起動時に読込（小さく段階的に）
1. GitHub `wyan60/LIT/LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` を各1回読む（全台帳一括走査は禁止）。
2. 必要な `ASSET_REGISTER.csv`、`LOCATION_REGISTER.csv`、`SCRIPT_REGISTER.csv`、`RUN_REGISTER.csv` と関連専門台帳の**R04・Phase1/2に関係するレコードだけ**照合。
3. `specifications/LIT_Cross_Phase_Specification_v0.8.md`、`reports/R04_GEE_Z03_Report_Recovery_v0.1/R04_RECOVERY_SPEC.md`、`roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/STAGE_REGISTER.csv` のR04行を確認。
4. 既存Agent引継ぎ契約 `LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/tool/AGENT_HANDOFF.md` を守る。

## 照合対象
**GEE原典（GitHub wyan60/note）**：
- `C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-06_Explorer/scripts/LIT-P1-06b_Explorer_Beta_v13.js`。関数 `buildReportWorkspace()`、`LIT_Z03_Report_v04`、getDownloadURLの6出力。
- `C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-06_Explorer/reports/LIT-P1-06b_Report_Print_v04.html`。PDF完成は未証明、F55として保留。

**ローカルLIT-AE**：
- 正式Release（読取専用）`~/LIT/LIT_Phase2_v1.0/release`。先行R00は630ファイル、SHA台帳629件PASS。元の受入SHAを変更しない。
- 成功版UI派生資産 `~/LIT/LIT_AE_UI_v0.3`、検証済Private Library `/LIT_UI_Private/Accepted_MAC_Archives/LIT-P3-UI-001_v0.3_20261223_PRIVATE.zip`（既存UI版は保持し、今回触らない）。
- Phase2 07f2/07f3の地域カルテ、空間分析UI、API Python/SQLite/Parquet、85指標とZ03集計の既存結果、その他は実体が所在確認できたものだけ。

## 回収・比較タスク
1. 元GEE v13の**レポートcontractフィールド**（Z03、AE5/10/15、地域幾何2015、GeoFM2017、summary、composition、structure、85 metrics、figures、notes）を抽出。値がないフィールドを発明しない。
2. CSV 6系列（z03、cards、composition、structure、pairs、classpatch）のフィールド一覧、行数の**元実装が期待する数**とローカル実データで実測できた行数を別欄に記録。期待数2635/31/30/3/190/30を無条件に各地区の行数へ流用しない。
3. 正式Releaseと保存済みRunに存在する既存データ、表示UI、API、DBテーブルを**ファイルID・パス・列・SHA・適用領域・検証状態**付きで対応づけ、REUSE/RECOVER/UPDATE/NEW/HOLDを判定。
4. 元GEEの検証条件（85指標一意、N_valid+N_missing=N_class、面積保存、ROIのみ、区分版と時点差）とローカル適用時の不一致・欠落を証拠つきで記録。
5. 次の小工程R04-A2で実装すべき**最小adapter/APIとUI差分**の技術設計・テスト計画を作る。ただしこのA1では実Viewerのソース変更・正式Releaseの変更・新規計算をしない。

## 禁止事項
- LIT-AE Phase2 `release/`、`viewer_dist/`、`LIT_AE_UI_v0.3/`、既存R02/R03 UI、原データ/係数DBを上書き・移動・削除しない。
- LIT-AEのAE15とLIT-ESのES16をID/名称一致でcrosswalkしない。ESの原単位・GH50/GH75の科学的承認は今回対象外。
- `PDF PASS`と記録しない。GEEからPDFが自動出力されたとの主張は不可。
- 非公開原GIS/価格/個票/ライセンス未確認の資料をGitHubへ公開しない。
- R04-A2実装、R05など**次の工程を開始しない**。ユーザーの検収までSTOP。

## 必須納品物（独立成果識別）
- `R04-A1_ASSET_DIFF_REGISTER.csv`：原GEE項目→Releaseの実ファイル/DB→不足/検査状態。
- `R04-A1_CSV_CONTRACT_REGISTER.csv`：元6CSVの列・行期待、ローカルの測定/未測定、NULL処理、出典。
- `R04-A1_API_METHOD_MAP.md`：使えるデータ経路/Adapter境界と再利用判定。
- `R04-A1_TECHNICAL_REPORT.md` **および図版入り `.html`＋SVG原図**。
- `RUN_MANIFEST.json`：実際に使用したcode/input/設定/コマンド/終了状態/ログ/検証/成果物SHA・サイズ/公開区分/依存fingerprint。
- `OPEN_ISSUES.md`、検収チェックリスト。現物へのアクセス不能は「NOT_ACCESSIBLE」として明示し、不存在と混同しない。

今後新規ZIPを作成する場合は`LIT_Master_Catalog/ARTIFACT_NAMING_POLICY_v1.0.md`に従い、**新規資産IDをASSET_REGISTERへ登録したあと** `<ASSET_ID>_<VERSION>_<YYYYMMDD>_<PRIVATE|PUBLIC>.zip`と同名展開ディレクトリを使用。今回の指示書自体を納品物と混同しない。

## Agent終了時の受入ゲート
**STOP_AT_DIRECTOR_REVIEW**。進捗レポートだけでは完了ではない。親側は実成果を回収し、SHA/実体、原典照合、MD/HTML/SVG、台帳記録、Readbackを検査し、研究責任者へPASS/HOLDと残課題を提示する。研究責任者の明示的な検収判断があるまでR04-A2へ進まない。

## 状態
`ASSIGNMENT_PREPARED`。**このチャットではAgentを直接起動していない。** 起動する場合はChatGPT Workで本指示書を指定して単工程実行する。
