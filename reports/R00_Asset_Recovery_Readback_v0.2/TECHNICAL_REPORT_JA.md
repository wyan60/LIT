# R00 既存資産回収 第2次実体検証 v0.2
2026-12-23｜範囲：Library原バイト・ZIP内容・既存RUN_MANIFEST｜**Mac最終Release本体は未検証**

## 実施
ユーザー承認によってR00を継続。既存ファイルの再計算や変更をせず、Libraryの原バイトを読取専用で取り出し、SHA-256、ZIP内CRC、同梱ソースの存在と内容、GISラスタのCRS・shape・NoData・セル数、A05 JSONを検査した。実行済みコードをGitHub内で再構成しない。

## SHA・CRC照合
| 既存資産 | サイズ（byte） | 今回のSHA-256 | ZIP CRC | 既存manifestとの一致 |
|---|---:|---|---|---|
| ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip | 3470489 | `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9` | 46件 PASS | **PASS** |
| ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip | 16727397 | `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f` | 39件 PASS | **PASS** |
| 20261218_ENV-07f2_Technical_Report_VI_v1.0.zip | 3521669 | `b323acdcccf1d814ee9fd94704ef5f4853edc3b7f0815c8f13d7f1cf6d196817` | 159件 PASS | GitHub根拠・Library原本、SHA外部台帳再照合は保留 |
| 20261218_ENV-07f3_Technical_Report_VII_v1.0.zip | 4637084 | `bba1ee7c1333aa675bfaca2ab4e0e83f7d0f9cc0b16fb9238b404d76289168f7` | 882件 PASS | GitHub根拠・Library原本、SHA外部台帳再照合は保留 |

第1次の2件（A02/A05 HTML）は既存報告v0.1でSHA一致済み。今回は元HTMLも再ハッシュして一致を確認した。

## LIT-AE（旧LIT 1）既存実装の発見
- **ENV-07f2**: archiveには`evidence/ENV-07f2d5_20261218_130411_7LpZ04/source/src/main.js`と`regions.js`、地域カルテ・景観構成・多様性・隣接・パッチ・85指標とUIが収録。Report VIの受入記録は配信44/44、ブラウザ12/12 PASS。これは保存済み証拠であり、今回の新規ブラウザ起動ではない。
- **ENV-07f3**: archiveには`viewer_source/src/{main.js,layout.js,drawing.js,analysis-api.js,analysis-controller.js,regions.js,composition.js,profile.js,...}`が複数世代のまま残る。Python`lit_api.py`（489行）を原本から読み、`GET /health`、`GET /api/v1/metadata`、`POST /api/v1/regions/analyze`、`GET /api/v1/regions/{rid}`をコード上で確認。Report VIIの受入は45/45 PASS。今回Mac上でHTTP実行はしていない。
- **GEEレポート**: GEE Explorer v13の`buildReportWorkspace()`にZ03報告・CSVあり。一方、上記07f2のmain.jsと回収した07f3の複数main.js・layout.jsの文字列にはreport/print/pdf/csv/downloadが現れず、**調べた主要UIコードには報告機能が見当たらない**。全Releaseでの不在は未断定。F54はRECOVERのまま、PDF F55はHOLD。

## A02 16土地利用景観候補GISの直接検査
- `GIS_and_report/candidate_landscape16_GH50_GH75_PRIVATE.tif`：431×402、EPSG:32654、10m、原点(354260,3919300)、2バンド、NoData 65535、有効セル167245（各バンド）。
- 各バンドに15既存コード＋施設農業候補160の16種類を検出。160はGH50=2121セル(21.21ha)、GH75=1502セル(15.02ha)。両案は科学的採用が未確定。
- `GIS_and_report/candidate_polygon_ids_GH50_GH75_PRIVATE.tif`と`homogeneous_polygons_candidates_PRIVATE.gpkg`をZIPで確認。ポリゴン数は過去マニフェストGH50=7255、GH75=7264。今回GPKGを独立に全件SQL読取・幾何検証したわけではない。
- `class_legend_DIAGNOSTIC.csv`は16種類すべて`UNAPPROVED_16_CLASS`、code160は「施設農業（候補）」と明記。正式分類と誤表示しない。

