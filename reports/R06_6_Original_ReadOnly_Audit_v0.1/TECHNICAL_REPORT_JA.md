# R06-6 実原本の読取専用検証 v0.1
2026-12-24｜**R03派生実体PASS・元A05 ZIP/原SQLiteアクセスHOLD・研究責任者ゲート**

## 監査対象・実体確認
[Master Catalog](https://github.com/wyan60/LIT/tree/main/LIT_Master_Catalog)とR06-5を選択回読し、Private Library `/LIT_R03_Private/LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip` を実取得。ZIP 1,949,846 bytes、SHA256 `500456a7981d913674b9dd6db6b7ac510f32dcdb4d1a33e07f7cecf3fd5a4c9a` は登録値と一致。全35メンバーCRC PASS、内部`R03_PACKAGE_MANIFEST.json`記載の**34ファイルSHA・サイズすべてPASS**。

実体の`lit-shell/lit-es-viewer/data/a05_evaluation_payload.json.gz`を直接gzip展開し**27変種・3系列・81集計・Z03=32・GH50=7255・GH75=7264**を確認。gzipファイル1,553,779bytes、SHA256 `834af4f96d797e0b3716676d559eae46654b0ca800d1a9b860fa07ed80c6d6fc`。private評価数値は公開しない。ZIP内に原単位SQLiteなし。

## 検証境界
R03派生の実体一致は、**元A05_PRIVATE_integrated_validation_v0.1.zip**（既往登録16,727,397bytes、SHA `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`）とMac元`lit_coefficient_registry_v02.sqlite`の直接一致を証明しない。今回その2原本のバイト取得・SHA・SQLiteスキーマ検証は未完。不存在とは断定しない。A05最終27行の個別value_id/rule_id/run_idも未立証。

## Mac向けread-only検証キット
同梱`audit_originals_readonly.py`は元A05とR03 ZIPのSHA・CRC・登録A05メンバー、Mac SQLiteの`mode=ro&immutable=1`、`PRAGMA query_only=ON`、`quick_check`、対象5テーブルの名前・行数・列名だけを照合。個別係数値や評価行を出力せず、結果は新しいJSONへcreate-only。未アクセス時は終了コード2。今回の試験レシートはR03 PASS、元A05/SQLite NOT_ACCESSIBLE、exit2。既存DB/GIS/Viewerを変更しない。

```bash
python3 audit_originals_readonly.py \
  --a05-zip "/path/to/ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip" \
  --r03-zip "/path/to/LIT_ES_R03_A05_Integrated_Viewer_v0.1_PRIVATE.zip" \
  --coefficient-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite" \
  --output "$HOME/LIT/R06_6_READONLY_RECEIPT.json"
```

## 成果
`LIT-P3-R06-6-001_v0.1_20261224_PUBLIC.zip`、7350bytes、SHA `d638d8eb5e0c8e86873f98f69a834e2cc0afc3db11566721dcbcb3b8b1fa75d2`。Private Library `/LIT_R05_Private/`保存、raw再取得完全byte一致、CRC PASS。ZIPにはPython検査ソース、結果レシート、MD、図版HTML、SVG原本、PACKAGE_MANIFESTを収録。

**R06-6_R03_DIRECT_SHA_CRC_MANIFEST_PAYLOAD_PASS__A05_SQLITE_ORIGINAL_HOLD__DIRECTOR_GATE**。

![R06-6 gate](REAL_SOURCE_FLOW.svg)
