# P6-03 Pilot K1 v0.3 — Knowledge Core・EN03 Mission接続アダプタ
2026-12-23｜隔離Python契約テストPASS、実Knowledge Core/ViewerはHOLD

## 1 目的・実施範囲
DM02 Pilot B（既存 `knowledge_lookup.lookup`）の景観辞書・未検証候補と、EN03 K1 v0.2（既存 `en03_mission_packet.packet`）の原単位・警告・HOLDを、同じ研究Contextで読取専用結合する。両者の正本は別体系。**DM02の景観指標候補がEN03の用途別適用関係を実証するわけではない**ので、自動crosswalkしない。

## 2 コードと再利用
- `k1_adapter.py`：compose(dialogue_context, en03_context, knowledge_db, indicator_csv, coefficient_csv, mesh_json, lookup, mission_packet, explanation=None)。既存DM02/EN03関数を注入する薄いアダプタであり、原典コードを複製・改変しない。
- `test_k1_adapter.py`：最小合成SQLiteとAPI整合fixtureを用いる11件の隔離ユニットテスト。
- reuse：DM02 Pilot B・CとEN03 K1 v0.2はREUSE。本接続コードのみNEW。
- 接続方針：既存Pilot BのSQLite read-only URI、規定スキーマ、選択contextに従う。EN03 missionは既存CSV・125m候補HOLDを別系統で照合。

## 3 実装契約
入力context：site=fujisawa、selected class（Major5/Small10/Fine15/Z03）、grid・分類版、indicator=EN-03、target_year、mode。
検証：site、選択スキーマ、Z03、grid、分類版、未承認candidate状態、原単位packetの正式計算・新計算・125m置換・AI呼び出し・書込み禁止を照合。
出力：selection、classification、knowledge_candidates、mission、cross_model_relation（not_established）、参照DB SHA、human_review pending、knowledge_write=false、ai_model_called=false。任意のPilot C説明パケットは`not_established`のみ取り込み可能。
制約：DM02の10mグリッドと125m空間データの正式crosswalkは未確認なので、125m空間単位を選択した実計算要求を拒否する。原単位Mission側は125m原資料候補のメタデータ参照を引き続き許容。

## 4 検証結果
隔離Python実行 `python test_k1_adapter.py`：**11/11 PASS**、0.034秒（実行コンテナ内の参考値）。テスト対象は合成DBとスタブによる入出力契約であり、実Mac Knowledge SQLite・実DM02 Pilot B/C関数をロードした縦断試験ではない。

| 試験 | 結果 |
|---|---|
| 統合パケットの構成と未確認関係保持 | PASS |
| 合成DB SHA不変 | PASS |
| 異地域context拒否 | PASS |
| 125m crosswalk未確認時拒否 | PASS |
| EN04誤要求拒否 | PASS |
| 不正DM02 context拒否 | PASS |
| 未承認候補の自動昇格拒否 | PASS |
| 正式計算承認への昇格拒否 | PASS |
| 選択Z03不一致拒否 | PASS |
| 任意説明パケットの安全な合成 | PASS |
| 説明パケットが知識承認を主張する場合の拒否 | PASS |

## 5 正本照合と実行証跡
ローカルで実行したファイルとGitHub保存ファイルのGit blob SHA-1を比較：
- k1_adapter.py：`1492f494644162de9187c7a00b12fa686fce5d3e`（一致）
- test_k1_adapter.py：`bcc7c1ad4d2ed2b8472884e3779d02f06c786527`（一致）
結果はRUN_RECEIPT.jsonにも記録。生成元の旧DM02・K1 v0.2には変更なし。

## 6 まだ確認していないこと
1. 実Mac Knowledge Core SQLiteを既存Pilot Bで読み出すこと、実世界の分類属性と受入。
2. GitHubの既存DM02 B/CとEN03 v0.2を実際にロードした結合試験（今回の11件はスタブで契約検証）。
3. 実EN03 CSV・125m候補JSONを引数としてプログラムを一括起動し、値の完全lineageを検査すること。
4. DM02 Pilot Aのブラウザ選択イベント、Viewerの5連動表現、AI対話。
5. EN03の独立精度検証、125m GIS派生、正式係数承認。

## 7 次工程
まず既存のDM02 Pilot B/C、K1 v0.2の実関数をインポートするread-only縦断試験。その後Mac DBの現物SHA確認、実選択Contextと接続し、Viewerに部分KG＋説明パケットを表示。正本への書込み・125m派生計算は既存HOLDを維持する。
