# ES-M02-A01 v0.1 / v0.1.1 — 診断実行ワークフロー
completed diagnostic; NOT PRODUCTION ACCEPTED. 入力と空間属性・原数字はprivate。
## 診断処理系列
1. Master Catalog / ES専門台帳回読。Viewer版別スタブ試験、manifest照合、NCC、既存ラスタと候補線監査、OCR pilot、単位10件照合。
2. 原本ZIP SHA-256、EPSG指定、10m実格子整合、2015 N03界マスク。最近傍線分距離計算（各40点総当たり検証）。
3. 公式線 / 画像候補線を別レイヤーとして比較。raw診断は旧藤沢界内のみ、正式価格は未割当。
4. 共通セルからZ03別・Fine15 4/8近傍成分別を独立集計。最終16区分でない。
5. private診断ラスタ/GPKG/CSV/Viewer試作、図版と報告生成。Mac本体未導入。
## 再利用演算契約
nearest_audit.py: EPSG:32654線列と点配列から線分への幾何距離を返す。20m分割は検索上限のため、採否閾値ではない。候補中心距離＋半長で安全な探索範囲。等距離は最小FID（正式採用時再評価）。CRSと有限値を検査。40点比較はアルゴリズム検証のみ。
ndimage.label (4/8近傍) + GDAL Polygonize: 10m同一コード連結成分を保持。Z03で切断しない。二系列は合算禁止。
画像NCC、OCR、Viewerスタブ試験は探索診断。正式採否閾値なし。
## 実行方法
workspace rootから /usr/bin/python3 ES-M02-A01_v0.1/retry_v011/nearest_audit.py ES-M02-A01_v0.1/retry_v011/config.json ES-M02-A01_v0.1/retry_v011 private_results_v011
再実行は新規保存先を指定。GDAL 3.10.3 / PROJ 9.6.0 / pyproj 3.7.1 / numpy 2.2.4 / SciPy。
原データは既存Libraryから権限範囲内で取得。Mac実装時はパス変更・依存確認。Gitにprivate成果を入れない。
## 採用ゲート
unit、license、位置精度、距離上限、最新自治体界、道路対応、16区分、4/8選択、Phase2正式Z03版、本体Viewer受入。未承認のため価格面正式採用不可。
