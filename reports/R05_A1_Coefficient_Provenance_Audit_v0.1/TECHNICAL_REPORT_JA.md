# R05-A1：原単位・評価来歴の読取監査（第一段階）

2026-12-23｜**CATALOG_AND_A05_METRICS_PASS / VALUE_RULE_SOURCE_RUN_LINKAGE_HOLD / STOP_AT_DIRECTOR_REVIEW**

## 監査対象と実証
GitHubに現存する`LIT_Phase3_ES/evidence_catalog/catalog/`の4台帳を個別回読した。INDICATOR_CATALOG 12件（GitHub blob SHA `9fae420944baa119236071a277bdfc8d22c931cb`）、COEFFICIENT_VALUE_REGISTER_BASELINE 45件（`fdd0af0b3f4f2afcaeedb627dc4d1ce91a8b301c`）、COEFFICIENT_REGISTRY_K18U_RESEARCH_CANDIDATES 249件（`71cf11e70c8ac0c675cfeb1c1955d5a843ccb618`）、INDICATOR_TRANSFER_PROFILES 12件（`952860cfe3b5eb87d789ce4476018f53607a8559`）。

また、既存Private Library/R00回収のA05元ZIP`ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`（SHA256`79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`）を実バイトで回読し、`viewer_payload_PRIVATE.json`の27変種、default12、Z03/GH50_polygon/GH75_polygonの3系列、全域81行を確認した。元Private原本に書込みはない。

## 結果
- 12指標すべてにcatalogの`coefficient_id`と地域移転プロフィールが存在。
- Baseline45行のstatusは`candidate:38`／`legacy:7`。value_id重複0、指標原単位IDに対応しない行0。**SQLite登録済みは学術承認ではない**。
- 対応するbaseline行の数：EC-01 16、EC-02 1、PR-01 2、PR-02 13、PR-03 1、PR-04 4、PR-05 1、PR-06 1、EN-01 2、EN-02 3、EN-03 1、**EN-04 0**。
- K18u249行は`research_candidate_not_approved:164`、`insufficient_sample_suppressed:68`、`existing_baseline_year_mismatch_not_newly_approved:5`、`definition_unverified_not_applicable:12`。
- A05の27変種と12指標の意味上の対応は可能だが、**A05で実計算に使われた具体的な原単位value_id、rule_id、source_id、run_idの行単位証拠は未確認**。指標IDの一致から勝手に推論して結合してはならない。
- 特にEN-04は対応するbaseline登録値がなく、K18uの研究候補を自動採用・0値で補填できない。一次エネルギーと電力の変種を合算しない。

## 成果物
`LIT-P3-R05-A1-001_v0.1_20261223_PUBLIC.zip`（14,386 bytes、SHA256 `31abe7f180d4034ff649ad4be2427b2a6ed9f77a66f21d736fdcc89bea64987f`）に以下を格納。Private A05元値・生GIS・個票は収録せず、27変種の項目メタデータ・ソース/分母・注意事項のみを公開可能な成果とした。

1. `R05-A1_VARIANT_COEFFICIENT_LINKS.csv`（27件。リンク状態はすべて`INDICATOR_ID_ONLY`／actual_value_id=`UNVERIFIED`）
2. `R05-A1_AUDIT_COUNTS.json`（45/249内訳とID照合結果）
3. `R05-A1_READ_ONLY_API_CONTRACT.json`（値・候補・出典・Runと警告を区別するread-only契約）
4. `VALIDATION.json`、`build.py`、本報告MD/図版入りHTML/SVG、`PACKAGE_MANIFEST.json`。

ChatGPT Private Library `/LIT_R05_Private/`へ保存し、再取得したZIPの完全バイト一致（cmp exit 0）、ZIP CRC、manifest各ファイルSHAを確認。ZIPのSHAは上記と一致。

## HOLDと次の小工程
**A1の完全終了条件（元のAgent指示書にある個別Rule→Source→Run、45/249個別来歴差分全件、P6-02/P6-03 K1の真正な原典参照）はまだ満たしていない。** 今回は資料を実測した第一段階監査成果であり、R05-A1全体の最終PASSとは扱わない。次は既存Run/Rule/Source実体を選択探索してverified linkを監査する。UI実装R05-A2、係数変更R06、科学的採否は手を付けない。

独立Agentの実行基盤はこのチャットにないため、調査は本チャットのツールと読取専用Pythonにより実施。外部Agent起動完了と誤記しない。研究責任者検収時に停止。
