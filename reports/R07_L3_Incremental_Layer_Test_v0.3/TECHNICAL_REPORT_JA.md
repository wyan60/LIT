# R07-L3 v0.3 増分レイヤ登録試験（工程内・別派生）
2026-12-24｜**INCREMENTAL_FIXTURE_PASS / CHROME_REAL_ADD_HOLD / DIRECTOR_GATE**

## 目的・原因
v0.2では既存15ラスタ・道路1ベクトルをManifest化したが、新規レイヤを追加するためのCLI descriptor入力がなかった。v0.3では`tools/generate_manifest.py`に任意の`--deployment-candidates` JSON入力を追加。既存GIS・AE/ES Viewerの表示コード・A05値を変更せず、manifest再生成の経路を試験した。

## 重要な契約
**Layer Registryへの行追加だけでは新規レイヤは表示されない。** 展開可能な実ファイル、URI、独立SHA証拠、権限、登録行を合わせ、Generatorが配備可能Manifestを生成した後にViewerを再読込する。無条件のhot-reloadは実装していない。権限・SHA不整合・実体欠落はFail Closed。

## テスト結果
- 元v0.2: SHA256 `82a55b2095ace3ba5d4eca0b04900fe1d45880cfb62c1a3574b2fa199a01d03c`（既存Private正本をREUSE）。
- Python新規隔離試験 **7/7 PASS**：Raster/Vector追加、登録削除、HOLD、改変SHA、欠損、public拒否、CLIからmanifest→Nodeグループ判定。
- Python既存回帰 **8/8 PASS**。
- Node既存回帰 **5本 PASS**：座標、108地点、GH50/GH75、A05 27変種/81全域、原単位・動的メニュー。
- **既存AE/ESコード・GIS・評価データはSHA不変**。既存コードの変更はGenerator 1本のみ、別派生ZIP内。
- 追加試験レイヤは合成fixture（元Private ZIP内の既存表示ファイルを隔離コピー）。正式なGitHub Layer Registry・本番Viewerは無変更。

## 成果・再読
- Private ZIP `LIT-P6-MAP-AUTO-001_v0.3_20261224_PRIVATE.zip`, **6,723,912 bytes**, SHA256 `0cc0867dd865000e7370b4e0c8f202ea234ef97c5b25080c16bbc4dde9dad2ae`
- Library `/LIT_R07_Private/Prototypes/` 保存後に原バイト再取得一致。全147収録ファイルのZIP CRC、146ファイル個別SHA PASS。
- Python generator、2種類のテスト、Nodeコード、入力パッケージ、ログ、`PACKAGE_MANIFEST.json`、図版入りHTML・Markdown、SVG原図をZIPに保存。

## 未完了と境界
- Mac Chromeでの**本当の新規レイヤ追加→manifest再生成→レイヤメニュー表示→削除**の一連の操作は未実施。
- LIT-AEの汎用Vector/Raster overlay接続はHOLD。既存AE5/10/15メニューの実画面PASSとは異なる。
- 権限・科学採用・地価の位置精度と再配布の判断は変更なし。
- 本v0.3の追加試験は合成行であり、既存45行×14列のユーザーMac試験PASSと混同しない。
- 明示的な研究責任者検収までR07-L4/R08は開始しない。

**R07-L3_INCREMENTAL_FIXTURE_PASS__MAC_DYNAMIC_ADD_HOLD__DIRECTOR_GATE**

![増分配備概念図](INCREMENTAL_FLOW.svg)
