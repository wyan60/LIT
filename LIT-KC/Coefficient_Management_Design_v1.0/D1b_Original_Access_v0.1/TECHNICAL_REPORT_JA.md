# D1b 正式原本探索・既往証拠再照合（2026-12-28）

**資産** `LIT-KC-D1B-ORIGINAL-ACCESS-001`。**EVIDENCE_REUSED_PASS / FORMAL_ORIGINAL_NOT_ACCESSED / D2_HOLD**。

## 実際に実施
Master Catalog・Google Drive・Private Libraryの対象所在を選択再探索。Private LibraryのG1監査、Tier0 36系列、Tier0 Run証拠の**3つの既存ZIPを現物取得、実バイトSHA256・CRCを再検証**し、G1監査JSON・Tier0検査JSONを読み返した。3 ZIPのメンバーリストに正式Phase2 Knowledge Core / Phase3原単位DBのSQLite原本はなし。今回直接SQLiteでPRAGMAを行ったという主張はしない。Phase2正式原本の既知Macパスは `~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite`（現環境からアクセス不可）。

## 既往G1結果を再照合
|項目|旧K14|Phase3 v02|
|---|---:|---:|
|表数|17|17|
|coefficient_values|40|45|
|applicability_rules|20|56|
|calculation_rules|15|18|
|evaluation_items|12|12|

G1監査記録に含まれるv02 SQLite SHA256は `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`、Phase2既往監査SHAは `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`。いずれも**今回の正式原本バイト再検証ではなく二次証拠**。Tier0の原検査JSONは12指標・36系列（A05 27＋A07/A08 9）、旧Value/Rule/Run履歴HOLDを再確認。45係数値と36系列の違いを混同しない。T5/T7は前工程D1で実SQLite直接検査済み（今回は無用な再計算をしない）。

## 現在の接続判断
- Phase2正式KC原本：**NOT_ACCESSED**、不存在の断定なし。
- Phase3正式係数DB原本：**NOT_ACCESSED**、既往G1現物監査を保持。
- D1独立RegistryのID照合：既存PASSを維持、今回新しい真正性昇格なし。
- U01〜U03正式DB Read Adapter：**HOLD**。表示専用試作が必要でもメタデータ/研究用デモと本番を区別。
- 原本DB、旧A05、EN01炭素算定、Viewer/C2派生、科学的採用：**一切変更なし**。

## 保存
- [閲覧用PDF](https://drive.google.com/file/d/1Tq-OufbFz6XGOk6-eNYpSi1hf3Fho-YZ/view)
- [図版（既往監査の版差）埋込HTML](https://drive.google.com/file/d/1A0iuWkTro0HqYzDOsFvZT3aI_BQE9LJ0/view)
- [技術報告・CSV・JSON・SVG・検査コード・SHA256SUMS ZIP](https://drive.google.com/file/d/1zZ1Ohs3MOPsqWEtcF7PUQFosFAQ5dzeG/view) 15451 bytes、SHA256 `93c9413dea6729f805d568dbfa3c45d5fc72b8354f95958503d93a6fd7683020`。CRC PASS、Driveサイズ・SHA完全一致。正式原本SQLiteは含まない。
- [17表の既往スナップショット対照CSV](https://drive.google.com/file/d/1PU00esJwp0CqbbLiU0bMf1plM1laTAWd/view)

**次ゲート：**既存正本への認証済み読取経路を確保してから現物SHA/PRAGMA/ID検証。現時点のD2本番接続は禁止。研究責任者判断で停止。
