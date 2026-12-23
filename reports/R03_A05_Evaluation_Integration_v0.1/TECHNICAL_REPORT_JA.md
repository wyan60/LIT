# R03 LIT-ES：A05エコシステム評価と地図選択の接続 v0.1
2026-12-23｜R02NのAE/ES接続確認後｜**SOURCE_DATA_REGRESSION_PASS / MAC_BROWSER_ACCEPTANCE_PENDING**

## 1. 対象・運用境界
LIT-ESの土地利用景観16区分の地図で選択した**10mセル**から、既存ES-M02-A05の評価単位（Z03地域／GH50同質景観／GH75同質景観）へ接続する。A05の27指標・変種から12基準表示項目を取り出し、選択した指標の単位・分母・対象量・適用量・適用率・値の状態・適用制約を確認する。

**既存A05の原単位・数値・状態・欠測を再計算、埋め合わせ、承認、上書きしない。** A05の値は科学的に正式承認された値ではない。GH50/GH75は候補区分、色も暫定。LIT-AE正式Releaseは不変。

## 2. 原データ・入力の実読
- `ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip` SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`。そこに含まれる `viewer_payload_PRIVATE.json`（18,053,463 bytes）の原値・順序・状態を変更せずにgzip化し、Viewerへ組み込んだ。
- 元データの構造：`w=431,h=402,crs=EPSG:32654`、**27変種／12デフォルト項目／3系列／81全域指標値**。
- Z03: **31有効地域ID**、GH50ポリゴン **7,255単位**、GH75ポリゴン **7,264単位**。Z03には有効セルなしのIDも1件記録されているため、31地域を32公式地域の全面有効データと混同しない。
- A05の `grid.Z03`はR02に継承した`z03_utm54_u16.bin`と**173,262セルの全件で完全一致**。
- A05 `grid.GH50_polygon/GH75_polygon`はA02 `candidate_polygon_ids_GH50_GH75_PRIVATE.tif`の対応する両バンドとそれぞれ**173,262セル全件完全一致**。この一致を地図クリック→評価単位IDの基礎とする。

## 3. 実装内容
- LIT共通シェルと独立ES ViewerをR02N v0.1の別コピーから作成（共通入口からAE:8765、ESは同梱Viewer）。AE画面左上「LIT」→「LIT-AE」の表示変更は、元Release保全のため別表示派生版で扱う（このR03パッケージでは未変更）。
- `src/evaluation_core.mjs`：A05 payloadの版・系列・27変種/12基準検査、3系列の元grid Uint16デコード、セルindex→unit_id、元データの指標値/状態を非改変参照する純粋関数。
- `src/evaluation_panel.mjs`：`a05_evaluation_payload.json.gz`をブラウザ側のDecompressionStreamで展開し、評価パネルへ表示。Data依存が読めない場合は数値を推測せず明示エラー。
- `src/app.mjs`：既存`displaySelected(row,col)`とGH50/GH75選択イベントから評価パネルへセルIndex/シナリオを通知。元の地図はMapLibre、クリック値は元10m分類配列。PNGの色から数値を取得しない。
- `index.html`・`style.css`：選択セルに連動する評価セクションを地図の**下部**に追加（Inspectorに「↓A05評価パネルを表示」リンク）。Z03とGH候補ポリゴンの評価単位切替、27変種選択、12基準項目のカルテ、診断状態・適用条件の明示。元の地図・左右パネルは維持。
- 欠測と状態：`DIAGNOSTIC`、`PARTIAL_DIAGNOSTIC`、`HOLD_NUMERIC`、`HOLD_NUMERIC_PARTIAL`、`HOLD_MISSING`、`NOT_APPLICABLE`、`HISTORICAL_DIAGNOSTIC`、`NO_CELLS` を分離。欠測値を0と表示しない。
- **データ連動のみ**。係数の変更、ScenarioOverride、バックエンド再計算、ナレッジグラフ接続はR05/R06/R09の別工程である。

## 4. 今回の実施検査
| 項目 | 実施結果 |
|---|---|
| A05 raw payload抽出・gzip→JSON完全読み戻し | PASS（原スキーマ/数値/状態を保持） |
| 27変種・default12・全域81の構造 | PASS |
| Z03評価用grid 173,262セルとR02N Z03元bin | **全件一致 PASS** |
| GH50/75評価gridとA02元polygon TIFF | **両案それぞれ全件一致 PASS** |
| Z03 31地域、GH50 7,255、GH75 7,264のunit ID集合 | PASS |
| lookup関数の単位選択、12指標、欠測・適用率 | Nodeテスト PASS |
| 既存座標11fixture・1716格子・108サンプル | 全PASS |
| 共通シェル設定とURL・ES Modules構文 | Node static PASS |
| ローカルHTTP（入口、ES、JS、gzip payload等） | **8 URLすべて200** |
| ZIP構成・CRC・内部34件SHA/サイズ | PASS |
| Libraryへ保存しバイト同一の実体再読 | PASS |
| Mac Chromeでの地図→A05パネル選択・表示 | **PENDING（本環境では実ブラウザを実行していない）** |

## 5. 非公開成果の保存と根拠
- パッケージ：`LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip`
- Library：`/LIT_R03_Private/LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip`
- サイズ：**1,949,846 bytes**
- SHA-256：`500456a7981d913674b9dd6db6b7ac510f32dcdb4d1a33e07f7cecf3fd5a4c9a`
- ZIP内部：パッケージmanifest＋34ファイル（35 ZIP members）。実パッケージのCRCとmanifestのSHAが一致。Libraryへアップロード後、再取得した同名ZIPとの`cmp`も一致。
- ローカルMapLibre 6.22.0のvendor本体は同梱しない。Macで既存の動作済みMapLibre依存を安全にコピーするか、既存`install_local_maplibre.py`で導入する必要がある。
- 原本参照：A02/A05の既存RUN_MANIFEST、R01、R02 v0.2.1、R02N v0.1、LIT横断仕様v0.8。

## 6. Mac実ブラウザ検収手順
1. ZIPを**旧Release・既存8767シェルとは別の場所**に展開する。新しい`lit-shell`を開き、`lit-es-viewer`内で一度`python3 install_local_maplibre.py`を実行する。動作済みのvendorをコピーする場合は`python3 verify_vendor.py`でSHAを照合。
2. `node lit-es-viewer/tests/test_r03_eval.mjs`、`node lit-es-viewer/tests/test_grid.mjs`、`node lit-es-viewer/tests/test_r02_data.mjs`を実行する。
3. `lit-shell`で`python3 -m http.server 8768 --bind 127.0.0.1`。Chromeで `http://127.0.0.1:8768/lit-es-viewer/` を開く（旧8765 AE、8766 ES、8767シェルは変更不要）。
4. 地図上の有効セルをクリックし、Inspectorが選択済みとなること、下方スクロールまたはInspectorの**「↓A05評価パネルを表示」**からZ03の評価値・12指標カルテが表示されることを確認。
5. 「評価単位」を同質景観ポリゴンに切替え、選択セルのGH50ポリゴン評価が表示されること、GH75へ切替えればGH75の単位へ移動することを確認。27変種の指標選択と基準12指標の表示、値0/欠測/非該当/HOLDの扱いを確認。
6. 必要ならスクリーンショット・Chrome Console情報を保存。**実操作を確認するまでR03ブラウザ合格を主張しない**。次工程R04/R05の着手は研究責任者検収後。

