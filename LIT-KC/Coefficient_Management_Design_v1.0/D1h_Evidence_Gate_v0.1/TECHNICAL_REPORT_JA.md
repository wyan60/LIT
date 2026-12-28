# D1h v0.1 — D1f×D1g既存公開原本の読取専用照合

2026-12-28｜研究工程：LIT-KC D1技術検収準備｜**PUBLIC_CROSSCHECK_PASS / PHYSICAL_DB_HOLD / SCIENCE_HOLD / ARCHIVE_PARTIAL**

## 目的と原本
D1fのPhase2文脈変数候補76組と、D1gのPhase3 36系列の既存コード証拠表を**再計算せず**、GitHubの公開原本から直接取得して照合する。再発見した正式登録：
- `D1f_Dictionary_Review_v0.1/PHASE2_CONTEXT_CANDIDATES.csv` / Git blob SHA-1 `7f3dd26b7530cbf6b5dd8623ef1ca9625b00ae8e`。
- `D1g_Code_Input_v0.1/D1G_36_CODE_EVIDENCE_VS_CONTEXT.csv` / Git blob SHA-1 `fc9d78dea7b742f2858c7c25fac9b2244fb908bc`。
- 既存D1g報告はK2経路を再利用したもの。36系列の個別旧Run真正性やPhase2 DB実体の連結を意味しない。
- Master Catalog `LOCATION_REGISTER.csv` にD1f/D1gのGitHub、Google Drive ZIP/PDF/HTML所在あり（既往保存証拠）。本検査はDrive原本の新規バイト取得・照合を行っていない。

## 公開CSV突合結果
| 検査 | 結果 |
|---|---:|
| D1f組合せ行数 | 76 |
| 一意な `series_key::phase2_metric_id` | 76 |
| D1f候補ID（D1E-001..036） | 36 |
| D1fのPhase3系列数 | 36 |
| Phase2指標種類 | 17 |
| D1gシリーズ行数／ユニーク系列数 | 36／36 |
| D1f系列がD1gに存在する割合 | 76/76 |
| D1g CODE_PATH_CONFIRMED | 18 |
| D1g DOWNSTREAM_CONFIRMED_UPSTREAM_HOLD | 17 |
| D1g NO_EMITTED_RESULT | 1 |
| Phase2→Phase3正式計算入力リンク | **0** |
| 科学的正式採用 | **0** |

## 特定した前処理コードの問題
`LIT_KC_D1g_preflight_v0.1.zip`の`d1g_relation_gate.py`は`candidate_id`単独を一意キーとする。しかしD1f公開CSVの76組は36個の候補IDを共有するため、そのまま適用すると実在する40件の追加行が誤った重複判定となり、さらにPhase2/Phase3列名の取り違えが生じ得る。正しい組合せキーは少なくとも`series_key + phase2_metric_id`であり、`candidate_id`は系列候補グループIDとして保持する。preflight v0.1は本番76組の正式検収に**使用不可**（合成試験PASSは保持）。

## 生成したread-only結果
`D1h_76_CONTEXT_VS_CODE_READONLY.csv`：76組すべてに一意な`pair_key`、Phase2指標、Phase3系列、既存D1gコード証拠水準・説明変数名、HOLDと出典を記録。全行`SEMANTIC_CANDIDATE_ONLY`・`NOT_VERIFIED`相当。D1gの上流コード経路とPhase2辞書変数との連結を混同しない。

## 実証と未検証の境界
公開CSV2件のGitHub API実体を取得して照合したことは新規事実である。Git blob SHAはGitHubオブジェクトの識別子であり、原SQLite DBのSHA-256とは異なる。Mac原本のPRAGMA/quick_check、Rule/Value/Runの直接JOIN、DriveのZIP再取得SHA・CRC、正式権限署名は**本工程では未検証**。旧A05の108 ID欄も引き続きHOLD。

## 次の実行可能工程と停止ゲート
1. 複合キー対応にpreflightを改訂し、76行の重複・欠測・誤分類を合成および公開CSVで再試験。
2. 登録済みDrive ZIP/Private Library内の実体を選択的に取得し、SHA、CRC、原本のID/Run系譜を確認。取得できない場合は`ACCESS_HOLD`を維持。
3. PDF/図版内包HTML/検証コード/ZIPを新バージョンで保存し、GitHub・Drive双方の実体回読後のみCatalogとAUDIT_LOGで正式保存を記録する。
4. 研究責任者のD1検収ゲートで停止。D2 Viewer本番接続、原単位変更、科学的ADOPTEDは行わない。

**検収状態：公開登録資産の構造照合PASS、物理原本・科学採用・正式保存の完了宣言はHOLD。**
