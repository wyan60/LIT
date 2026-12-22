# ES-M02-A01 DM01 台帳整理・診断成果凍結 v1.0
2026-12-22 JST｜v0.8.0を凍結。ユーザー指示により追加の地価面・OCR・位置合わせ等の修正を行わない。

## 1. 実体照合
- v0.5〜v0.8.0の8 ZIP・8 HTML（16件）を既存Library回読実体とバイト比較し一致。Libraryの現行メタデータ16件も名称・サイズ一致。
- 8 ZIPの331メンバー全数を読み出してCRCとSHA-256を記録。実コード50件（全50ハッシュ異なる）・ログ37件のローカル/アーカイブバイト一致。
- v0.8.0の7コードは既に台帳登録済み。過去版43コードを追補登録対象とし、内30コードには対応ログがあり、5件の失敗Tracebackを含む。13コードは対応ログなし。ログの終了コード記録がないものは推定しない。空ログも明示。
- 339ローカルファイルのうち312は既存ZIP、12はGitHub同一内容、残15のみ補完保存の対象。42MB弱の旧中間GIS・比較資源・保存レシートを重複させずに回収する。v0.8.0成果23ファイルは旧manifestのSHA・サイズ一致。地理計算再実行0。

![ファイルの採否](inventory_disposition.svg)

## 2. 成果の再利用系列
![現在の再利用系列](frozen_workflow.svg)

| 版 | 記録された主成果 | 位置付け |
|---|---|---|
| 0.5 | 53 image fragments; 13935 integrated lines | historical_intermediate |
| 0.5.1 | 82 image fragments; 13964 integrated lines | historical_surface |
| 0.6 | 372 numeric hypotheses; 344 nonconflicting road proposals | historical_intermediate |
| 0.6.1 | 488 numeric hypotheses; 382 nonconflicting road proposals | historical_intermediate |
| 0.6.2 | 424 nonconflicting road proposals | historical |
| 0.7 | 318 diagnostic text; 480 road proposals | historical |
| 0.7.1 | 357 diagnostic text; 531 road fragments | historical |
| 0.7.2 | 375 diagnostic text; 553 road fragments; 535 corroborated and 18 held | REUSE_current_extraction |
| 0.7.3 | relative QGIS frame passed user inspection | REUSE_current_alignment |
| 0.8-preflight | 188488 parcel polygons; CRS hypothesis | REUSE_current_preflight |
| 0.8.0 | 14417 integrated segments; 167245 diagnostic cells; 10037 parcels | FROZEN_diagnostic_not_production |

## 3. 台帳と取得方法
- [版別系譜](VERSION_LINEAGE.csv) ・ [アーカイブ](ARCHIVE_REGISTER.csv) ・ [実コードメンバー索引](SCRIPT_MEMBER_REGISTER.csv) ・ [ログ索引](RUN_LOG_MEMBER_REGISTER.csv)
- [再利用工程マップ](WORKFLOW_STAGE_MAP_v0.8.0.json) ・ [集計](SUMMARY.json)
- コードの正本は既存の版付きZIP内メンバー。スクリプトID→アーカイブ名→メンバー名→SHAを照合して回収する。公開GitHubはコード索引・集計・契約、非公開Libraryは個別地理データ・図版・原始ログを管理する。コードの多重コピーや旧結果の再計算を行わない。
- 過去実行の設定は全対象版のZIPに保存されている。専用入力ハッシュmanifestのない版は設定と現在ファイル所在・現在SHAを回顧的に記録し、実行当時のSHA検証済みと取り違えない。
- 0.1〜0.4.1は既存台帳を参照。既存初期Viewer・原コード欠落・原点真値・本体Viewer未統合のHOLDは解消していない。

## 4. 凍結と未解決課題
ユーザーはv0.8.0成果を評価し、追加修正を止め台帳整理へ移る方針を示した。**診断成果の凍結であり、正式価格単位・測地系・絶対位置・距離閾値・実接道・再配布条件への承認ではない。** 16分類・同質景観ポリゴン個別集計・Viewer接続は残工程として保留する。旧バージョン・原本・新旧GISの削除/改変なし。将来の再開は凍結済み資産を優先し、依存変更時だけ別版で処理する。

## 5. 検証・凍結記録
- 図版原本2件はSVGで保存し、InkscapeによるPNGレンダリングを確認。HTML内の図版埋め込みとリンク先ファイルの存在を静的検証。ブラウザ表示は未検証。
- [凍結判断](FREEZE_ACCEPTANCE.md)
