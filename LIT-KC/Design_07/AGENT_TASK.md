# LIT Knowledge Core Design_07 — Mac Codex 実原本ID照合（読取専用）

## 目的と制限
- GitHub `wyan60/LIT` の Master Catalog `README.md` と `MANAGEMENT_POLICY.md`、Design_04〜06の報告を参照する。
- 正本SQLite（Phase2、Phase3）を変更しない。A05・Viewer・係数の本番実行をしない。
- 原本SHAが期待値と合わなければ停止（HOLD）。任意の代替ファイルで継続しない。
- 原本ファイルと同じディレクトリへ成果物を書かない。成果物は `~/LIT/KC_Design07_RealBridge_<日時>/` という新規フォルダだけに書く。
- Macの秘密資料、データの全行、パス中のユーザーIDなどをGitHubへ無審査公開しない。出力SQLiteには参照対象の既存IDのみが含まれるため、公開は別途権利検収。

## 作業
1. `LIT-KC/Design_07/verify_real_bridge.py` と `test_real_bridge.py` を読んで安全性を確認。静的な読み取りに問題があれば実行せずHOLDし説明する。
2. 合成テストを実行し11/11を確認する。
3. Phase2 `~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite`、Phase3 `~/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite` を `mode=ro&immutable=1` / `query_only=ON` で検査する。WAL/SHMがあれば停止する。
4. `verify_real_bridge.py --phase2 <Phase2 path> --phase3 <Phase3 path> --new-output <fresh directory>` を実行し、実体を照合する。報告のIDは**存在確認された同一原本の参照**であり、別モデルへの意味的対応や科学的採用を保証しない。
5. 生成された `AUDIT_RESULT.json` と `identity_bridge.sqlite` の件数を読み戻し、SHA256SUMSを検証する。元DBのSHA不変も確認する。
6. 「実存在ID参照 PASS / 意味的連結 HOLD / A05 HOLD / 権限と本番採用 HOLD」を明記したレビューMDと図版付きHTMLを新規出力先に作成。必要ならPDFも生成する。結果とSHA一覧・検証ログを保管する。
7. 完了後、作成した成果物、SHA、個別テーブル別件数、HOLD事項、保存先を報告し、**研究責任者の検収ゲートで必ず停止する**。正式採用・原単位の更新・本番Viewer接続は実行しない。

## 実行前提
Design_06は合成12/12 PASS。本Design_07の検査契約は合成11/11 PASS。原本の前回SHAはPhase2 `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd` とPhase3 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`。

## 技術的注意
`update_runs` は原単位更新候補取込のRunであり、A05評価Runではない。Design_07で生成する`source_identity`もA05の評価Runを復元するものではない。既存キー名が事前想定と違う表は推測せず `audit_issue` にHOLDとして記録する。