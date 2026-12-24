# R06-4 合成データ限定・増分再計算と再現性検証 v0.1
2026-12-24 JST｜**SYNTHETIC_INCREMENTAL_AND_REPLAY_PASS / REAL_DATA_HOLD / DIRECTOR_GATE**

## 範囲と原本の保全
GitHub [Issue #12](https://github.com/wyan60/LIT/issues/12)の単独Agent委任範囲に従い、当チャットの実行環境で**同期実施**した。外部独立Work Agentを起動したものではない。Master Catalog README/管理規程、R06-2元ソースとテストを選択回収。実A05、原単位SQLite、GIS、地価面、正式Viewer、既存の計算Runは変更せず、実データを今回の計算に投入していない。

再利用したZIP `LIT-P3-R06-2-001_v0.1_20261224_PUBLIC.zip` の実SHA-256は `2c246e44ff4f04c3f890884417aa2ea702b066ed15a1f5b074b395fcd4329df9` と一致。元`scenario_contract.py`および`diagnostic_runner.py`のソースバイトをコピー後に一致照合した。新規実装は`src/incremental_graph.py`、`run_demo.py`、合成fixture、21件の追加テスト。

## 検証した依存グラフ
架空の5ノード`A,B,AB,C,TOTAL`を使用。Aの係数`2.38→2.60`を変える。依存経路は`A,B→AB`と`AB,C→TOTAL`。

| ノード | Baseline | 更新後 | 扱い |
|---|---:|---:|---|
| A | 2,380 | 2,600 | 再計算 |
| B | 4,200 | 4,200 | REUSE、値・SHA不変 |
| AB | 6,580 | 6,800 | 再計算 |
| C | 1,550 | 1,550 | REUSE、値・SHA不変 |
| TOTAL | 8,130 | 8,350 | 再計算 |

`dirty set = {A, AB, TOTAL}`、不変ノード`{B,C}`。全量5ノードのうち増分3ノードのみ実行し、**合成例の処理ノード数は2/5＝40%削減**。処理時間や実GISの速度向上は測定していない。

## 再現性と失敗時の記録
- 旧R06-2テスト19件 + 新規21件 = **Python unittest 40/40 PASS**。
- 全量再計算と増分再計算の**各ノード値・ノードSHA・出力fingerprintが一致**。更新Run fingerprintは `8605d1a245f0266ada2031de98c9ca394aaad17ddbc2728612e92a5e2dcc345a`。
- BのノードSHA `cc13cae74f10159811272c18ad86035b12fa9e42f7f8bba1883270dd28781422`、CのノードSHA `a4e336bff49a399b27c93e685f99f8442b9a808227b4e24b2b5237e974644c59` を保持。
- 独立の空ディレクトリに再実行し、Baseline/Incremental/Full/Validationの**4 JSONファイルのSHA完全一致**。
- 初回テストで4件失敗した。原因は試験コードが旧Runオブジェクト全体を`previous`として渡したこと。契約に合わせて`baseline['outputs']`を指定し、再試験40/40 PASS。この経緯は`DECISIONS.md`に保存。
- 不存在依存、依存循環、単位不一致、隠れた入力変更、旧Run改変、秘匿/NULL、非有限値、未承認の自己申告、実データ流入を拒否する試験を含む。

## 保存と証跡
PUBLICの合成専用ZIP `LIT-P3-R06-4-001_v0.1_20261224_PUBLIC.zip`、**28,031 bytes**、SHA-256 `4be154f84e99df344926d5be0d1a6359e52c2e2b264d7d0c014afca59ff91f80`。Private Library `/LIT_R05_Private/`へ保存後、原ファイルを再取得してバイト完全一致。ZIP CRC・22ファイル個別SHA PASS。

ZIP収録：再利用R06-2コード2本、新規DAGコード、実行スクリプト、旧19＋新21試験、`INPUT_MANIFEST.json`、`ENVIRONMENT.json`、`DECISIONS.md`、`PACKAGE_MANIFEST.json`、Runログ、baseline/更新incremental/更新full/validation JSON、独立再実行検証、図版原本SVG、技術報告MD・HTML。

## HOLDと研究責任者ゲート
A05最終27変種の`value_id/rule_id/run_id`は未立証。実データresolver・科学的承認・公開利用条件・GIS空間差分実行・Mac実機再実行・実A05係数/活動量の計算結果比較は未検収。**今回のPASSは合成fixtureに対してのみ成立**。実データ結合やR07/R08等への自動着手をしない。

**R06-4_SYNTHETIC_INCREMENTAL_AND_REPLAY_PASS__REAL_A05_HOLD__DIRECTOR_GATE**

![合成依存関係とdirty set](DEPENDENCY_DAG.svg)
