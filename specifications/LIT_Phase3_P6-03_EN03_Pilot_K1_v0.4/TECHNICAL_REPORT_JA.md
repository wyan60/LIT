# P6-03 Pilot K1 v0.4 — 既存DM02 B/CとEN03の実関数縦断試験
2026-12-23｜隔離Python実行・合成SQLite/CSV/JSON｜実Mac正本接続未実施

## 目的・既存資産再利用
v0.3の注入スタブを除外し、GitHub既存原本とGit blob SHAが一致する4実関数を連携試験。DM02 Pilot B `lookup`、Pilot C `prepare_packet`、EN03 K1 v0.2 `packet`、K1 v0.3 `compose` を実行する。既存成果の再開発・数値再計算はしない。

## 実行環境・真正性
実行：Python 3（隔離コンテナ）、`python /mnt/data/lit_k1v04/test_real_functions.py`、2026-12-23。実験用SQLite・CSV・125m判断JSONの**合成fixture**をテストごとに新規作成。
本体コードは下記のGit blob SHAを照合した同一ソース：
| ソース | Git blob SHA |
|---|---|
| DM02 Pilot B knowledge_lookup.py | 9ff37c6f2655b29f946d728dfec07ddb4c9968d5 |
| DM02 Pilot C explanation_packet.py | 4d5257b6d49bf64aa6fb7afd8085c27284b84290 |
| EN03 K1 v0.2 en03_mission_packet.py | d5f40b6b9386b37a37f2b50b399f4d1ccd9269a1 |
| K1 v0.3 k1_adapter.py | 1492f494644162de9187c7a00b12fa686fce5d3e |
合成fixtureの内容は実データ・実評価結果ではない。テストファイル原本は本チャットの隔離コンテナに保存し、GitHubコード化した実行エントリは次工程で整理する。テストコードのGitHub原本一致を今回主張しない。

## 実行結果
Python unittest：**11件成功・失敗0、実行時間0.108秒**。
| テスト | 結果 |
|---|---|
| 実関数を4段連結、Mission・分類・未承認関係を返却 | PASS |
| SQLiteバイトSHA不変 | PASS |
| 年次不一致を警告 | PASS |
| 2015/2020 125m派生のHOLD継承 | PASS |
| サイト不整合拒否 | PASS |
| 125m未検証Crosswalk要求拒否 | PASS |
| 指標の誤指定拒否 | PASS |
| 未登録景観分類拒否 | PASS |
| 単位不一致拒否 | PASS |
| 根拠のないapproval_decision_idを拒否 | PASS |
| APPROVED_FOR_SCOPE指定でも正式計算へ昇格しない | PASS |

## 解釈
DM02の景観分類辞書とEN03原単位は異なる正本で、**位置を共有しても土地利用・施設機能・排出係数適用が確定したとは言えない**。本アダプタはcross_model_relation=not_establishedを返す。
条件付き探索を止めすぎず、未承認の正式化・秘匿値の不正補完・未検証125m置換などのhard gateは維持。
これはPythonの読み取り・説明系の関数連携に対する技術試験であり、科学的妥当性の証明ではない。

## 未実施
- Mac正本Knowledge SQLiteの現在の実体読込/ハッシュ再照合
- 既存ES原単位45件のフルスキーマ実入力によるend-to-end run
- 実ViewerのJS選択イベント・MapLibre・5表現連動
- 実AIモデルによる意味照合・人間の適用決定
- 125m人口/世帯GISの生成・配分・評価の改訂
上記はHOLD、既存A08/EV01と原単位DBは不変。

## 次工程
K1 v0.5：実Mac Knowledge SQLite（既存所在を照合）＋実ES専門台帳を read-only で接続し、真正の研究Contextによる出力・原典lineage・既存DM02 Viewer選択と順番に照合。その後K2 EN04へ展開。
