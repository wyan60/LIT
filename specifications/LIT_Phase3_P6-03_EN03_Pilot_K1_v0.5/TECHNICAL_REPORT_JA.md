# P6-03 K1 v0.5 — Mac Knowledge Core 実データ受入準備
2026-12-23｜受入ランナー作成、隔離試験6/6 PASS｜Mac現物未試験

## 目的・再利用した資産
DM02 Pilot B の `lookup`、Pilot C `prepare_packet`、EN03 v0.2 `packet`、K1 v0.3 `compose` を変更せず再利用する。新たに読み取り専用のMac受入ランナー `k1_mac_acceptance.py` を追加。既存原単位DBとHOLDの125m候補は不変。

## Mac既存所在
既存DM02 Pilot D記録による所在候補：
`~/LIT_Environment_Backup/ENV-07c5_20261217_204548_8Dr0i2/lit_fujisawa_knowledge.sqlite`。
歴史的なSHA256：`6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`。
これは**現在のMac実バイトがこのSHAと一致するという検証結果ではない**。一致しない場合、デフォルトでは処理を停止する。正当な版変更を確認した場合のみ診断モードで取得でき、正式受入は別。

## 実行方法
ローカルにwyan60/LITの作業コピーがあることが前提。GitHubの`specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/k1_mac_acceptance.py`を実行し、Pilot Aの選択Contextの実JSONを渡す。新しい架空セル位置や勝手なZ03を実データとして登録しない。

例（環境に合わせてrepoとcontextを指定）：
```bash
python3 specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.5/k1_mac_acceptance.py \
 --repo /path/to/wyan60-LIT-clone \
 --context /path/to/verified_viewer_selection_and_en03_context.json \
 --output /path/to/new_k1_v05_result.json
```
Contextは`{"dialogue_context":{既存Pilot Aのschemaに適合する値},"en03_context":{"indicator_id":"EN-03","target_year":2015,"site_id":"fujisawa","mode":"EXPLORATORY"}}`。これまでの合成Contextを実地物として受入しない。
`--allow-db-version-change`は診断用。旧SHA不一致を許して現行DBを読んでも、結果中の`db_matches_historical_record=false`を正式受入PASSに解釈しない。

## 安全条件
- 入力7資産と既存SQLiteの存在確認。Knowledge DBをSHA-256検証。
- 既存SQLiteは元Pilot Bが`mode=ro`、`query_only=ON`で開く。
- contextの地域・選択範囲、候補の未承認状態、EN03のformal_calculation_allowed=false、mesh_replacement_allowed=false等を維持。
- DB実バイトSHAを前後に再照合。結果は新しいJSONとして保存し既存ファイルへ上書きしない。
- 実AI、CO₂再計算、125mメッシュGIS生成、既存DB書込・承認更新は実施しない。

## 隔離試験結果
実行コンテナに残るGitHub本体と同等のDM02/EN03/K1ソース、合成SQLite/CSV/JSONを使用し、受入ランナーの同等ローカル版を隔離実行：**6/6 PASS**。
1. 正常Contextで統合パケットを生成。
2. SQLite実バイトSHA前後不変。
3. 歴史SHA不一致はデフォルト停止。
4. 版変更診断モードは不一致を明示。
5. 地域不一致は停止。
6. 入力原本の欠落は停止。
ただしGitHubに新規保存した受入ランナーと、隔離実行したローカル版とのGit blobバイト一致は未検証であり、GitHub保存版の実行合格とは区別する。

## 残課題
K1 v0.5のMac実DB接続・現在SHA・実Viewer選択Context・原単位全台帳の実読取は未実施。隔離fixtureの結果を科学的受入と混同しない。Mac現物へのアクセス可能な環境で上記実行を行い、結果JSON・コンソールログ・現物SHAを回収して正式受入記録を付ける。DBが変化している場合は既存専門台帳・Macの版情報を先に照合する。

## 参照
- LIT_Master_Catalog/README.md、MANAGEMENT_POLICY.md、DM02_AI_Dialogue_Minimal_v0.1
- specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.2/v0.3/v0.4
- LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv
- LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/EN03_125M_REVISION_CANDIDATE.json
