# P4-G3-02 施設農業原単位候補の仮想感度計算 v0.2

2026-12-31 / DETACHED_TEST_PASS / ACTUAL_ES_SENSITIVITY_AND_SCIENCE_HOLD

## Actual source and caution
P4-G3 v0.1より、Phase3由来の登録済 `PR-GH` coefficient candidates 3件：1,950 / 3,070 / 4,400 JPY/m2/year（候補、科学的HOLD）、legacy 5,940 JPY/m2/year（別記録で保持）。PR04の式レコード3件 `PR04_GH_low`, `PR04_GH_standard`, `PR04_GH_high` は `sum(eligible_function_area_m2 * coefficient_JPY_per_m2_year)`、結果単位JPY/year。**数値順の3候補をlow/standard/high式へ正式マッピングした根拠は未確認**。原単位候補の地域・時点・作物・栽培面積の適用条件も未承認である。

## Shadow calculation (not real geographic valuation)
Arbitrary hypothetical eligible functional area = **1,000 m2**. Applying numeric-sorted candidate rates purely as a test yields 1,950,000 / 3,070,000 / 4,400,000 JPY/year; arithmetic high–low spread 2,450,000 JPY/year. These outputs are **not** actual crop yield, sales, greenhouse coverage area, or LIT-ES evaluation rows; they are a formula interface / unit / non-adoption demonstration, not scientific sensitivity inference. Actual eligible functional area is UNKNOWN, not 0. No existing RC8 row updated.

## Negative gates
10 code checks PASS incl. 3 candidates / 1 legacy / 3 PR04 formula variants, unit, all H​OLD, explicit hypothetical area, no formal metric mapping, no adoption, no ES run. PR03 H27 open-field classification is already separated from greenhouse; no double GH subtraction.

## Deliverables
`LIT-P4-G3_Greenhouse_Sensitivity_v0.2_20261231_PRIVATE.zip`, 8,657 bytes, SHA256 `0edadd5734b4c1ae82a42461df70abeaf4545897bd4cb1269f50b9cf4eb6bd09`. Code/CSV/scenario gate/standalone inline-SVG HTML + original SVG, PDF (rendered/visually inspected), MD, manifest, member SHA/ZIP CRC.
Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file ID `1AcrFD6hpSKvz0MeEscaMfNTkZzBT3acu`: upload→materialize→bytewise SHA256 comparison PASS.
Parent v0.1 exact registry audit: [P4-G3 PAQT](P4_G3_PAQT_COEFFICIENT_SANDBOX_v0.1.md).

## Remaining research decisions
Exact site/cell polygon growing area, crop/product and time scope, coefficient scenario provenance, ID-bound formula mapping, validated production amounts and effect on actual LIT-ES PR04/PR03 remain HOLD. Research lead scientific approval required for any adopted coefficient or baseline recalculation. Proceed independently to verify actual area/evidence where accessible, but do not gate the whole project on missing documents.
