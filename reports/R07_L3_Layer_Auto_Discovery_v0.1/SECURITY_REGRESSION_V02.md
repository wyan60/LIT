# R07-L3 v0.2 独立表示SHA検証・セキュリティ回帰（2026-12-24）

**単一工程R07-L3限定。研究責任者検収HOLD、後続工程未着手。**

## 修正理由
v0.1では、表示ファイルに独立した承認済SHAがない場合、表示ファイル自身から計算したSHAを採用できた。これでは元ファイル改変の検出を保証しないため、v0.9の既存PACKAGE_MANIFESTの表示ファイルSHAと独立照合する方式へ改めた。新規レイヤは出自を検証したSHA証拠なしに配信しない。既存原本は不変。

## Input・結果
- REUSE: 元v0.9アーカイブSHA `bc35b41bb8a1b4add19fb065f0df49c049587ce0ae5ad61dac20f4fc02cf934e`
- v0.9内部PACKAGE_MANIFESTの表示19ファイルSHAを利用。既存16候補が一致。
- 新Generatorの「独立SHA根拠がない候補を拒否」テストを追加。
- Python隔離試験8件PASS、Node既存・新規5本PASS、Local研究表示16/16維持、Public権限承認0/16。Node回帰には27変種・81全域値・GH50/GH75・原単位来歴を含む。
- v0.1で継承したGIS/評価元データを変更しない。

## 成果と保存
- `LIT-P6-MAP-AUTO-001_v0.2_20261224_PRIVATE.zip`
- 6,665,597 bytes / SHA256 `82a55b2095ace3ba5d4eca0b04900fe1d45880cfb62c1a3574b2fa199a01d03c`
- 非公開Library: `/LIT_R07_Private/Prototypes/`
- ZIP 139メンバー、CRC・個別SHA合格。Library再取得バイト完全一致PASS。
- 独立図版入り技術報告 `TECHNICAL_REPORT_V02.html`、MD、SVG、Runログ、コード、テストをZIPに収録。

## 依然としてHOLD
1. 本体`LAYER_REGISTER_v0.3.csv` 45行14列の原バイトによる結合試験（現実行では4列投影）。
2. LIT-AE汎用vector/raster追加のMapLibre接続。
3. Mac Chrome実表示・操作回帰、全レイヤ追加・削除のブラウザ試験。
4. 科学的適用・公開配信の承認。

**R07-L3_PARTIAL_READY_FOR_DIRECTOR_REVIEW**。正式ACCEPTまでR07-L4等の後続工程には進まない。
