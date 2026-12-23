# P6-03 K1 v0.5 実Macデータ縦断試験・受入補遺
2026-12-23｜Macユーザー実行結果に基づく技術受入｜科学的承認ではない

## 実行対象
Mac上の既存Knowledge Core SQLite（12月23日に過去SHA一致・SQLite integrity_check=ok確認）、GitHub実原単位台帳、既存DM02 Pilot B/C・EN03 K1 v0.2・Adapter v0.3・Mac runner v0.5。GitHubを一時ディレクトリにsparse cloneし、**AE細分類22を使った診断Context（実選択セルなし）**で実行。分類システムはAE景観区分15区分であり、ES用土地利用景観区分16区分ではない。

## 得られた結果
| 項目 | Macターミナル実測出力 |
|---|---|
| Status | PASS_READ_ONLY_CONTEXT |
| DB SHA前後 | True |
| 大・中・細分類 | major 3 畑作系景観 → small 2 平坦畑作・道路混在 → fine 22 施設・道路混在型畑作 |
| candidate_links取得 | 8件（登録は全体1,275未検証候補） |
| EN03原単位 | 2.38 t-CO2/household/year |
| warnings | TEMPORAL_MISMATCH, REGIONAL_PROXY, HOUSEHOLD_UNIVERSE, SPATIAL_SUPPORT, SCIENTIFIC_APPROVAL |
| cross_model_relation | not_established |
| knowledge_write / ai_called | False / False |

## 意味
以前は合成SQLiteによる関数連携試験であったが、今回実際のMac Knowledge Coreおよび実ES係数CSVとの縦断呼出しに成功した。二体系の根拠のない意味結合を行わず、未承認の係数を正式採用せず、原DBを変化させない。EN03のMission-awareな警告と根拠付き参照の実行可能性を確認した。

## 限界
- 実Viewerで選択したセル、正しいZ03・幾何・時空間crosswalkは未入力。
- AE景観区分15とES土地利用景観区分16の対応は未検証。
- LLMによる原典探索・推論は未実施（ai_called=False）。
- EN03算定結果の独立精度・正式係数承認・125m GIS派生は未実施。
- 本記録はユーザーが提示したMacコンソールの結果に基づく。生ログ全体とJSON出力実体の自動回収ではない。

## 次の受入条件
実Viewer選択ContextをMacから取得し、site・grid・Fine15・Z03・分類版を実際のレイヤーと照合する。引き続き15/16分類間の関係は独立したCrosswalkの検証が必要。実AI・科学受入は別工程。今回の成功を前工程の全HOLD解除とみなさない。

## 証跡
[実行結果JSON](MAC_REAL_INTEGRATION_ACCEPTANCE_20261223.json)。既存v0.5の報告、実行コード、過去証跡を改変しない。
