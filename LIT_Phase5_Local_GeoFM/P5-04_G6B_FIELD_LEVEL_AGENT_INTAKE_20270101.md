# P5-04 G6-B — Field-level source admission extraction from previous G5 Mac QA
Date: 2027-01-01, linked [Issue #80](https://github.com/wyan60/LIT/issues/80).
**Status: TOOL_IMPLEMENTED / SYNTHETIC_SCHEMA_QA_PASS / MAC_REAL_G6B_NOT_RUN / SCIENCE_APPROVAL_HOLD / NO_REAL_3MODAL_TRAINING.**

## Execution actually completed
- Reviewed frozen G5 Mac output schema by reading its exact source program `p5_g5_input_schema_audit.py` from prior verified user-delivered ZIP mounted in current session. Original Mac G5 results exist only on user's Mac; cannot read actual per-field data yet.
- Produced executable `p5_g6b_field_admission.py`, Python standard library only. Input: existing `~/LIT_P5_04_G5_INPUT_SCHEMA_AUDIT/{SUMMARY.json,RASTER_ASSET_QA.csv,RASTER_BAND_PROFILE.csv,VECTOR_SCHEMA_QA.csv}`; output new `~/LIT_P5_04_G6B_FIELD_ADMISSION/{G6B_FIELD_ADMISSION_CANDIDATES.csv,SUMMARY.json,SOURCE_G5_FILE_FINGERPRINTS.json}`.
- No rerun of 24 source SHA or source conversion, no raw pixel/geometry reread. Output candidate science-status values `CONDITIONAL`, `HOLD`, `EXCLUDE` only; **0 `APPROVED` by construction**.
- Parsed 92 band roles (2017 S2 observational 10; 3 derived PC excluded; Physical13 source-specific; LST100m HOLD; H27 land-use EXCLUDE; Morphology24 temporal/lineage HOLD; institutional HOLD). Parsed every actual vector column name once Mac G5 CSV available, not attribute values. H27 land-use vector EXCLUDE, building geometry/numeric attributes HOLD pending source semantics, MAFF 2021/2026 parcel time held, PLATEAU height/floors candidate but no approval. Added three T1/T2 text source-group placeholders with region/route/point spatial support and rights HOLD; **not private text contents**.
- Executed Python compile + positive fixture + intentional incomplete-G5 negative fixture: **3/3 local tests PASS**. Synthetic fixture had 92 raster rows and 12 vector metadata entries and generated 131 `candidate_rows`, **not actual Mac record count and not an empirical observation**. Rejected G5 vector_schema_read=0. PDF illustrated source gate rendered/visually inspected; HTML embeds SVG; ZIP CRC/member checksum verified.
- Actual Mac native G6B candidate row count pending. No external autonomous Agent process started; this is direct tool creation and testing of its Mac execution package. No training updates.

## Decisions for G6
1. User-submitted G4 (24/24 SHA) and G5 (6/6 rasters, 92 bands, 12/12 vector schema) remain accepted; do not redo.
2. Dataset archive correctness != suitability. Year-specific 2015/2017/2021/2026 observations must not be treated as one year. Native 20m/100m source supports retained even when output 10m.
3. Forbidden for model training: pre-existing AE/Global GeoFM, H27 landuse classes, KC/ontology derived labels, AE-selected C12 table.
4. **Next:** run once on Mac, inspect `G6B_FIELD_ADMISSION_CANDIDATES.csv` for field meanings and any unexpected columns. Assess source licenses, epochs and support with the research director before any 3-group learning; compare sequential vs simultaneous at identical valid sources/compute after gate.

## Deliverables
- [Illustrated PDF](https://drive.google.com/file/d/1tIZ01KjDXgvypGRTtX9SEcfZP6CSULX6/view)
- [Self-contained HTML](https://drive.google.com/file/d/1UDUr7A18TayKAEuKkajsnfK3qRmL5ZH7/view)
- [Safe ZIP including Python script, synthetic test QA, figure sources and SHA](https://drive.google.com/file/d/1cUvzQIQ1y-qYpsTT4cboL7nCFKdL-BEV/view)

Archive ZIP SHA256 `16017b1e7bb0298fa442bd5f4dcd3f8a30df4a1b0d3a454c677f6b913137c9f9`. Local ZIP CRC passed. Drive accepted upload; independent Drive byte SHA remains HOLD.
