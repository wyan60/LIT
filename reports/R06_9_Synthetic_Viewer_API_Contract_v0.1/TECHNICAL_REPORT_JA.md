# R06-9 合成Runner–Viewer API契約 v0.1 — 技術検収提出（2026-12-24）

**Python 116/116 PASS／Node JS 7/7 PASS／独立Python再実行 116/116 PASS／合成応答2 JSON SHA一致／実データ接続HOLD／研究責任者検収ゲート**

## 工程と既存資産のREUSE
研究責任者はR06-7（Trusted Resolver：67/67合成試験PASS）とR06-8（依存契約：92/92合成試験＋独立SHA replay PASS）を限定ACCEPTと明示。今回はR06-9の**API契約＋合成Viewerアダプターのみ**別工程として実装。旧R06-8 ZIP `LIT-P3-R06-8-001_v0.1_20261224_PUBLIC.zip` SHA256 `d6a23a8efcba67e8590dc87148f30f05a9f4d4d6c7f04ebb94921e81337feb3d` をPrivate Libraryから回収。旧Pythonソース、fixtures、既存92件テストを再利用。元のA05、GIS、係数SQLite、R06-3及び正式Viewerに変更は加えていない。

## 合成API仕様
- 契約版：`LIT-R06-9-SYNTHETIC-PRESENTATION-API-v0.1`。
- 許可操作：`scenario_preview`、`dependency_preview`の2種類のみ。
- 許可資産：アプリ所有の固定合成fixture `R069_SYNTHETIC_A_ONLY`のみ。実データと任意パスの入力、権限/承認の自己申告、保存操作、PUBLIC useを拒否。
- フロント側は `viewer_adapter.mjs` に合成要求生成・応答拒否契約を設置。HTTPサーバや本番Viewerへの配線を**今回行っていない**。
- Python側 `src/presentation_api.py` は既存Decimal診断Runner・DAG・版付き依存契約で計算。数値は0以上、小数4桁以内の文字列として受け取り、検査エラーはコード付きHOLD応答に変換。
- 出力は全て`scientific_approval=false`、`real_data_execution_allowed=false`、`viewer_integration=NOT_CONNECTED`、`a05_result_lineage=UNVERIFIED`を明記。保存・公開・原本上書きはしない。実行レスポンスには結果SHAとRequest/ResponseのSHAを記録。

## 合成結果と検証
| ノード・操作 | 基準 | 変更後 | 判定 |
|---|---:|---:|---|
| A scenario_preview | 2380.00 | 2600.0 | 差 +220.00、PASS |
| TOTAL dependency_preview | 8130.00 | 8350.0 | PASS |
| dirty set | A/AB/TOTAL | 3再計算 | PASS |
| REUSE | B/C | 2再利用 | 値・SHA不変 |

旧92＋新API24＝**Python 116/116 PASS**、Node JSアダプター7検査PASS。別Pythonプロセスで116テストPASS、合成preview2種類のJSONファイルはバイト単位で再現一致。これらは実Viewerブラウザ接続・Mac環境試験とは異なる。

## 保存・資産監査
`LIT-P3-R06-9-001_v0.1_20261224_PUBLIC.zip`、**39,249 bytes**、SHA256 `62f00726e50b3ea28560581c0dfe8937f88c36883581b5c7a06b4be5b527e5b9`。Private Library `/LIT_R05_Private/`へ保存し、raw再取得完全バイト一致。ZIP CRC PASS、内部Manifest登録33/33ファイルのサイズ/個別SHA PASS（ZIP総34ファイル）。コード、旧/新テスト、JSアダプター、2回Runログ、合成API成果JSON及び別プロセス再実行、入力・環境Manifest、図版SVG・HTML/MDを収録。

## HOLD・停止
A05元ZIPはPrivate Libraryから直接SHA/CRC/Manifestで検収済み。**Mac原単位SQLiteの実体SHA・quick_check・schemaと、A05最終27結果行のvalue_id/rule_id/run_id系譜は未検証**。実A05演算・実Viewer統合・科学的承認・権利は未実施でHOLD。

**R06-9_SYNTHETIC_API_116_PY_7_JS_PASS__REPLAY_PASS__REAL_VIEWER_A05_DB_HOLD__DIRECTOR_GATE**。研究責任者の明示ACCEPTまで後続工程に進まない。

![合成APIの境界](API_BOUNDARY.svg)
