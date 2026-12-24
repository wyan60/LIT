# R07-L3 Full Registry Acceptance Preflight v0.1
2026-12-24 JST | **TEST KIT PASS / REAL CSV HOLD / BROWSER BLOCKED / DIRECTOR GATE**

## 目的
R07-L3 v0.2を変更せず、GitHub `LAYER_REGISTER_v0.3.csv`（45行×14列）の**原バイト**からManifestを再生成する読取専用検収スクリプトを作成した。既存R07-L3 v0.2 Private ZIPは不変。R07-L4/R08には未着手。

## 実行・評価
- GitHubの正本CSV Git blob SHA `1c0fc399ea451089ed5ef0f206c90118a19c431b` をスクリプトに固定し、入力を照合。
- 45行×14列、ID重複、Local16 (Raster15/Vector1)、Public0、元ManifestのIDとSHA、1件追加・SHA不一致・欠損の拒否を確認する。
- Python構文PASS。**合成45×14列fixture**による5検証PASS。これは本物のGitHub CSVではない。
- raw GitHub DNSへのアクセス不可のため、**本物の原CSVを使った実行はHOLD**。
- 実行環境Chromiumは `net::ERR_BLOCKED_BY_ADMINISTRATOR` によりlocalhost表示を拒否。**Mac実ブラウザ試験はHOLD**。
- LIT-AEの汎用追加overlayはMapLibre bundle接続未確定でHOLD。

## 成果・回読
- 公開可能な検収用ZIP: `LIT-P6-MAP-AUTO-001_v0.2.1_20261224_PUBLIC.zip`、8965 bytes、SHA256 `4babe92339e26ebd0f10573308c469e12e75adfbf3d92f860e0d78f1639c5e44`
- Private Library所在: `/LIT_R07_Private/Prototypes/LIT-P6-MAP-AUTO-001_v0.2.1_20261224_PUBLIC.zip`。再取得完全バイト一致。
- ZIP内：検収ランナー、合成試験結果、実環境の入力不一致ログ、Markdown・図版入りHTML・SVG、PACKAGE_MANIFEST。
- 既存R07 v0.9、L3 v0.2、A01地価面、A05評価、LIT-AE正式版は**無変更**。

## Mac実行
LIT GitHubの原CSVを取得し、R07-L3 v0.2 ZIPを展開。検収ZIP内の `full_registry_acceptance.py` を以下で実行：

```bash
python3 full_registry_acceptance.py \
  --registry /path/to/LIT/LIT_Master_Catalog/LAYER_REGISTER_v0.3.csv \
  --package /path/to/LIT-P6-MAP-AUTO-001_v0.2_20261224_PRIVATE \
  --output R07_L3_FULL_CSV_CHECK.json
```
結果JSONのPASSを確認し、別途Mac ChromeでAE/ES機能を目視検収。

**状態：R07-L3_PRECHECK_KIT_PASS__REAL_INPUT_AND_MAC_BROWSER_HOLD__DIRECTOR_REVIEW。研究責任者の明示的最終ACCEPTまで後続工程に進まない。**

![検収フロー](ACCEPTANCE_FLOW.svg)
