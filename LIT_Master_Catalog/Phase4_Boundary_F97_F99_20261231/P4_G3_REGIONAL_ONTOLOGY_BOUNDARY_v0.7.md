# P4-G3 v0.7 — 地域オントロジーとPR04 Z03の境界監査

2026-12-31 / TECHNICAL_TEST_PASS / GEOMETRY_JOIN_SCIENCE_HOLD / FACILITY_LEVEL_OUT_OF_SCOPE

## Input
- P4-G3 v0.6 `Z03_REGIONAL_EXPLANATION.csv` 11ゾーン、GH-A/B建物投影代理面積合計198824.28131445945m²。親CSV SHA256は成果の `PARENT_SHA256.json` に保存。
- Private Library `LIT-P4-G3_Z03_Regional_Context_Candidate_20261231.csv` 18件、打戻・獺郷等の歴史的地域・農地・制度・時点候補。**全項目が地名一致のみ、現行S06 Z03との幾何対応未照合**または地域範囲未確定。個々の候補に当該制約を明記。
- 新しいGIS処理や架空の地域統計値は追加しない。

## Results
18地域文脈候補を既存Z03面積と**参照用に並置**したが、確定的な空間JOINは **0件**。Z03-7／打戻、Z03-8／獺郷は歴史的地名の類似であり、旧P1のzone_codeや面積を現行S06 Z03へ同一視することはできない。
既存11 Z03の代理面積・金額を変更せず、道路アクセスや土地利用制度による施設農業集積を**因果説明として認定しない**。固定原単位下で地域差が代理面積比に比例するのは数学的恒等式。
施設個別の実栽培面積、稼働率、収量、売上のデータ取得・評価はLITの対象外で、追加必要データとみなさない。

## Technical verification
12件の規則・否定試験PASS。16景観／Z03代理面積の既存値を保全。 `CONTEXT_CANDIDATE_AUDIT.csv`、`Z03_CONTEXT_COVERAGE.csv`、`BOUNDARY_KNOWLEDGE_CLAIMS.csv`、入力2件のSHA/コピー、再現Pythonコード、自己完結HTML（埋込SVG）、原図SVG、日本語PDF（描画確認）、MD、テストログ・SHA manifestを含む。

## Artifact
`LIT-P4-G3_Regional_Ontology_Boundary_v0.7_20261231_PRIVATE.zip` 14,529 bytes SHA256 `d6b3b63ad9c706e2183a3e2787ddf1a35cf3e972b42c5279b0b34ee58fe5591d`。
Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/` file ID `126kq7rb5XvbGfdeXAi67D5te33f8v1zT`; 実ファイル再取得、SHA256・bytewise cmp PASS。ZIP CRC/メンバーSHA PASS。

## Remaining scientific gate
現行S06境界と歴史的Z03資料が両方利用可能なら、地域集計の地理的な境界照合のみ独立検証する。未取得でも作業全体を停止せず、地名候補HOLDを保持する。科学的採用、原単位/正式KCへの反映、Phase3 RC8改変はいずれも行わない。研究者判断ゲート維持。
