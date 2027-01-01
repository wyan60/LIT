# P5-04 G5｜Mac実機入力スキーマ・原バンド／マスク検収結果
Date 2027-01-01 · Run P5-04-G5-MAC-READONLY-INPUT01 · [Issue #80](https://github.com/wyan60/LIT/issues/80)

## User-submitted Mac terminal evidence
Environment: MacBookPro14, `lit_p5_mps`; command `python3 p5_g5_input_schema_audit.py`; execution UTC `2027-01-01T13:10:31.668482+00:00` (JST 22:10:31.668).
```json
{
  "time_utc": "2027-01-01T13:10:31.668482+00:00",
  "run": "P5-04-G5-MAC-READONLY-INPUT01",
  "raster_assets": 6,
  "raster_fully_valid": 6,
  "spectral_raw_candidate_bands": 10,
  "spectral_derived_excluded_bands": 3,
  "raster_band_rows": 92,
  "vector_files": 12,
  "vector_sha_pass": 12,
  "vector_schema_read": 0,
  "vector_backend": "pyarrow unavailable: vector schema check SKIPPED",
  "problems": [],
  "decision": "SCHEMA_QA_ONLY_NO_SCIENCE_OR_RIGHTS_ADMISSION_NO_LEARNING"
}
```

**Verdict:** USER_SUBMITTED_MAC_G5_RASTER_SCHEMA_PASS_6_OF_6 / VECTOR_SHA_PASS_12_OF_12 / VECTOR_PARQUET_SCHEMA_NOT_TESTED. `raster_band_rows=92` reported, not independently inspected row by row in this session. `problems=[]` means no error detected in **executed checks**, not 100% complete scientific admission; pyarrow optional vector schema read SKIPPED. G4 earlier 24 of 24 SHA PASS independently in same user-reported Mac session.

## Next targeted step
In `lit_p5_mps`, optionally `conda install -n lit_p5_mps -c conda-forge pyarrow -y`, then rerun **same script**; that will activate the pending vector schema and row-count readback. Or apply a separate vector-only audit from the already verified GeoParquet, avoiding wasteful repeat SHA/rasters. Preserve underlying original source and no model weights or learning yet.

**Independent Local GeoFM scientific admission HOLD:** Physical13 and 10 observed-band 2017 Sentinel-2 candidates may be used only after observation epoch/rights and spatial-source linkage accepted; exclude 3 spectral PCs as independent variables, AE/Global GeoFM/H27 LU labels/KC teaching inputs; Morphology24 built/parcel origin/time and rights HOLD; text T1/T2 validity and spatial support HOLD. No 3-stage actual multimodal training was executed.

### Evidence boundaries
This GitHub record uses the actual console JSON supplied in this conversation; `~/LIT_P5_04_G5_INPUT_SCHEMA_AUDIT/{SUMMARY.json,RASTER_ASSET_QA.csv,RASTER_BAND_PROFILE.csv,SOURCE_BYTE_CONFIRM.csv,VECTOR_SCHEMA_QA.csv}` have not been independently transferred or byte-reverified here. Source file contents remain local and unchanged.

## Final complete Mac technical acceptance — 2027-01-01T13:16:28.997532Z
The research director submitted the second actual Mac console run after successfully installing `pyarrow`. This **supersedes the earlier vector-schema skip as the latest execution status**, while preserving both runs in the audit trail:
```json
{
 "time_utc": "2027-01-01T13:16:28.997532+00:00",
 "run": "P5-04-G5-MAC-READONLY-INPUT01",
 "raster_assets": 6,
 "raster_fully_valid": 6,
 "spectral_raw_candidate_bands": 10,
 "spectral_derived_excluded_bands": 3,
 "raster_band_rows": 92,
 "vector_files": 12,
 "vector_sha_pass": 12,
 "vector_schema_read": 12,
 "vector_backend": "pyarrow available",
 "problems": [],
 "decision": "SCHEMA_QA_ONLY_NO_SCIENCE_OR_RIGHTS_ADMISSION_NO_LEARNING"
}
```
**Latest technical disposition:** `USER_EXECUTED_MAC_G5_RASTER_6_OF_6_VECTOR_SCHEMA_12_OF_12_NO_PROBLEMS`. This is successful Mac **technical schema/byte/mask gate**, not scientific fitness, source licensing/temporal validity, or approved 3-stage real model training. Original individual per-band CSV and row-level results were not transferred to this chat; the claim is based on user-provided executable terminal output. No source modification. Proceed to source-specific training-admission boundary; do not keep repeating 24 SHA / schema validation absent input changes.
