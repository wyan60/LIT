# R06-6 原A05 ZIP再発見・直接回読追補（2026-12-24）

## 取得と検証
GitHub Master Catalog `LOCATION_REGISTER.csv` の`LIT-ES-M02-A05-001`は「Private Library」にA05原本ZIPがあると登録していた。一般的なファイル内容検索では出なかったため、ChatGPT Private Library **ルートを時系列でページング**し、原本`ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`（Library file ID `file_00000000015c82a782e5e3f755ae7f13`）を実際に取得。

- 実サイズ：**16,727,397 bytes**（既存A05 Run Manifestと一致）
- 実SHA-256：`79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`（登録値と完全一致）
- ZIPメンバー：**39件**、全メンバーCRC PASS
- `ARCHIVE_MANIFEST.json`登録：**38件**の実バイト数・個別SHAを検査、38/38 PASS
- `evaluation_PRIVATE.sqlite`、`evaluation_values_PRIVATE.csv`、`viewer_payload_PRIVATE.json`、実行スクリプト・ログ・図版報告が原ZIPに存在。
- 原ZIPは**非公開**のまま。公開GitHubへの原本ZIPや評価行のアップロード・値抽出はしない。

## Google DriveとSpace
接続Google Driveで「04_LIT開発」「LIT開発」を直接一覧し、`04_LIT開発/01_LIT環境整備過程`と`04_LIT開発/00_エコシステム評価論資料`も調査。A05統合ZIPの一致ファイルは確認できなかった。直下の別名`drive-download-20261217T012430Z-1-001.zip`（16,936,485 bytes）は作成日・名前・サイズが異なるため**A05原本と断定していない**。接続ChatGPT Space一覧は0件（アクセス可能なSpaceとして表示されなかった）。一方でChatGPT Private LibraryルートからA05の原本を実発見した。

## 判定と次工程
**A05_ORIGINAL_ARCHIVE_DIRECT_READ_SHA_CRC_MANIFEST_PASS**。R06-6でHOLDだった「A05原本ZIPにアクセスできず、現物SHA検査未達」は解消。元`lit_coefficient_registry_v02.sqlite`のMac実体はユーザーがパスを確認したものの、こちらで直接読み出したわけではなく、そのSQLiteのSHA・quick_check・スキーマ照合は**HOLD**。A05最終結果行における`value_id/rule_id/run_id`の立証も未完。実データ再計算・本番Resolver接続・科学的承認は許可しない。

**新規成果なしの原本再回読**であり、既存A05やR03 ZIPの再生成、破棄、上書きを行わない。今後はGitHub/Private Library/Google Driveの既存資産所在を直接照合し、ユーザーMacへの中間ZIPの一括ダウンロードを前提としない。

![アーカイブ復旧確認](A05_ARCHIVE_RECOVERY_GATE.svg)
