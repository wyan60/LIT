# D1c 正式Phase2/Phase3 SQLiteをMacで照合する読取専用キット
2026-12-28｜資産 `LIT-KC-D1C-MAC-READONLY-KIT-001`｜**SYNTHETIC_TEST_PASS / MAC_FORMAL_ORIGINAL_NOT_RUN / D2_HOLD**

## 作成理由
D1、D1bの選択探索ではT5/T7の独立SQLiteを実体検証した一方、Phase2正式KCとPhase3正式原単位DBのバイト現物は取得できなかった。所在不存在とは判断しない。既存Libraryの `LIT_KC_Mac_Audit_Agent.sh` と `audit_originals_readonly.py` を回読し、**実Macだけに必要な原本検査に限定した小さな別版キット**を作成。

## 検査方法（Mac実機でのRunは未実施）
- 指定原本：Phase2 `~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite`、Phase3 `~/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite`。
- 両DBとも `mode=ro&immutable=1` と `PRAGMA query_only=ON`、検査前後SHA一致を要求。
- 非空 `-wal` があれば `HOLD_NONEMPTY_WAL` でDBを開かず停止。 `quick_check`、`foreign_key_check`、表・列名・行数を照合し、係数・評価値本体の抽出はしない。
- 検証結果は `D1c_PUBLIC_RECEIPT.json`（要約）と `D1c_PRIVATE_REPORT.json`（元パス・全スキーマ情報）を分離し、新規Macフォルダへ出力。元DBはコピーも上書きもしない。
- 既往SHAはPhase2 `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`、Phase3 v02 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`。不一致は自動的な破損や改竄の証拠ではなく、版差調査へ回す。

## 本工程で実際に行ったこと
標準Python3のD1cスクリプトを作り、**合成SQLite2本**について、読取専用実行・`quick_check=ok`・両レシート生成・原本前後SHA一致を確認。Python構文検査PASS。既存2正式DBへの操作は**まだ一切行っていない**。ユーザーのMacに接続した、AgentをMac上で起動した等とは主張しない。

## 成果
- [Mac読取専用実行キットZIP](https://drive.google.com/file/d/1hM8ZX7qhWTkV1Yb39S_cGTwiFCvQKSiL/view) 8,513 bytes SHA256 `f88379f61feeab41964395dbe71eccc9bbc0513c4e2d89d52fe62ceefab463d1`、内部6ファイルCRC PASS、Drive保存後SHA一致。
- [図入りPDF](https://drive.google.com/file/d/1oLhBUYwwcDNEmO18oKjZ0d7j88O90qVh/view) — Drive SHA `9674c464d054fddcf0bc64bc9a02ed13983457de4ffa2a7b4112f26b813b4806`、ローカルレンダリング確認。
- [自己完結HTML](https://drive.google.com/file/d/1I6LU9jKcQeiesQREBzZdxk59-KFocP4g/view) — Drive SHA `0064243a5ce363bf019a62f4adad4a51c3a22b824811f37ec4bdf604c1d750f2`。
- キット内の `README_JA.md`、`d1c_verify_originals.py`、`RUN_ON_MAC.command`、`SHA256SUMS.txt` を原本とする。

## 実機操作が不可欠な箇所
MacでZIPを展開し、ターミナルから **`bash RUN_ON_MAC.command`** を一度実行。出力 `~/LIT/KC_D1c_Original_Receipt_*/D1c_PUBLIC_RECEIPT.json` を照合する。PRIVATEレシートはアクセス制限された位置に保管。検証がHOLDのときは強制継続しない。

## 停止ゲート
**正式DB直接SHA・PRAGMAはHOLD、D2正式DB接続HOLD。** 旧A05の歴史的Value/Rule/Run、科学的原単位の採用・EN01炭素計算・Viewer/C2・G4/G5、本番書込みはいずれも変更なし。研究責任者のMac実機結果を検収してから次に進む。
