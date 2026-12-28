# LIT C8：原単位管理・Knowledge Explorer 実内容統合技術報告
2026-12-28｜非破壊のC7派生版｜状態：公開台帳内容実装・ブラウザDOM検収PASS／物理SQLite直接結合HOLD／正式リリースNO-GO

## 1. 目的と今回実装した内容
C7の正常なGH50地図と既存M01〜M06・M04を完全に再利用し、独立した2つのExplorerの情報量を増やした。原単位管理は12指標・45登録値（候補38、legacy 7）・16出典を表示し、年、地域、状態、用途を区別する。Knowledge Explorerでは36評価系列の既往計算経路とPhase2の景観参考候補76組を区別して探索する。

## 2. 入力と証拠水準
- GitHub公開INDICATOR_CATALOG.csv：12指標、元Git blob SHA-1 9fae420944baa119236071a277bdfc8d22c931cb。
- GitHub公開COEFFICIENT_VALUE_REGISTER_BASELINE.csv：45登録値、元Git blob SHA-1 fdd0af0b3f4f2afcaeedb627dc4d1ce91a8b301c。
- GitHub公開SOURCE_REGISTER_BASELINE.csv：16出典、元Git blob SHA-1 b708aff962714bd17c4f7a190cc30e8134b49129。
- 既存C7に埋め込まれた36評価系列スナップショットとD1gコード監査（Git blob SHA-1 fc9d78dea7b742f2858c7c25fac9b2244fb908bc）。
- D1fの76組のPhase2景観参考候補（Git blob SHA-1 7f3dd26b7530cbf6b5dd8623ef1ca9625b00ae8e）。

## 3. 機能と検証結果
- 原単位画面：指標選択、45値の一覧・年/地域/状態検索、PR-04の4候補（1,950/3,070/4,400/歴史的5,940）、登録値ゼロと欠測の峻別、出典台帳の独立閲覧。登録値の数値は選択的原本CSVから転記、公開元の行番号リンクが存在する。物理SQLiteのValue ID/Rule IDによる個別Run証明は保留。
- 原単位U01/C8双方向選択同期：選択指標を既存U01へ戻し、U01側の選択もC8へ反映。C7の既存グラフ自体は保持。
- Knowledge画面：選択系列の既往コード経路、景観参考変数、D1f/D1g原典リンク、K3-05の景観解釈証拠と未承認状態を表示。景観参考候補は計算依存ではなく、正式Cross-DB結合0件を保持。
- 合成/ブラウザの構造・操作試験27/27 PASS。JavaScript pageerror 0。既存親C7のindex/shell/shell.css/M04および子Viewer主要資産6ファイルについてSHA不変。

## 4. 重要な制約
- このC8画面は **PUBLIC_CATALOG_REFERENCE_NOT_PHYSICAL_SQLITE**。公開原本からの参照内容を実装したもので、Macの原本SQLiteを今回直接再取得・PRAGMA照合した結果ではない。C7のreadonly_bridge.pyは維持され、実SQLite接続がある場合にはそれを別層の証拠として表示する。
- 45行の各登録値と16出典との個別FKは未立証。関連出典を意味の近さだけで自動接続しない。
- 45登録値の全件に科学的正式承認なし。原単位値の用途採用や旧A05のRun/Rule/Value IDを遡及して作成しない。NULL≠0、景観解釈NDVI ~ PC2+PC5+PC10をEN01炭素密度の最終式にしない。
- Z03選択はContextの引継ぎで、地域別の新規再計算ではない。C8派生ZIPは正式rc7の書換えや正式リリースを行っていない。

## 5. 保存と再現
新規ファイル：kc_adapter/public_catalog_v1.json、kc_adapter/content_ui.js。変更：coefficient_explorer/index.html、knowledge_explorer/index.html。既存GIS、M01〜M06、M04、root Viewerは不変。コード・試験ログ・図版画像・MD/HTML/PDF・ZIP/SHAを保存し、再取得SHAとZIP CRCを合格とする。Mac起動はbash START_LIT_VIEWER.sh（ローカルHTTP）。研究責任者の次判断は正式SQLiteの実接続と正式リリースの範囲に限定する。
