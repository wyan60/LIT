# R04 LIT-AE GEE Explorer β v13 Z03レポート・CSV回収仕様 v0.1
2026-12-23｜SOURCE_INSPECTED / IMPLEMENTATION_PENDING / PDF_HOLD

## 1. 原典の実コード確認
GitHub wyan60/note の C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-06_Explorer/scripts/LIT-P1-06b_Explorer_Beta_v13.js（Git blob SHA a6b72e3fc3ac39edf94fa6b30252b3a254a08811）を直接回読。buildReportWorkspace() と report ワークスペースへの遷移を確認した。独立した LIT-P1-06b_Report_Print_v04.html（Git blob SHA 6694a57710e968e3b1595368b4861aaad1d00a44）も存在。PDFの完成・統合受入の証拠ではない。

## 2. 元機能
対象：Z03 2015年国勢調査小地域のROI内部分、LIT-AEのAE景観5/10/15分類。LIT-ESの16区分とは混同しない。レポートの構成は、地域景観概要、位置図・景観区分図、景観構成、景観構造（多様性・混在・パッチ）、6ファミリーの85指標、留意点と出典。分類版は LIT_fujisawa_2017_v01、地域幾何版は Census2015_ROI_v01。印刷用の構造化オブジェクトは LIT_Z03_Report_v04。

旧GEEコード内のCSVダウンロードは6種類：
| 系列 | v13画面の表示名 | 期待行数 |
|---|---|---:|
| z03 | 景観85指標 | 2635 |
| cards | 景観カルテ索引 | 31 |
| composition | 景観構成 | 30 |
| structure | 景観構造 | 3 |
| pairs | 類型隣接ペア | 190 |
| classpatch | 類型パッチ | 30 |

これはGEE版ワークスペースの期待件数であり、LIT-AEローカル実装での出力を再検証した結果ではない。GEEは getDownloadURL('CSV', fields, filename, callback) を用いる。

## 3. 回収方針
- Phase2正式Release630ファイルの原本とSHAを変更せず、既存API・SQLite/Parquet・保存済Z03カルテ、地域構成・85指標データの利用可能性をR00で回収したソースから精査する。
- 既存の Z03/AE15 データを LIT_Z03_Report_v04 に対応する別版Adapterへ接続する。欠測や原始的な面積分母を再解釈せず、元来歴と版・Runを表示する。
- 報告UIは正式Releaseを上書きしない派生LIT-AEに追加する。Z03選択、AE5/10/15選択、概要、図、構成、構造、85指標、留意点、6CSVを対象とする。
- 旧GEEのガード条件（85指標重複なし、N_valid + N_missing = N_class、有効面積の保存、CSV系列の件数など）を維持。欠損や対象外はゼロと区別する。
- CSVのファイル出力/列/行/値をMacブラウザで直接照合する。印刷HTML v04は将来のPDF（独立F55 HOLD）に留め、R04の完成条件にはしない。

## 4. 受入ゲート
| ID | 確認内容 | 状態 |
|---|---|---|
| R04-T01 | Z03とAE階層・ROI・分類版の一致 | 未実施 |
| R04-T02 | 概況文・構成・構造・85指標と来歴 | 未実施 |
| R04-T03 | 6系列CSV出力の実ファイル・列・件数 | 未実施 |
| R04-T04 | LIT-AE Phase2正式Releaseの原本SHA不変 | 未実施 |
| R04-T05 | Mac Chromeで報告UIとダウンロードを実操作 | 未実施 |
| R04-T06 | PDFは成功未確認として独立HOLD | 設計適合 |

## 5. 今回の判断
SOURCE_RECOVERY_SPEC_PASS。GEE実コード・印刷HTMLを回読した設計成果であり、ローカルLIT-AEへの実装とブラウザ受入は**未実施**。R03のGH75切替の実ブラウザ検証は限定残課題としてR10へ継承。既存Releaseへの書込みは行わない。次のR04作業は元データ・API実体への薄いAdapter実装とテストである。
