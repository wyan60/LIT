# R07-P3 v0.1 非破壊統合候補・回帰検証技術報告
2026-12-24 JST | **機械検証PASS / 正式Viewer統合・新規Mac GUI試験 HOLD**
資産ID: `LIT-P3-R07-P3-001`

## 入力と再利用
- 検収済みR07-P2 v0.2 Private ZIP: SHA-256 `a9422bdcd06f40a2d6cad0aabbd521ef95f224bd537d6506e0f58d7e73d83fd8`、研究責任者Mac 5/5。
- R07-P1 v0.1 Private ZIP: SHA-256 `2b8e6c225fc93626f8d2a78ce877004559c791efd60f2a6d1b9b067f9f42fe9e`。
- R07-L2 v0.9 Viewer ZIP: SHA-256 `bc35b41bb8a1b4add19fb065f0df49c049587ce0ae5ad61dac20f4fc02cf934e`。
- 3原本は現物SHA照合済み。P2のViewerファイルとPrivate JSONをそのままREUSE。新しい評価計算は行わない。

## R07-L2 v0.9からP2 v0.2への差分
既存 `lit-es-viewer/index.html`、`lit-es-viewer/src/app.mjs` を変更。新規 `lit-es-viewer/src/z03_profile_panel.mjs`、`lit-es-viewer/data/r07_p2_z03_profiles_PRIVATE.json` を追加。他の既存Viewerファイルはbyte identical。P3ではこのP2 Viewer実体を一切変更せず、別パッケージで監査証跡とREADMEを追加した。

## 機械検証
- 146項目の入力・差分・表示結合・データ/構文・ファイル保全チェックPASS。
- 旧ViewerのNodeテスト4スイートPASS。
- P1元CSV3本とP2 Private JSONの対応する3配列は全行全列の文字列が完全一致。
- Z03 32件（Z03-3は0セル）、有効10mセル167,245、ES16構成1,024行（GH50/GH75別512行）、A05 864行、NULL301、NOT_APPROVED864を保持。
- ZIP内Manifest140ファイルSHA・ZIP CRC PASS。Private Libraryに保存・再取得した6,731,023 bytesのZIP SHA `350697c74430d0f3bf4a55698a6b37a1f7ac65170046435d0ef221c75e3c8adb` 完全一致。
- 詳細ログ（`R07_P3_AUDIT/REGRESSION_RESULTS.json`）、差分CSV、SHA証跡はPrivateパッケージ内部に保存。

## ゲート
**PASS**: 既存資産再利用、データ文字列保全、コード差分、回帰機械チェック、保存・回読。

**HOLD**: P3新候補でのMac GUI再検収、正式Viewer正本への反映、科学的承認、係数SQLite/最終値lineage、外部公開・任意領域評価。先行P2 Mac検収をP3新試験と混同しない。次工程への自動進行なし。

本チャットの同期実行であり、独立Work Agent起動ではない。

![R07-P3の系譜と検収境界](P3_INTEGRATION_LINEAGE.svg)
