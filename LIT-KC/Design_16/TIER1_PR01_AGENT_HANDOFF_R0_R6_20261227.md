# LIT Tier 1 Agent 実行依頼 — A05 PR01旧行来歴監査（R0–R6）
2026-12-27 / Issue #54 / 状態: AGENT HANDOFF READY（実行未着手）

## 0. 目的・範囲
既存A05原本に記録された `PR01_Forest2024` の数値2,622行と同一系列のNULL行について、元のValue・Rule・Evaluation Runと結果行との歴史的な結合証拠を調査する。既存のデータ・知識・演算系譜は連結済みと扱い、不足する「実際にこの行を作った」という認証証拠を識別する。結果は `ROW_VERIFIED` と `ROW_TRACE_CANDIDATE` を明確に区別する。全36系列へ証拠なしに拡張しない。

## 1. 実行前に必読する正本
- `LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md`（同一runで再読不要）。
- 対象の `ASSET_REGISTER.csv`, `LOCATION_REGISTER.csv`, `RUN_REGISTER.csv`, `SCRIPT_REGISTER.csv`, `WORKFLOW_REGISTER.csv`, `COMPUTATIONAL_ASSET_REGISTER.csv`, `AUDIT_LOG.csv` の必要レコードだけを確認する。
- `LIT-KC/Design_16/LIT_KC_TIER1_A05_PR01_ROW_ATTESTATION_PREFLIGHT_20261227.md` および `*_GATES.csv`。
- Issue #51（36系列の既存HOLD）、#52（A05/A07/A08原本コードと監査）、#53（Tier0外部27/27バイト照合）、#54（この依頼）。G4 shadow NO-GOを維持する。

## 2. 原本取得（必ず直接接続を先行）
- `ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip` の実体をMaster CatalogのPrivate Library登録先から段階検索・取得する。既往記録では16,727,397 bytes、ZIP SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`。登録済みのDrive / GitHub系譜も選択探索し、再アップロードを既定としない。
- 実体を取得できなければ `NOT_ACCESSED` とし、その工程は停止。元ファイルの不足を「不存在」とは記載しない。
- 元ZIP・SQLiteを変更しない。SHA256、ZIP CRC、内部manifest、SQLite `PRAGMA integrity_check` を読取で確認する。

## 3. R0–R6連続実行（各ゲートの結果を記録。ただし途中HOLDでも監査可能な範囲を継続）
R0. 原本ZIP/SQLiteのsize、SHA256、manifest、CRC、DB integrity、既存総行数の実体検証。
R1. SQLiteを `mode=ro`（必要ならimmutable=1）で開き、テーブル/キー/制約と `PR01_Forest2024` の数値2,622行・NULL行の件数・重複を検査する。推測した行キーを既存主キーとして断定しない。公開資料に非公開の座標・個別値・機密情報を混入しない。
R2. 元 `workflow/integrate.py`、`config.json`、`INPUT_MANIFEST.json` と既存原単位台帳から、歴史的Value/Ruleの識別可能性を調査。単に同じ係数や式が存在することでは「当時実使用」に認証しない。
R3. 当時のRun記録（元Run ID、コード版、config、27入力fingerprint、出力、実行日時、主体/環境等）の有無を監査。T4の新規1地域診断Runを旧A05へ遡及割当てしない。
R4. 元のValue・Rule・Runを各行へ一意に結びつけられる場合だけ `ROW_VERIFIED`。候補式の適合や再計算一致は `ROW_TRACE_CANDIDATE` にとどめる。個別行の非公開判定表には `row_key,evidence_ref,value_id,rule_id,evaluation_run_id,status,reason` を保持し、証拠なしのIDはNULL/HOLDにする。
R5. 元PR01のNULLを適用不能/未算定/欠測などに根拠付き分類できるか検証。判別不能は `UNKNOWN/HOLD`、ゼロ置換禁止。
R6. 研究目的・原本/入力/版/SHA・手順・数量表・表/図・検証ログ・限界・科学的判断待ち・再現手順を日本語で詳細記録する。Markdown・図版入りHTML・プレビュー可能な日本語PDF・CSV・Python/SQL検査コードと設定・Run manifest・SHA256SUMS・ZIPを新資産ID/新バージョンで作り、図版・リンク・日本語を検査。

## 4. 保存・検収
公開可能な匿名化概要・スクリプト・HTML/MD・検証状態はGitHub。原本ファイル・行別キー・非公開数値・完全証拠は指定の既存Google Drive `GeoAI Platform/C_series/LIT開発` の正確な保存先に別版保存する。必要なら所定のmacGPT保存先を事前に特定する。GitHubとDriveへ実書込→再取得→SHA/CRC→Master Catalog ASSET/LOCATION/SCRIPT/RUN/WORKFLOW/COMPUTATION/AUDIT_LOG の関連行更新→回読をすべて行う。元のA05・原単位DB・Viewer・正式Knowledge Coreへ書込禁止。証拠未取得・保存未完了はHOLD。

## 5. 停止条件と成果提示
- R0–R6の監査・保存が終わった時点で研究責任者ゲートで必ず停止。次系列へ自動展開しない。
- 認証不足でも「できた証拠／足りない証拠／発見した原本所在／有効な後続選択」を報告し、推定でPASSにしない。
- 技術検証と科学的妥当性、本番shadow稼働を分離。36系列全体の `ROW_VERIFIED` は独立証拠が得られるまでHOLD、shadow NO-GOを維持する。
- Agentの成果物はコード、実体/所在、実SHA、ログ、報告、検査結果、残課題、検収状態の一式。口頭完了宣言だけでは受入不可。

## 状態
これはAgentへの委任仕様であり、GitHub登録だけではAgentが実行したことを意味しない。