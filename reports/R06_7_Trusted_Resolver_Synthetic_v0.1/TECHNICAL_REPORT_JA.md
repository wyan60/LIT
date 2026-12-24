# R06-7 Trusted Resolver（合成データ限定）技術報告 v0.1

2026-12-24 JST｜**SYNTHETIC_RESOLVER_TEST_67_PASS / REAL_DATA_HOLD / DIRECTOR_GATE**

## 範囲・先行資産
研究責任者の指示により、MacでのR06-6原本検収を保留したままR06-7のみ実施。Master Catalogの管理規程、R06-4の既存ソース/テストを回収。元R06-4 ZIP SHA256 `4be154f84e99df344926d5be0d1a6359e52c2e2b264d7d0c014afca59ff91f80` を実体照合し、`scenario_contract.py`・`diagnostic_runner.py`・`incremental_graph.py`のバイトを不変更で再利用した。

## 新規の合成fixture専用Resolver
`src/trusted_resolver.py` は、管理側が与える**合成fixture用Catalog**に基づき、資産ID・版・ZIP内ファイル・サイズ・SHA256・地域・年・単位・分母・量の種類（stock/flow）を照合。ZIP全体を展開せず、サイズ上限を設けた1メンバーをハッシュ検証してから読み取る。

**安全停止**：未知IDや版、SHA改ざん、サイズ改ざん、欠落、重複ZIPメンバー、パス逸脱、ZIP symlink、誤出典、地域/時点/単位/分母/stock-flow不整合、公開要求、利用者の承認自己申告、実A05指定を拒否する。`scientific_approval=false`、`real_data_execution_allowed=false`を維持。

**厳密な境界**：この合成Catalogは本番向けの独立署名済み台帳ではない。利用権限・科学的採用・A05原本を真正認証したことにはならない。実A05/SQLite/GISは投入できず、既存R06-2/4の合成Runnerを実データ用に開放しない。

## 検証結果
- 旧R06-4回帰 **40件PASS**、新規Trusted Resolver **27件PASS**、合計 **67/67 PASS**。
- 同じ環境で2回実行し、いずれも67件PASS。独立Mac実機の再実行は未実施。
- 合成2アセットのID・版・ハッシュと読み取り内容を検証。境界外・権限不明・科学的未承認はfail-closed。
- 元GIS、係数SQLite、A05評価値、正式Viewer、旧Runは更新しない。新規実データ演算は0件。

## 保存と照合
ZIP `LIT-P3-R06-7-001_v0.1_20261224_PUBLIC.zip`、**26,653 bytes**、SHA256 `44dafd3af79db4361cfb533086fa0a69793a0240aeed53c668c1e24392356cb5`。Private Library `/LIT_R05_Private/`への保存後、別フォルダにraw再取得し完全バイト一致、ZIP CRC、内部22ファイルのSHAとサイズすべてPASS。

同梱：既存コード・新規Resolver・27新規テスト・旧40試験・合成fixture ZIP/Catalog・TEST/REPLAY Runログ・INPUT/ENVIRONMENT/PACKAGE MANIFEST、DECISIONS、図版原本SVG、MDと図版HTML。再実行：`python3 -m unittest discover -s tests -v`。

## HOLD・次工程
R06-6の元A05 ZIPとMac原SQLiteは直接検収未了。元A05最終27変種の個別`value_id/rule_id/run_id`は未立証。独立した本番証拠Catalog・権限/承認署名、SQLiteのread-only実体接続、実Runnerの適用条件・数値回帰、公開許諾は別ゲート。

**R06-7_SYNTHETIC_RESOLVER_67_PASS__REAL_DATA_AND_APPROVAL_HOLD__DIRECTOR_GATE**。R06-8未着手。

![合成専用Resolverの検査・停止ゲート](RESOLVER_GATE.svg)
