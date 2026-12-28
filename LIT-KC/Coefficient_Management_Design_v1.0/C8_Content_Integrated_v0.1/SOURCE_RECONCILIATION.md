# C8公開台帳の原本再照合（2026-12-28）

## 実証
GitHubの原本CSVとDriveに保存したC8固定snapshotを再取得して直接比較。
- 45/45登録値：行順、係数ID、数値、candidate/legacy状態がすべて一致。
- 12指標：指標IDと係数IDは12/12一致。指標名は11/12一致。例外PR-03について、公開原本名「畑生産原単位」に対しC8表示名は「露地畑生産原単位」。これは従来の「露地畑作」表示方針に沿った表示上の限定別名であり、科学的意味・係数値の変更ではない。元ラベルを出典から消去せず、更新時にsource_name/display_nameの分離を推奨。
- 76/76の Phase2景観参考ペア：系列ID＋Phase2指標IDの集合が原本と一致（重複0）。
- 16出典の登録件数を確認。45値と個別Source IDを自動JOINしていない。

## 証拠水準
これは公開カタログの入力照合であって、Mac物理SQLiteの同一内容確認や、Value/Rule/Runから旧A05結果までの行別実証ではない。正式科学承認件数0、Cross-DB正式関係0は不変。

## 来歴
- `COEFFICIENT_VALUE_REGISTER_BASELINE.csv` Git blob `fdd0af0b3f4f2afcaeedb627dc4d1ce91a8b301c`
- `INDICATOR_CATALOG.csv` Git blob `9fae420944baa119236071a277bdfc8d22c931cb`
- `PHASE2_CONTEXT_CANDIDATES.csv` Git blob `7f3dd26b7530cbf6b5dd8623ef1ca9625b00ae8e`
- C8実装・検収は `TECHNICAL_REPORT_JA.md` と Drive C8成果フォルダを参照。
