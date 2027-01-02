# Phase5 G16 — Native small-tile inference parity and spatial-support QA (Agent runbook)
Date: 2027-01-02
Status: READY / NOT_EXECUTED. This runbook is not a G16 run result.

## Required readback (selective)
- LIT_Master_Catalog/README.md and MANAGEMENT_POLICY.md.
- LIT_Phase5_Local_GeoFM/G15_SCIENTIFIC_ACCEPTANCE_AND_G16_RECOMMENDATION_20270102.md
- G15_20270102_131539_a7292554/G15_RUN_MANIFEST.json and its G13 provenance.
- G12_20270102_113825_748f0c01 archived code, checkpoint, fold train-only normalizer, heldout predictions/64D embeddings and exact input masks; read only required assets.
- G13 provenance + the corresponding checkpoint and preprocessing fingerprints.
- G14 independent boundary reference remains INDEPENDENT_REFERENCE_UNAVAILABLE.

## Scientific purpose / strict limits
A **technical validation**, not a new landscape classification or scientific evidence of independent land-use classes. Native 10m grid/cell correspondence, valid supports, masking and tile-overlap consistency are the objective. Use only one saved, provenance-verified G12 fold/arm checkpoint initially. Zero training updates. Do not infer the complete 167,245-cell region, rewrite frozen Phase1–4, re-download satellite data or redo C11/C12/Phase1–4 validations. Keep raw coordinates, checkpoint bytes, per-cell and per-anchor embeddings private on Mac.

## Procedure
1. **Reopen original evidence**: verify actual byte SHA-256 and size for one checkpoint, normalizer, mask, input array, heldout 64D arrays, preprocessing script and configuration. Historical manifest SHA alone is not a new verification. Report REUSE / HOLD for every input.
2. **Exact parity**: reconstruct the original inference path with identical checkpoint, fold, normalization fitted only on training subset, token order, missingness, context window and masks. Reproduce the archived 64D heldout embeddings for the chosen fold/arm. Record max absolute/relative difference, exact equality count, dimensionality, sample IDs, tolerance set BEFORE interpretation. Fail closed if preprocessing or mask provenance cannot be recovered; no substitution.
3. **Tile selection**: after parity PASS choose two small overlapping 10m tiles inside documented valid coverage, with explicit halo and representative missing/edge cases; record CRS, affine/grid origin, 10m cell center, shape, coverage, fold holdout/purge exclusion, and complete input-source IDs. Reuse saved raster/object assets without new acquisition. Do not derive dense cells from sparse 100m heldout anchors.
4. **Native support QA**: verify Sentinel-2 native 10m/20m bands (resampling provenance, not false independent 10m samples), terrain 56-cell receptive context, building polygons and agricultural parcels (geometry/IDs/intersections), H27 observational presence flags, missing vs zero vs outside coverage, spatial/time support and mask semantics. Reject unobserved made-up values. H27 pre-existing AE labels and Knowledge Core/Global GeoFM embeddings never enter as teacher.
5. **Tile inference & invariance**: infer only the selected valid tiles with the same frozen checkpoint, no optimizer steps. Compare overlapping 10m center cells inferred in each tile and (if safely feasible) a corresponding united window, with identical halo and masks. Report per-dimension max/median abs diff, cosine distance, edge/interior split, number of excluded invalid cells and reasons, and spatial neighborhood diagnostics. No invented pass threshold; preregister numeric tolerances using floating-point backend considerations.
6. **Decision gate**: if stage 1 or 2 fails, STOP before tile inference, report PARITY_HOLD. If native supports/masks/overlap fail, report SUPPORT_HOLD or TILE_INCONSISTENCY; do NOT publish pseudo-map. Only when technical PASS, compare small-tile 10m patterns descriptively to G15 sparse ~100m profiles; landscape-class accuracy remains NOT_TESTED because G14 independent reference is unavailable.

## Required deliverables and evidence
- RUN_MANIFEST with run ID, execution environment (Mac MPS), start/end, actual steps, seed, checkpoint/normalizer hashes, input fingerprints, numeric tolerances, new optimizer updates=0, inference count and excluded cells.
- PARITY_QA.csv, SUPPORT_QA.csv, TILE_OVERLAP_QA.csv, SOURCE_LINEAGE.csv; optional privacy-safe aggregated figures.
- Detailed illustrated Japanese report MD + self-contained embedded-figures HTML + PDF; original figures, code, config, privacy-safe evidence ZIP, file SHA256 manifest, README.
- Separate labels for TECHNICAL_PASS / SCIENTIFIC_HOLD / ARCHIVE_PASS; all private raw assets stay Mac-only.
- Non-destructive GitHub/Drive archival and selective Master Catalog ASSET/LOCATION/AUDIT supplemental registration, with actual readback and SHA; do not overwrite shared registers automatically. Record inaccessible vs nonexistent distinctly; manual user Mac check only when genuinely required.
- GitHub Issue #80 result entry with concrete run ID and links; the runbook itself must not be described as execution.

## Scientific follow-on (not authorized by this runbook)
Full-region 10m inference, changed loss functions, alternate 3-factor experiments, official independent landscape taxonomy and model adoption need separate decisions. 