## 7. R03検収判断案
**STATIC_DATA_AND_CODE_PASS、PRIVATE_PACKAGE_READBACK_PASS、BROWSER_UI_PENDING。** R03のデータ対応関係と診断値の出所は検証可能。実ブラウザでの地図→評価カルテ連動の検収を終えた後に研究責任者がR03を受け入れる。GH50/GH75の科学承認・係数の正式採用は保留継続。


## 2026-12-23 Mac Chrome実画面：評価パネル初期表示（ユーザー提供画像）
- URL: `http://127.0.0.1:8768/lit-es-viewer/#evaluate`。
- 実画面にMapLibre 6.22.0ローカル地図、Z03境界・16型凡例、地図下部「エコシステム評価｜A05」、評価単位の選択欄、27変種の指標選択メニュー展開を確認。既存地図とR03追加パネルの表示共存はPASS。
- 右側Inspectorは**未選択**、評価パネルには「地図上の有効な10mセルを選択してください」の案内が表示されていた。従って**クリック→unit ID→評価値/12指標表示は未検証**であり、見えた指標名だけで数値の正しさは受入れない。
- 次の検収：指標メニューを閉じ、10m有効セルを1点クリックして評価値・Z03/ポリゴンID・HOLD/NULLの表示を確認、次にGH50/75と評価単位を切替。ブラウザ上で取得した画面証拠はユーザー提示のため元画像を公開GitHubへ転記しない。
- R03工程は`MAC_INITIAL_EVALUATION_UI_PASS__CELL_VALUE_LINK_PENDING__DIRECTOR_GATE`。R04/R05未着手。

