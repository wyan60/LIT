# G16C provenance gate correction — C11 validated derived spectral product
Date: 2027-01-02
Status: RESEARCH-DIRECTOR CORRECTION / INFERENCE NOT_YET_RUN

The director explicitly clarified that native Sentinel-2 per-pixel contributor reconstruction is **not a required blocking gate** for testing an existing, validated C11-derived input product. G16C's archived SUPPORT_HOLD was a truthful historical execution result under its earlier unnecessarily strict precondition; it must not be overwritten or misrepresented.

## Primary evidence readback
C11 primary report: https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/spectral/C11_Spectral2017_technical_report.md
- GEE COPERNICUS/S2_HARMONIZED L1C TOA 2017, 54 granules/54 days, Cloud Score+ cs_cdf >= 0.60, 10 common spectral bands, at least 15 valid observations; annual bandwise median.
- Native 10m B2/B3/B4/B8 and native 20m B5/B6/B7/B8A/B11/B12, bilinear interpolation intended to 10m output. Native measurement scale remains 20m for those six bands.
- Final GEE Asset `projects/japan-landscape/assets/C11_Spectral2017_Final10m`, exported with documented EPSG:32654 10m transform [10,0,354260,0,-10,3919300], 431×402; original C11 Tasks showed successful six Asset and two CSV exports. Full original GEE production script was not archived as a file; do not claim exact pixel-by-pixel contributor proof.
- G7 and G16C already validated pinned derivatives and selected 96 valid 10m centers, Q1 fold/terrain/S2 support at derived-grid level, and two object contexts with 32 overlapping centers. Mac G16A heldout 90×3-condition 64D 17,280 components bitwise identical and max abs error zero.

## Revised gate: derived-product technical experiment
Use existing SHA-verified 10m C11-derived spectral raster **as the defined input** for bounded frozen-model tile reproducibility; do not require source-native 20m pixel contributors for this limited goal. Represent six 20m bands as resampled measurements, not independent 10m observations. Status of native lineage remains `NATIVE_CONTRIBUTOR_NOT_RECONSTRUCTED` (nonblocking limitation), not `NATIVE_CONTRIBUTOR_PASS`.

Required before inference:
1. Read back Mac private G16A `NATIVE_PARITY_RESULT.json`, G16B `RESULT.json`, and G16C restricted selection and object slot QA; verify fingerprints and exact selected cells.
2. Construct 13×36 inputs for the same G16C 96-cell union, using unchanged frozen G12 Q1 train-only normalization, C11/G7 raster values, S2 four-neighbor offsets, same masks/token order, and validated 30m polygon slots; verify all finite/valid, exact shared-cell tensor/mask equality across both tile and union paths, halo/fold/purge, and no derived-data leakage. If this fails, report `MODEL_INPUT_HOLD` with evidence.
3. If 13×36 inputs pass, run the unchanged Q1 two-group simultaneous checkpoint on Mac MPS in inference-only mode. Compare the **32 shared centers** across tile A, tile B and union using G16 registered tolerances latent atol 3e-5, rtol 2e-5, cosine distance <=1e-6; record per-context 64D, missingness and failures. No retraining, no full-region inference.
4. Archive new versioned technical report and QA evidence to GitHub, Drive, Master Catalog and Issue 80 without overwriting G16C initial manifest. Keep raw coordinates, object geometry, per-cell embeddings and weights private.
5. G14 independent boundary remains unavailable and landscape scientific accuracy NOT_TESTED. Do not overclaim independent 10m native S2 support.

## Interpretation
Research director authorized a correction to *fitness-for-purpose* technical acceptance, not a retroactive assertion of original native pixel contributor weights. Historical C11 production-code incompleteness remains documented. Do not repeat full C11 source audit or download raw satellite data.
