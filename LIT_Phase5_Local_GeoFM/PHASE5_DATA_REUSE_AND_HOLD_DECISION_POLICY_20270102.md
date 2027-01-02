# Phase5 common fitness-for-purpose data reuse and HOLD decision policy
Date: 2027-01-02
Status: Research director instruction / effective for subsequent Phase5 runs
Scope: Local GeoFM inputs from C11/C12 and Phase1–4 evidence, including terrain, Sentinel-2 derived spectral data, buildings, cadastral/agricultural parcel geometry, land-use observations and regional text. Does not supersede permissions or scientific leakage safeguards.

## Decision principle
Previously acquired, processed, stored, validated and catalogued data are **eligible for reuse for the documented task**. An inability to reconstruct every original native pixel/object contributor, every intermediate processing step, or the complete original production script is **not by itself grounds to HOLD a bounded technical inference experiment**, when an existing product is fit for purpose and the required actual bytes/metadata/input invariants can be verified.

For all modalities:
1. Start from Master Catalog README and MANAGEMENT_POLICY once per session, then selectively inspect the matching original archive, method/version, source/epoch, spatial support, rights, and actual available derivative. Reuse prior C11/C12/G7/G12/G16 quality decisions; never redo bulk SHA or reacquire data without a specific changed dependency or fault.
2. Preserve distinct provenance states: documented transformation, product-level verification, source-level contributor reconstruction, and independent scientific validity. Missing detailed provenance should be a recorded limitation (`LINEAGE_DETAIL_NOT_RECONSTRUCTED`), **not automatic blocker**.
3. Technical acceptance should verify selected product's exact grid/CRS/cell indices, finite/missing masking, time and resolution semantics, consistency with pinned input/preprocessing, fold/purge isolation and the intended inference task. Native 20m S2 bands are 20m observations resampled on a 10m output grid, not independent 10m measurements.
4. Observed building/parcel shapes, land-use mapping and regional text must preserve spatial support, epoch, IDs and permissions; no unlabeled implicit teacher, no use of AE/Global GeoFM outputs or Knowledge Core as model teacher. When historical land-use labels are EVAL_ONLY, keep them excluded from training; do not broadly promote them because a HOLD was relaxed.
5. Use STOP/HOLD only when a **material blocker** is evidenced: inaccessible required actual bytes; actual hash/schema/grid mismatch affecting reproducibility; invalid/unknown observation support needed for the specified claim; confirmed leakage between train/heldout or teacher contamination; violated rights/privacy; or method/scientific adoption requiring director decision. If a limitation affects a stronger claim but not the bounded technical test, perform the bounded test with explicit scope and leave the stronger claim NOT_TESTED.
6. Distinguish `REUSE / NEW / UPDATE / HOLD`, technical PASS, archive PASS, scientific HOLD, and input rights. Do not retrospectively rewrite earlier HOLD manifests; issue a versioned acceptance addendum grounded in new purpose/decision.
7. Agent may autonomously complete approved non-destructive checks and subsequent bounded inference, report including negative findings; no stepwise permission loop for already-approved work. Formal model/label adoption, destructive changes, rights changes, publication and major experimental design changes still require director gate.

## Immediate application to G16
The originally archived G16C `NATIVE_S2_CONTRIBUTOR_HOLD` is a historic result under an overstrict contributor gate. C11 2017 L1C 10-band annual composite (54 dates, Cloud Score+, native 10m and 20m) and G7/G16C product QA are sufficient to attempt **limited C11-derived 10m tile reproducibility**, with missing per-native-pixel contributor weights documented as a nonblocking limitation. Read Mac G16A `PARITY_PASS` and G16C 96-center object QA; check frozen 13×36 inputs, shared 32-cell identity and missingness; only then run the unchanged Q1 model on small overlapping tiles with registered tolerances. Zero retraining, no full-region inference. G14 independent landscape boundary remains unavailable and landscape accuracy NOT_TESTED.

## References
- C11 primary technical report: https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/spectral/C11_Spectral2017_technical_report.md
- G16C correction: https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G16C_C11_DERIVED_PRODUCT_GATE_CORRECTION_20270102.md
- G16C archived evidence: https://github.com/wyan60/LIT/tree/b1b639cd3a720118857e0ee515bdb5cd39d031c1/LIT_Phase5_Local_GeoFM/G16C_20270102_143329_cd6c9900
