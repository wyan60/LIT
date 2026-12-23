# LIT R00：既存資産回収・照合（第1次実査）v0.1
2026-12-23｜R00前半の実施記録｜**PARTIAL_READBACK_PASS / MAC_RELEASE_HOLD / 検収待ち**

## 0. 作業境界
研究責任者がR00の段階的着手を許可。GitHub上の既存台帳・実コード・RUN_MANIFESTを参照し、ChatGPT Libraryに保存されていた非公開HTMLの原バイトを読取専用で回収・SHA-256比較した。**外部Agentを起動したわけではない**。ユーザーMac上の正式Release、ES計算、GeoTIFF、Viewer実ブラウザテストは実施していない。元データ・旧Viewerは無変更。

## 1. 今回の実際のSHA回読
| 資産 | Bytes | 実読SHA-256 | 既存RUN_MANIFESTとの一致 |
|---|---:|---|---|
| ES-M02-A05_PRIVATE_evaluation_viewer_v0.1.html | 2,084,330 | `e2a985dc576e49be775b72e46bcaff310acf0bac75b0379b1999da593127f6e9` | **PASS** |
| ES-M02-A02_PRIVATE_evaluation_report_v0.1.html | 739,442 | `b128bc3a707f97b07a7612cc9aaf42791cbce4df8729c44dd7ecf7125729561b` | **PASS** |

A05は`viewer_template.html`のプレースホルダ版ではなく、gzip/base64の実データが埋め込まれた完成HTML。Z03・GH50/GH75選択、指標切替、地図Canvas・検証地点要素をソース内で確認した。**実ブラウザの描画成功は未確認**。

## 2. 既存証拠から所在確認できたが実バイト未照合
| 対象 | 登録所在・証拠 | R00判定 |
|---|---|---|
| Phase2正式Release | `~/LIT/LIT_Phase2_v1.0/release`、2019-12ではなく**2026-12-19**のLocal Research Edition正式受入 | HOLD：ユーザーMacへの直接アクセスなし |
| ENV-07f2固定地域カルテUI | `wyan60/note/LIT-P2/evidence/20261218_ENV-07f2_Technical_Report_VI_v1.0.zip`、最終Release | RECOVER：実コード未回読 |
| ENV-07f3任意領域UI | `wyan60/note/LIT-P2/evidence/20261218_ENV-07f3_Technical_Report_VII_v1.0.zip`、最終Release | RECOVER：実コード未回読 |
| 正式API契約 | Phase2正式Release / operations記録 | RECOVER：最終実コードとルートの照合待ち |
| A02 GH50/GH75 16区分ラスタ・同質ポリゴン | Private Library登録 `ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip` | RECOVER：実GIS ZIPの今回SHA未確認 |
| A05評価SQLite/payload ZIP | Private Library登録 `ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip` | RECOVER：実ZIPの今回SHA未確認 |
| GEE Z03レポート／CSV | `LIT-P1-06b_Explorer_Beta_v13.js`の`buildReportWorkspace` | CODE_CONFIRMED、LIT-AE最終UIへの移植状況HOLD |
| PDF出力 | P1独立印刷HTML v04。GEE期にPDF化は延期 | **F55 NEW_HOLD** |

## 3. 再利用と不足の評価
- **REUSE**：LIT-AE既存MapLibre本体のソース、Data/Knowledge Core、保存済のES-A05評価HTML（今回SHA実一致）。
- **RECOVER**：Phase2最終Release内部の07f2/07f3/正式API、ES-A02 GIS、A05統合SQLite/JSON。既存成果を探す前に再構成・再計算しない。
- **UPDATE**：これらを回収してから独立LIT-ESのMapLibre・土地利用景観16区分の接続契約を作成。
- **NEW**：原単位ScenarioOverrideと、必要なレポート/PDF機能（PDFは別ゲート）。
- **HOLD**：GH50/GH75の正式採否、係数の科学的承認、Mac上の正本照合、他ホスト配備。

## 4. R00後半に必要な検収
Mac正式Releaseの`release_manifest.json`、`SHA256SUMS.txt`、実地図JS/API、および登録済A02/A05のPrivate ZIPを**読み取り専用で**点検し、受入記録との差異を報告する。Mac上の旧ReleaseのSHA再照合は実装済システムへの変更を伴わないが、実測ログを得て初めてPASSとする。検収済みR00全体を宣言せず、研究責任者判断まで**STOP**。R01へ自動進行しない。

## 5. 根拠資料
- `wyan60/note/LIT_Landscape_Intelligence_Toolkit/LIT-P2/README.md`、`03_design_records/20261219_ENV-07f4g_formal_acceptance.md`
- `wyan60/note/LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh`
- `wyan60/LIT/LIT_Master_Catalog/{README.md,MANAGEMENT_POLICY.md,ASSET_REGISTER.csv,DATASET_REGISTER.csv,LOCATION_REGISTER.csv}`
- `wyan60/LIT/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json`
- `wyan60/LIT/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/{RUN_MANIFEST.json,viewer_template.html}`
- `wyan60/LIT/specifications/LIT_Cross_Phase_Specification_v0.8.md`、`roadmaps/LIT_Phase3_P6_Integrated_Development_Roadmap_v1.0/STAGE_REGISTER.csv`
