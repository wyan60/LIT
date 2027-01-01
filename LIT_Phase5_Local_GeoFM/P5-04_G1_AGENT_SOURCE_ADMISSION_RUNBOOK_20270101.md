# P5-04 G1 — Agent handoff: real multimodal source admission and staged-learning readiness
Date: 2027-01-01 | Status: RUNBOOK_READY / SOURCE_SEARCH_PARTIAL / AUTONOMOUS_AGENT_NOT_STARTED
Parent: [Issue #79](https://github.com/wyan60/LIT/issues/79)
Predecessor: [P5-04 three-stage technical fixture](P5-04_THREE_STAGE_INPUT_CONTRACT_20270101.md)

## Research director's fixed decisions
**自然系（高空間精度）→複合系（土地被覆・人間活動など、混合的な情報）→文字情報（低・不均一な空間支持）**. Each source stays true to its observation date / version / observation support. This is not a fixed cause→effect chain. Existing Landscape Intelligence AE, Global GeoFM, H27 land-use 2015 labels, Knowledge Core and ontology are **NOT model input, target, teacher, feature, pseudo-label or frozen weights**. Separate posthoc evaluation only where authorized. Emphasize cross-group relation, heterogeneous regional structures and scientific interpretation; numerical metrics are auxiliary whenever effect material.

## Start and scope
1. Read `LIT_Master_Catalog/README.md` and `MANAGEMENT_POLICY.md` once, relevant asset/location/dataset/reference/run rows only. Reuse physical13 verified SHA `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`. Never rewrite Phase3 RC8 / Phase4 frozen corpus.
2. Search actual current Drive, GitHub, and available Private Library; distinguish PRESENT / FOUND_METADATA_ONLY / FOUND_UNVERIFIED / NOT_ACCESSIBLE / ABSENT. No user download requests until sources exhaustively targeted.
3. Candidate **natural** independent raster: Physical13; raw independently observed Sentinel-2/S2 bands, NDVI, independent vegetation/water/rain/etc only if actual observation, epoch and provenance are independently confirmed. Prior AE-derived PCs/labels not allowed. Existing C11 spectral report is a *locator*, not proof that raw training pixels exist or are permitted.
4. Candidate **complex**: independently observed multi-date raw satellite spectral/land-cover/physical human-activity layers, building footprints / roads / use measurements if allowed. Existing H27 2015 land-use **categorical classes** stay EVAL_ONLY even though the source is archived; never silently convert to one-hot training target. Missing source ⇒ mark DATA_HOLD, do not synthesize real evidence.
5. Candidate **text**: historic survey TXT (1,748 points / private; source observation year unknown and '2006-06-30' is merely assigned), lexical XLS (denominator unknown), Y06 two 2015 events (12 atom statements, region/route support, web publication date unknown), 2005–08 local reports; preserve original rights, epistemic role, timestamp, location support, approximate uncertainty. Do not assign route/region statements to precise 10m grid cells. Private texts, exact coordinates, student IDs and checkpoints never public.
6. Produce source-level `ADMISSION_MATRIX.csv` with IDs and fields: dataset, stage, status, source_url/internal_location, accessible_original, checksum_state, spatial_support, native_resolution, coordinate_reference, actual_valid_time, publication_or_file_time, rights, teacher_leakage_risk, 10m_link_method, acceptance_gate, next_action. Missing values explicit UNKNOWN/HOLD.
7. Align independent admitted real layers on **shared 10m output anchor** WITHOUT pretending coarse data are actual 10m measurements. Native resolution and observation support retained as per-token metadata; cross-attention pooling only within allowed geospatial/temporal support.
8. Run deterministic smoke tests: reorder same token set -> same output within float tolerance; spatial/temporal metadata permutation (without co-permuting data) -> detect changes; ablate groups -> finite gradients; train/test fold source isolation; equal compute sequential vs simultaneous run profiles; correct provenance counts. **Real multimodal training only if independently admitted source + scientific/rights checks pass.**
9. Preserve exact run fingerprint including canonical fold mask hash to prevent G2-vs-G3 protocol contamination. Compare heldout observed-patch vs fully blind regional evaluation separately. Avoid simply optimizing masked MSE.
10. Produce diagrams (actual georeferenced coverage and support plots), HTML with embedded real figures, PDF, original PNG/SVG, script, CSV, code, tests, SHA manifest, ZIP, GitHub and Drive readback; Master Catalog append only. Require provenance report and STOP at real-data admission major science gate. No unapproved source rights change, formal scientific adoption or public release.

## Evidence located via current connected Drive metadata search (NOT training admission)
- Historical H27 C08 folder `https://drive.google.com/drive/folders/1UWPkxKHf-dUMEs3QaIurb1ZW05S-nuGS` — EVALUATION_ONLY, not direct Local GeoFM feature.
- `20261216, GeoFM_LIT_AE_vs_Sentinel2版.pptx` Drive file ID `1XTR26jM8ubf3It5W04ASVW7aWc0upJZH` — comparative deck, source locator only.
- `TECHNICAL_REPORT_JA.md` (Sentinel2 query) file ID `1QY1JStFov9aTjEuaUB_L7cJMrNqt6jfN` — potentially spectral provenance, read before treating as real pixels.
- Y06 existing regional context `LIT-KC-RO-001-B01_Y06_v0.1_20261229_PRIVATE.html` ID `1ahxWLQjiNRzlHvCSadnk7Zo2NcdgBu9X` — original private reference.
- Historic survey source provenance in `P5-01_SOURCE_INTEGRITY_AND_LOCATION_CLOSEOUT_v1.0.csv` and `P5-01_FINAL_MATERIAL_ADOPTION_REGISTER_v1.0.csv`.
- Physical13 already real and audited; G1 3-stage architecture 19/19 TECH PASS but stage-2 and stage-3 were synthetic fixtures; 0 model updates.

## Agent execution truth
**This handoff file is not itself an Agent process.** Only label RUN_STARTED / COMPLETED after a named actual executor with recorded timestamps, code, source access, outputs, and verification runs. Existing direct connector search is a real human-assisted interactive metadata discovery and is not asynchronous or autonomous. If no executor is connected, retain status `AGENT_EXECUTION_NOT_STARTED` and complete safe discovery in this session; do not claim that Issue creation launches a job.

## Decision gate
Gate A: source pointers, source/rights/time/support validated ⇒ director reviews admissibility for actual staged scientific training. No scientific adoption of proposed features merely because data can be read. Gate B after actual training and model evaluation; interpretation even if no quantitative advantage.