## A05 評価データの直接検査
- `evaluation_PRIVATE.sqlite` (63,029,248 byte)、`evaluation_values_PRIVATE.csv`、`viewer_payload_PRIVATE.json` (18,053,463 byte) が同一ZIPにある。
- JSONを実際に読み込み、`w=431,h=402`、27指標/シナリオ変種、うちdefault12、系列`Z03, GH50_polygon, GH75_polygon`を確認。
- 評価SQLiteのintegrity・行数・全値照合とブラウザrenderは**今回未実行**。A05 RUN_MANIFEST既存検査105件の成功と今回の実読を区別する。

## 判断と次の受入ゲート
**この第2次調査は「Registered private assets recovered and byte-verified」：PASS。ただしR00全体はCONTINUE。**
現時点でR01へ進まず、最終Phase2 Release `~/LIT/LIT_Phase2_v1.0/release`（630件）のファイルハッシュ・実Viewer・実APIとの同一性をユーザーMacで読取専用検証する作業が残る。後続のAgent起動やMac操作はしていない。既存確定版に書込み禁止、検証資料提出と研究責任者検収が終了ゲート。

## 出典
- `wyan60/note/LIT_Landscape_Intelligence_Toolkit/LIT-P2/README.md`と正式受入（2026-12-19）
- `wyan60/LIT/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json`
- `wyan60/LIT/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/RUN_MANIFEST.json`
- `wyan60/LIT/LIT_Master_Catalog/ASSET_REGISTER.csv`、`LOCATION_REGISTER.csv`
- `reports/R00_Asset_Recovery_Preflight_v0.1/`、55機能台帳と工程表


## R00後続（2026-12-23）：Mac正式Release照合スクリプト準備
実Macのバイトはこの環境から直接取得できないため、既存Releaseのハッシュ台帳・630ファイル・実装ソースとレポート候補を**読取専用で検査するPythonスクリプト**をGitHubへ保存した。
- `R00_MAC_RELEASE_READONLY_AUDIT.py`、`R00_MAC_RELEASE_READONLY_RUNBOOK.md`
- 公式Releaseへの書込み・サービス起動・API実行をしない。新しい外部証拠フォルダへJSONとSHAを出力する。
- 現在の判定：`SCRIPT_PREPARED / MAC_EXECUTION_NOT_PERFORMED / R00_REVIEW_PENDING`。Mac実行ログがない間はR00完了としない。R01は着手しない。


## R00実Mac監査結果（2026-12-23 11:54 JST頃）：ユーザー提供端末ログ
研究責任者が保存済み`R00_MAC_RELEASE_READONLY_AUDIT.py`をMacで実行し、以下を報告した。

| 検査項目 | 報告された結果 |
|---|---|
| R00 verdict | **PASS** |
| release_manifest.jsonの正式受入SHAとの一致 | True |
| 物理ファイル数 | 630（記録上の630と一致） |
| SHA256SUMS登録件数の成功照合 | 629（失敗0） |
| Viewerソース候補 | 23 |
| API関連ソース候補 | 14 |
| レポート機能候補 | 0 |

出力の所在：`~/LIT_R00_Audit_20261223_115417/R00_MAC_RELEASE_READONLY.json`。この記録は**ユーザー提供の標準出力を根拠とした検証結果**であり、保存されたJSON全文と同ファイルのSHAを本チャットでまだ直接回読していない。したがって`MAC_RELEASE_PASS_USER_TERMINAL`と記載し、`JSON_DIRECT_READBACK_PENDING`を残す。

`report-function candidates: 0`は実装走査の特定文字列（`buildReportWorkspace`/`LIT_Z03_Report_v04`/「レポートを作成」/`window.print(`）が合致しなかったという意味であり、正式Release内の全レポート・出力処理が存在しないことの完全証明ではない。既存GEE Z03レポートの継承漏れ候補F54 RECOVERは維持する。

本工程の現時点の状態：**R00技術確認の主要ゲート合格（ユーザー端末ログ）／R00研究責任者検収待ち／R01未着手**。JSON実体確認が可能になったら追加照合するが、すでにユーザーが提示した合格ログを無効とはしない。