## 2026-12-23 Mac Chrome セル選択→評価単位・指標表示の実画面検証

ユーザー提供のMac Chrome `http://127.0.0.1:8768/lit-es-viewer/#evaluate` 画面で、地図セルクリックからA05評価表示への連動を確認した。
- 地図クリック表示：緯度35.374141、経度139.419543、row=361、col=217。
- 表示評価単位：「同質景観（GH50候補） | unit 4909 | row 361, col 217」、15セル・0.15ha。
- 指標：「PR-02 水田生産 2015基準 [基準]」、金額欄`—`、`JPY/year | A03`、状態`非該当`。
- `eligible_function_area_m2` の対象量0、適用量0、適用率`—`、単位面積1500m²、分類コード72、補助状態`municipal_candidate`。
- 単位整合：15セル×100m²=1500m²=0.15ha。

**今回PASSと認められる範囲**：Mac実画面におけるセル→ポリゴン単位4909への参照、選択指標の表示、値が非該当ならダッシュ、対象・適用量・セル数・面積の表示。基準データ値の完全な照合・科学的採用はこの画像では保証しない。
**残る確認**：GH75/Z03評価単位切替、数値あり指標・HOLD・NULLの表示、12基準項目カルテ全体、必要な操作回帰。スクリーンショット原画像は非公開としGitHubへ転載しない。
工程判定を`MAC_CELL_TO_A05_UNIT_STATUS_PASS__SWITCH_AND_CARD_REGRESSION_PENDING__DIRECTOR_GATE`とする。


## 2026-12-23 Mac実画面追加：Z03評価単位切替と施設農業候補セル
- ユーザー提供 `8768/lit-es-viewer/#evaluate` のChrome画面：選択セル row199,col246、Z03=7。分類比較はGH50=160「施設農業（候補）」、GH75=160、両案一致。地図下部A05パネルで評価単位「Z03地域」、指標「EC-01 路線価代理単価［基準］」への選択を確認。
- **PASS**：地図上の施設農業候補セル選択、分類二案の一致、Z03を評価単位として選択するUIと指標選択が表示されたこと。
- **未検証**：スクリーンショット下端以降のZ03評価値、評価状態、12指標カルテおよび数値と既存A05結果の一致。GH75同質ポリゴンへ切り替えた値の実確認も未了。Z03の選択UI表示だけで「評価値連動PASS」と判定しない。
- 次の確認：同じセルを保持して評価パネル下へスクロールしZ03 ID、指標値、状態を画面確認。その後GH75へ切替。原画面は非公開、GitHubへ転載しない。
