# R06-2 決定的診断計算Runner v0.1
2026-12-24｜**合成fixture 19/19 PASS・実データ計算HOLD・研究責任者ゲート**

## 実施内容
研究責任者のR06-1検収了承後、R06-1 `scenario_contract.py`を再利用し、別版としてDecimalによる活動量×係数の診断計算とcreate-only Run JSON保存を追加した。既存A05・原単位SQLite・GIS・Viewerは変更していない。新規コード、試験、Runログ、HTML/MD/SVG原図、PACKAGE_MANIFESTをZIP保存。

## 技術検証
- Python unittest **19/19 PASS**（単位・分母、非有限値・欠測・秘匿、ストック/フロー、権限、年次/地域warning、基準比較、自己承認、ファイル上書き拒否、入力SHA fingerprint、決定性等）。
- 係数2.6×合成世帯数1000＝2600 t-CO₂/年、合成基準2380との差220は**仮想テスト値**であり、実際の研究対象・既存A05評価ではない。
- 本版は**合成fixture専用**。実データの権利・由来を検証するtrusted resolverが未接続であるため、実データを通過させない。A05 baselineの厳密比較も禁止。合成以外の基準証跡を入力側が自己宣言しても通過させない。
- Runはmethod、定義、activity source SHA、空間単位、出力単位、input fingerprintと結果SHAを保持。入力の実コード・環境の完全fingerprintと依存するRun系譜の本番統合は残課題。

## 成果
`LIT-P3-R06-2-001_v0.1_20261224_PUBLIC.zip`、**12,157 bytes**、SHA-256 `2c246e44ff4f04c3f890884417aa2ea702b066ed15a1f5b074b395fcd4329df9`。
保存先Private Library `/LIT_R05_Private/`、アップロード後に再取得し完全byte一致。ZIP CRC・内部7実ファイルのSHA確認（+manifest）。公開可能なコードだけを同梱し実GIS・実係数・A05評価値は同梱していない。

## HOLD
1. 実係数DB・A05と一致する元計算入力の直接接続、数値再現、実データresolverおよび権限検証。
2. 部分変更依存のみの地理再計算、結果のViewer接続。
3. A05最終27変種の個別`value_id/rule_id/run_id`未立証。
4. 科学的承認・公開許諾、Mac実機でのRunner受入。

**判定：R06-2_SYNTHETIC_RUNNER_19_PASS__REAL_COMPUTATION_HOLD__DIRECTOR_GATE**。R06-3未着手。次工程は研究責任者の明示的ACCEPTまで開始しない。

![R06-2構成図](R06_2_FLOW.svg)
