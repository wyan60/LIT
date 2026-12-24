# R06-8：依存関係・変更影響範囲の版付き契約（合成専用）

2026-12-24 JST｜**92/92 SYNTHETIC PASS / 7 JSON independent SHA replay PASS / REAL DATA HOLD / DIRECTOR GATE**

研究責任者のR06-7限定検収了承により、R06-8単独工程をこのチャットで実行した。R06-7元ZIP SHA256 `44dafd3af79db4361cfb533086fa0a69793a0240aeed53c668c1e24392356cb5` を実際に取得・検査。R06-7の既存契約・Runner・増分グラフ・Resolverを変更せずREUSEした。元A05、係数SQLite、GIS、旧Viewer・正式Runは変更していない。

## 契約と安全ゲート
新規 `src/dependency_contract.py` に、`graph_id`、`version`、ノードID/依存/計算種別、入力・元資産SHA、method ID、コードSHA、policy SHA、適用権限、science status を記録する合成専用モデルを実装。入力の実変化と申告された変更集合を突合し、依存先の推移的閉包（dirty set）を確定。未申告変更、偽申告、版再利用、コード・policy変更、循環、入力改変、自己承認はfail-closed。**実データの利用許可は常にfalse**。

## 実測（合成fixture）
| Node | 基準 | 変更後 | 処理 |
|---|---:|---:|---|
| A | 2,380 | 2,600 | RECOMPUTE |
| B | 4,200 | 4,200 | REUSE |
| AB | 6,580 | 6,800 | RECOMPUTE |
| C | 1,550 | 1,550 | REUSE |
| TOTAL | 8,130 | 8,350 | RECOMPUTE |

既存R06-7の67試験＋新規25試験＝**92/92 PASS**。当初1試験で依存循環の`ValueError`が安全停止用`DependencyHold`へ変換されず失敗。修正内容と失敗を`runs/DECISIONS.md`に保全し、再実行で全件PASS。

`A→AB→TOTAL` の3ノードのみdirty。B/Cの値・SHAは再利用。**全量再計算と増分結果のノード値、SHA、fingerprintは一致**。さらに別Pythonプロセスから2契約・変更計画・基準Run・増分Run・全量Run・比較検証の**7 JSON成果を再生成しSHA全件一致**。5ノード中2ノードの処理を省略したが、これは実GISの処理時間改善の実測ではない。

## 成果・保全
`LIT-P3-R06-8-001_v0.1_20261224_PUBLIC.zip` **86,229bytes**、SHA256 `d6a23a8efcba67e8590dc87148f30f05a9f4d4d6c7f04ebb94921e81337feb3d`。Private Library `/LIT_R05_Private/` に保存・再取得して完全バイト一致、内部44ファイルのSHA/サイズ・CRC検証PASS。コード、試験、2版の契約、dirty-set計画、Run/validation/独立replay、環境と入力manifest、図版原本、MD/図版HTMLを同梱。新規コードSHA256 `49b4167886b49667ba9a78c42305cf50bd72857dd357db78b3ee007379d151f0`、新規テストSHA256 `49a41814210577acec01a43f06950cd4918ee34b70f49987b00b910c67cd5900`。

## 未検証・研究責任者ゲート
Macの元A05統合ZIPと原単位SQLiteの直接検収は引き続きHOLD。A05最終27行の`value_id/rule_id/run_id`も未立証。実データ源の署名・権利・科学的承認と実地理計算は未実装。今回の合成契約のPASSを実データ計算可と読み替えない。

**R06-8_SYNTHETIC_DEPENDENCY_CONTRACT_92_PASS__REPLAY_7SHA_PASS__REAL_DATA_HOLD__DIRECTOR_GATE**。

![合成依存関係と契約](DEPENDENCY_CONTRACT.svg)
