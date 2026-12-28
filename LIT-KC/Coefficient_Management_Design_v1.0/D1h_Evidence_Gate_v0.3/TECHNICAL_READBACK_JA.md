# D1h v0.3 — 実GitHub原本CSVの複合キー構造照合

2026-12-28 / scope: public-CSV factual crosscheck / status: **10/10 STRUCTURE PASS, PHYSICAL-DB HOLD**

## 実データ取得
- D1f `PHASE2_CONTEXT_CANDIDATES.csv` Git blob SHA-1 `7f3dd26b7530cbf6b5dd8623ef1ca9625b00ae8e`（25,194文字）。
- D1g `D1G_36_CODE_EVIDENCE_VS_CONTEXT.csv` Git blob SHA-1 `fc9d78dea7b742f2858c7c25fac9b2244fb908bc`（20,469文字）。
- GitHub connectorで原本テキストを直接取得し、quote-aware CSV parserと複合キー `series_key::phase2_metric_id` により行集合・キー関係を検査。**今回の計算はコネクタ内JavaScriptの実CSV照合**。v0.2 Pythonの実CSV実行ではない。両実体のSQLiteバイト・原本SHA-256ではない。

## 検査結果（10/10 PASS）
1. D1f候補76行
2. 複合キー一意76組
3. candidate_id 36グループ
4. D1g固有系列36件
5. Phase2参照指標17種類
6. D1f全行がD1gシリーズに対応（76/76）
7. 複合キ―重複0
8. 76ペア全件レビューHOLD
9. D1g全36件 phase2_actual_computation_binding=NOT_VERIFIED
10. D1g全36件 science_status=NOT_APPROVED

D1g証拠区分：`CODE_PATH_CONFIRMED` 18、`DOWNSTREAM_CONFIRMED_UPSTREAM_HOLD` 17、`NO_EMITTED_RESULT` 1。正式Cross-DB計算入力関係の追加認定0。科学的正式採用0。

## 再利用と境界
- 既存D1h v0.1 76行CSVを尊重し、列の意味を変えず保存。
- D1h v0.2 修正済Pythonは合成試験PASS。本工程のGitHub API取得データに対するPython実行は環境間のデータ受渡制約のため未達。**Python実CSVゲートはHOLD**。
- Mac Phase2/Phase3 SQLite原本PRAGMA/Value/Rule/Run、旧A05歴史的108 ID、Drive ZIP現物SHA/CRCは未確認。
- PDF・図版入りHTML・Drive保存、Catalog正式登録はこのv0.3補遺では未完了。完了扱い禁止。
- D2 U01-U03正式接続、本番DB更新、科学ADOPTEDはSTOP。

## 次の最小ゲート
修正済Pythonを同じバイトの実D1f/D1g CSVと同一実行環境で動作させ、出力行を既存76行監査CSVと差分比較する。差分・実入力SHA256・実行ログ・版を提出。次にSQLite実原本の証拠照合。
