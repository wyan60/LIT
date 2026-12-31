# Phase4-G5 非破壊実行記録（2026-12-31）

> 状態: **機械検証済み再構成候補／研究責任者最終受入HOLD**
> Issue: https://github.com/wyan60/LIT/issues/76

## 元資産とアクセス
- Macで2026-12-31にG4 GUI 6画面が研究責任者により **USER_PASS**。
- Agent環境からそのMac検収済みディレクトリには直接アクセス不可 (**ACCESS_HOLD**)。
- ChatGPT Libraryから回収した旧G4 v0.4.5の元ZIP（79,048,322 bytes、ZIP CRC PASS）を不変の入力とし、会話で承認済みのSHA固定HTML変更スクリプトを隔離環境に適用。
- 復元した画面HTMLのSHAは承認済みCombined Final GUIスクリプトの期待値と一致。**Mac原本バイト一致の認定ではない**。

## G5-01 起動
派生新規候補に限り、旧HTMLハッシュと現HTMLが不一致となる `RUNTIME_PARTIAL_STATE`、`UI_OVERLAY_SHA_FAILURE`、`G4_ASSET_SHA_FAILURE` の原因を修正した起動コードを生成。元F91/RC8 `verify()` と親ZIP SHA/CRCチェックを保持し、元コード・原本ZIPは改変しない。起動 `--verify-only` **PASS**。

## G5-02/03 再構成候補
- Artifact: `LIT-P4-G5-RECONSTRUCTED_v0.1_20261231_PRIVATE.zip`（正式Releaseではない）
- SHA256: `9158e14a300e4b19c83b6445f182ea445249754bb7678d3850bca2610bc3ee5d`
- Size: **158,798,953 bytes**、**1,147 members**
- ZIP CRC・内部ファイルSHA・クリーン展開・原本 `verify()` **PASS**。
- 実HTTP配信12経路（トップ、shell、Dashboard、Graph、関連CSS/JS/JSON、AE/ES/LI）**12/12 HTTP 200**。
- Mac実機で新ZIPのGUI再検収は未実施（**HOLD**）。

## G5-04 詳細報告
既存Phase1–4総合技術報告・利用ガイド初版と本会話の実GUI画像を再利用し、新しい詳細報告（10頁PDF、自己完結HTML、MD、図版原本・図表/状態一覧）とユーザーズガイド追補（4頁PDF）を別版で作成。**現Runtime候補の正式文書受入ではなく文書・証拠パッケージ**。
Artifact `LIT_G5_EVIDENCE_v0.1_20261231_PRIVATE.zip`（18,495,533 bytes、SHA256 `b246b05d72302e5517cbb74765f596e73079c96a56fbbb642f561679839050a8`）。

## G5-05 保存・再取得検証
Google Driveの既存 `GeoAI Platform/LIT_Phase4_Knowledge_Boundary` 配下の新しい `LIT_G5_20261231` フォルダへ、文書成果とRuntime分割ファイル5件＋結合検証スクリプト＋manifestを保存。
- 文書PDFとRuntime一部についてDrive再取得SHAが一致。
- Runtimeは38MB×4と末尾6,798,953 bytesへ分割。**5/5件をDriveから実体再取得し、部分SHA一致および元ZIP全体SHA一致を確認した。**
- Private資産本体はGitHubへ公開しない。
- 旧Mac原本と新候補との実体比較、および新候補のMac GUI検収は **HOLD**。

## 科学的・公開上のゲート
- 科学的原単位採用・意味対応・未知の因果は引き続きHOLD。
- Phase3 RC8 / F91–F95 / 正式KC / AE・ES・LI原プログラムは変更なし。
- 正式一般公開・Runtime配布版リリースは研究責任者の別承認が必要。
- 本報告の機械PASSはG4既往のMac GUI USER_PASSを置き換えない。

## 2026-12-31 詳細報告v0.2の保存回読追補
- `TECHNICAL_REPORT_DETAILED_JA_v0.2.pdf`、対応自己完結HTML・MD・図版原本、ユーザーズガイド初版追補を新しい文書ZIPとしてDriveの同フォルダへ保存。
- `LIT_G5_EVIDENCE_v0.2_20261231_PRIVATE.zip`: **25,574,249 bytes**、SHA256 `89998c67608ff90760dbc99db5230c8b6fc5fdcec6ff194565b835ced865039e`。
- Driveからv0.2 ZIPと11頁PDFの実バイトを再取得しローカル生成物とのSHA一致を確認。HTML画像10点はすべてdata URIであり未解決参照0。
- 技術報告の最新記録はv0.2。v0.1を歴史版として保持し、既存正本を上書きしない。
- Runtime再構成候補のMac検収済み原本とのバイト一致と研究責任者による新パッケージ正式受入は継続HOLD。
