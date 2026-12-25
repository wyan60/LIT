# G3第五増分 v0.5 — 共通操作の同期契約
2026-12-25 / Private試作・Mac GUI検収待ち

## 概要
G3 v0.4（研究責任者Mac限定PASS）から非破壊派生。共通対象（全域/Z03 1–32）、評価群（EC/PR/EN）、概念（stock/flow）の既存独立試作への同期条件を明示。選択肢の値を正規化し、実際に存在する対象セレクタだけに変更イベントを発行。未対応は成功と表示しない。

## モジュール別
| Module | 対象 | 評価群・概念 |
|---|---|---|
| M01 地域概要 | 全域/Z03同期 | 未対応と明示 |
| M02 ES構成 | 全域/Z03同期 | EC/PR/EN・stock/flowを同期 |
| M03 比較 | Z03比較Aのみ、GH75 A/Bの既存機能保持 | 同期 |
| M04 GeoAI関係 | 全域探索を保持 | 個別同期なし |
| M05 バランスシート | 全域/Z03同期 | 未対応と明示 |
| M06 根拠付きQ&A | 全域/Z03同期 | 未対応と明示 |

## 技術検証
既存v0.4 ZIP SHA256・CRC照合、独立6モジュールHTML SHA不変、MapLibre元コード不変。Viewer既存Node9テストファイルPASS、同期契約Node試験PASS、shell.js構文PASS、ZIP CRC・227原本ファイルManifest SHA PASS。Private Library再取得bytes完全一致。

## 管理
`LIT-ES-G3-INTEGRATION-001_v0.5_20261225_PRIVATE.zip`：10,175,086 bytes、SHA256 `49596905e733b4693cbe18323f8f1fe2d172577e5bfc29e54e82b086acc40114`。保存先 `/LIT_R07_Private/Integrated_Viewer_G3/`。Private評価値・GISはGitHubへ掲載しない。

**HOLD**：Mac GUIでのM01/M02/M05/M06同期検収、G3全体・G2科学監査・G4六モジュール一括GUI・G5正式昇格。メニュー配置は暫定。

![同期契約](G3_V05_SYNC_CONTRACT.svg)
