# LIT Provenance Framework — G2 実行者信頼・権限運用契約（2026-12-27）

**隔離・模擬IDポリシー検査20/20 PASS／本番認証・Phase2正本・正式KC導入HOLD**

## 機能分離
- `EXECUTOR`：特定指標に限定された診断Runのみ。科学的ADOPTや旧A05のROW_VERIFIED遡及認証は禁止。
- `SCIENTIFIC_REVIEWER`：独立審査。正式採否は研究責任者が別ゲートで決定。
- `REGISTRY_AUDITOR`：データ・計算・判断証拠のSHA/権限/再演算の監査。
- `KEY_CUSTODIAN`：鍵発行・保管・失効・ローテーション。実行や科学的判断とは職務分離。

## 本番の必須前提（未達）
1. Phase2/Phase3正本の現物確認と版・スキーマ・SHA合致。G1-bでPhase2正本未アクセス。
2. 実組織の本人同定、所属・権限の登録、実行範囲と時効、有効な信頼アンカー。
3. 秘密鍵保護・ローテーション・失効、nonce/Run一意、正規化レシートへの署名。
4. 別経路の原データ再取得・独立再演算・署名と適用条件の照合。
5. 科学的用途・精度・採否の判断は実行者認証から独立。
6. まず外部Registryのshadow mode。既存SQLite/A05/Viewer無変更で開始・切離し可能であることを別検収する。

## 実行した独立検査
新規インメモリSQLiteで `principal`・`credential`・`grant_scope`・`accepted_request`・`decision_record` の5表を試験。誤指標、鍵期限切れ/失効、権限外の科学採否、未知/未検証ID、nonce/Run重複、偽署名フラグ、証拠SHA不一致、Phase2未検証、本番DB書込要求をFail-Closedとする**20/20 PASS**。試験内の成功2件は模擬要求であり、実データRunではない。

**限界**：実署名生成、外部本人認証、実鍵の保護・運用、実組織による正式権限審査、Phase2 SQLite実体取得は実施していない。今回の`signature_valid`は試験用ブール値であり、T9の一時Ed25519試験の成果を上回る認証証明ではない。G2-04のNDVI–AE-PCAはNDVIの中間FormulaでありEN02炭素フロー直接式ではない。

**研究責任者ゲート**：技術的ポリシー契約PASS、`PRODUCTION_AUTHENTICATION=HOLD`、`SCIENCE=HOLD`、`PHASE2_ORIGINAL=HOLD`、`SHADOW_LIVE=HOLD`。次工程は資格運用方式の決定またはPhase2原本アクセスの確立であり、現時点で本番移行に進まない。詳細HTML/PDF・試験コード・CSV/JSON・SHAは非公開保存。