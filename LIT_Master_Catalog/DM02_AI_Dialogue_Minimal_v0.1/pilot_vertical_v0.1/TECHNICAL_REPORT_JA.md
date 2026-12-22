# DM02-5 Pilot D｜最小縦断契約試験 v0.1
2026-12-22

## 目的
既存Pilot A（地図選択Context）・Pilot B（SQLite読み取り）・Pilot C（説明パケット）のインターフェースを単一の工程として試験。LIT受入済み実装・正本DBを変更しない。

## 資産所在確認
現行Knowledge Core SQLiteの既存記録：`~/LIT_Environment_Backup/ENV-07c5_20261217_204548_8Dr0i2/lit_fujisawa_knowledge.sqlite`、過去のSHA-256 `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`。GitHubのPhase2技術報告・integrated_asset_catalog.json・過去のユーザー実行記録から所在確認。Driveでファイル名検索は該当なし。現在のMac SQLiteバイト列への直接アクセスなし。実体確認と所在記録を混同しない。

## 縦断結合試験
[vertical_pilot.py](vertical_pilot.py) はPilot Aと同じschemaの合成Context（Fine15=22・Z03=13）を生成し、一時SQLiteに既存07c1辞書構造と同じ列名の小さなFixtureを構築。Pilot Bの`lookup`とPilot Cの`prepare_packet`を呼ぶ。Phase2/3実DB・Viewerには接続しない。
- 期待：登録分類名の取得、`unverified_candidate`維持、`not_established`説明、`pending`人間判断、`knowledge_write=false`、入力DBのSHA不変、Z03不一致拒否。
- 保存済みコードを元に隔離Pythonで同等のローカル試験コピーを用いて実行し、これらの条件がPASS。**原GitHubモジュールのバイト単位一致・実Mac DB・実Browser・GEE・LLMへの接続試験ではない**。GitHub上の本Runnerはモジュール相対importで実行できる形として保存し、実GitHub版からの再試験を残課題にする。

## 操作
リポジトリを作業環境へ取得後：`python LIT_Master_Catalog/DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/vertical_pilot.py`。
実体でのread-only試験は、`--db <existing_db_path> --context-json <actual_pilot_A_context_json>`。ファイルを検証前に複製・上書きしない。実際の対象セルの空間属性の一致はViewer/Data Coreの別受入試験で必要。

## 判定
合成データの局所縦断インターフェースは有望だが、**Pilot A JS実行→Pilot B実DB→Pilot C→AI/Viewerの完全縦断試験はHOLD**。AIが地物機能を創作しないように説明の根拠不足を明示。Knowledge Coreへの自動書込は行わない。

## 次工程
Macの正本DBを実際に読み取れる環境でSHA一致・参照専用開放・既存分類レコードを照合し、実地図選択情報を入力する。結果がPASSしたら最小Viewer対話UIに進む。Agent群・新規DB基盤は不要。
