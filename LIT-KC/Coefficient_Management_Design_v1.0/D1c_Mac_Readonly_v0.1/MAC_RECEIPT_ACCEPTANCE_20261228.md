# D1c Mac正式SQLite原本：研究責任者実機Console受入記録
2026-12-28 | Execution receipt directory: `KC_D1c_Original_Receipt_20261228_104920` | Evidence level: **USER_MAC_CONSOLE_REPORTED** | Scientific / production approval: **HOLD**

研究責任者が、既存D1cキットの `bash RUN_ON_MAC.command` をMacBookPro14上で実行し、ターミナルに出たPUBLIC receipt全体を提示した。ここに掲載する結果は**ユーザー提供の実機Console出力**であり、この工程でPRIVATEレシート、SQLite正本、JSON原ファイルのバイトを独立取得・再照合したという主張ではない。

| 検査 | Phase2 Knowledge Core | Phase3係数Registry |
|---|---|---|
| status | PASS_READONLY | PASS_READONLY |
| file bytes | 212992 | 528384 |
| table_count | 6 | 17 |
| quick_check | ok | ok |
| foreign_key_errors | 0 | 0 |
| wal_present / shm_present | false / false | false / false |
| SHA before = after | true | true |
| SHA = prior catalog snapshot | true | true |

Phase2 SHA256: `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`

Phase3 SHA256: `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`

PUBLIC receipt status: `READONLY_PASS_NOT_PRODUCTION_APPROVED`。

## 研究判断と更新
- **D1c正式原本のMac read-only実機検査：USER_REPORTED_PASS**。これまで「実機未実行」だったD1cゲートを更新。
- **DBファイル内容の独立バイト取得：NOT_ACCESSED**。PUBLIC receiptの原JSONファイルのSHA、PRIVATE schemaレシートの取得もまだ行っていない。
- **Phase2/Phase3の相互 ID・schema bridge：HOLD**。Phase3の45登録値、36系列、係数ID/適用条件の接続を正式原本現物から突合したことにはならない。
- **旧A05 Value/Rule/Runの歴史的認証、正式KC・Viewerへの実装、係数科学ADOPTED、実行権限、本番運用：HOLD**。
- 本文にMacの正本パスやPrivateスキーマは掲載しない。ご提供のPUBLICレシートのみを研究証拠として記録。原DBとEN01炭素評価の変更なし。

## 次の最小ゲート
D1dは **既存Mac原本のID/schemaを絞った読取専用照合**。マスターDBを複製せず、PUBLICには表/ID数・参照整合性・欠落/HOLDのみ。PRIVATE schemaレシートはMac側で保持する。D2 Viewer実装に自動進行しない。
