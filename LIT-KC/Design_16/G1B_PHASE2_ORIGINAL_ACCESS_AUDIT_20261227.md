# G1-b Phase2 Knowledge Core正本探索の監査
2026-12-27｜**探索完了・SQLite正本直接照合HOLD**

Master Catalogに登録されたMac正本 `~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite` を、GitHub `wyan60/LIT`/`wyan60/note`、Private Libraryの既往Phase2監査ZIP、Google Driveのファイル名検索と関連フォルダで選択的に探索。

- 既存Phase2スクリプト・監査記録・辞書CSVは発見。SQLiteの原本バイト列は取得できなかった。
- 2026-12-26 Mac監査の報告：Phase2 6表、SHA `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`、SQLite quick_check=ok／FK違反0。これは**今回の直接検証ではなく既往ログの二次証拠**。
- Phase3の旧K14・v02両版の実体比較は前工程G1でPASS。今回はその計算を繰り返さない。
- 実SQLiteを読める時のみ実行する `verify_phase2_readonly.py`（期待SHA・WAL/SHM・quick_check/FK・表数・前後SHA）を作成。Macや正本ファイルへの書込はしない。
- **未発見と不存在を区別**し、正本の新規再構成・無断コピー依頼をしない。

成果：図版入りHTML/PDF・再開用読取専用コード・manifest・SHAをPrivate ZIPで保存。Phase2 `LIVE_VERIFIED`、正式KC導入、shadow mode昇格、科学的承認・A05・Viewer変更はHOLD。研究責任者検収ゲートで停止。
