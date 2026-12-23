# P6-03 Pilot K1 v0.2 — EN-03 Mission-aware read-only packet
2026-12-23｜コード・試験スイート作成、静的確認済み／Python実行未検証

## 目的と変更
v0.1の登録資産構造照合を、実際に呼び出せるPython CLIの設計・ソースコードへ進めた。入力は現行INDICATOR_CATALOG、COEFFICIENT_VALUE_REGISTER_BASELINE、125m改訂候補判断JSON、研究Context。出力はMission・原単位・警告・代替案・適用モード・根拠SHA・人間判断を含むJSON説明パケット。未承認の正式利用・125mの数値計算と置換は常に拒否。既存値・DB・凍結結果は読み取り専用。

## 保存資産
- `en03_mission_packet.py`：Python標準ライブラリのみ使用の読取専用CLI・関数packet。
- `test_en03_mission_packet.py`：隔離fixtureに対する11件の想定ユニットテスト。
- `CHECK_RESULT.json`：静的構造確認・未実行制約。
- `TECHNICAL_REPORT_JA.html`：図版入り本報告、SVG図版はHTMLに内包。
- `EN03_PACKET_FLOW.svg`：図版原本。

## 入力例
```json
{"indicator_id":"EN-03","target_year":2015,"site_id":"fujisawa","mode":"EXPLORATORY","question":"2015年世帯数と2023年CO₂原単位を組み合わせてよいか"}
```
既存ファイルの絶対パスを指定して実行:
```bash
python3 en03_mission_packet.py --indicator /path/INDICATOR_CATALOG.csv --coefficient /path/COEFFICIENT_VALUE_REGISTER_BASELINE.csv --mesh /path/EN03_125M_REVISION_CANDIDATE.json --context /path/context.json
python3 test_en03_mission_packet.py
```
`--context`に合成値を使う場合は実運用の承認ではない。

## 設計された説明
- 2023年関東甲信原単位2.38 t-CO₂/世帯/年、対象2015年との年差。
- 県・広域係数は藤沢市直接測定ではない。
- 主世帯/一般世帯/総世帯は同義と仮定しない。
- 2015小地域評価は既存診断。2015/2020年125m原資料は参照可だがGIS派生・計算置換はHOLD。
- REFERENCEは参照のみ。EXPLORATORYは既存診断参照のみ。CONDITIONAL・APPROVED_FOR_SCOPEの指定も、このPilotは承認証拠を検証できないため正式適用へ昇格させずEXPLORATORYへ安全に制限する。
- 数値再計算、AIモデル呼び出し、Knowledge Coreへの書込み、公式承認は実装しない。

## 検証
- v0.1ではGitHub原典4件による10/10構造照合済み。
- v0.2ではGitHubに保存したPythonコードと原典台帳について**静的11/11項目**（CLI、単位確認、HOLD、承認禁則、実台帳の存在等）を確認。
- 一方、GitHub raw取得のDNS障害により、作成したPythonを同一実行環境に取り込めず、**Pythonユニットテストは未実行**。11件の実行合格を主張しない。
- 実Mac SQLite、実Viewer、実AI、125m原ZIP・GIS変換、原典の独立精度検証は未実施。
- 新規コードは既存のDM02 Pilot A–Dを変更せず、将来のAdapter接続を想定する。

## 次の受入ゲート
1. 保存済みGitHubのPythonソースを実Mac/一時環境に配置し、`python3 test_en03_mission_packet.py`を実行してexit 0と出力を記録。
2. GitHubの現行CSV/JSON原本を読み取り専用で入力し、パケットの値・ID・3種以上の不整合警告・125m HOLDを回読。
3. Phase2 Knowledge Core SQLiteの実体・SHAを確認して、既存DM02 Pilot A–DへAdapter経由接続。
4. 実ブラウザ5連動表現テストはその後。科学的採用・正式係数更新は別ゲート。

## 実施しない変更
元LIT-ES v1.0-rc1、係数45件、K18u候補249件、EN03 A08/EV01、125m原本・HOLD、既存Knowledge Core SQLiteの変更なし。
