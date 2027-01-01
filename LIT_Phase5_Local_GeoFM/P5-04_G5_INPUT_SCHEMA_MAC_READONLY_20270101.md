# P5-04 G5｜実データ入力スキーマ・マスク・バンド別検収
2027-01-01 | Run `P5-04-G5-READONLY-SCHEMA-PREP01`
**Status: MAC_AUDITOR_PREPARED_SYNTAX_PASS / SOURCE_MISSING_NEGATIVE_CONTROL_PASS / G5_MAC_REAL_BYTES_NOT_YET_RUN / SCIENTIFIC_ADMISSION_HOLD**

## Context
G4 Mac user-submitted 24/24 size+SHA PASS, no missing/mismatch. Read-only next stage checks actual data characteristics on same existing file paths. No re-export or editing of Phase3/4, no model training.

## Script
`p5_g5_input_schema_audit.py` is bundled with exact G4 `SOURCE_FILES.csv` expectations and executed **only syntax / missing-file negative test in current container**, not run on Mac files. Rasterio+NumPy required; pyarrow optional. mac `lit_p5_mps` may need pyarrow for vector schema.
- Reverify 6 value GeoTIFF and 6 separate weight masks SHA+bytes, rejecting source differences.
- Compare EPSG:32654, 431x402 10m affine or 44x41 100m LST affine, expected band counts (13/13/20/1/24/21).
- Mask positive/partial weights, per-band numeric valid counts/min/max/means without exporting source pixels.
- 2017 spectral canonical B2/B3/B4/B5/B6/B7/B8/B8A/B11/B12 (native 10m four, 20m six) **candidate**; exclude derived PC1–3. Validate actual band descriptions and original ordering before science admission.
- Vector 12 Parquets expected SHA, optional schema+row counts.
- If any SHA/shape mismatch stop, no replacement/correction.
- **H27/AE/Global GeoFM labels/embeddings and KC ontology are evaluation-only**, not learning inputs. Morphology24 use depends on independent underlying built/parcel source and time/rights.

## Run command on Mac
```bash
cd ~/Downloads/LIT-P5-04-G5-INPUT-SCHEMA-001_v0.1_20270101_PUBLIC
python3 p5_g5_input_schema_audit.py
```
Output: `~/LIT_P5_04_G5_INPUT_SCHEMA_AUDIT/{SUMMARY.json,RASTER_ASSET_QA.csv,RASTER_BAND_PROFILE.csv,SOURCE_BYTE_CONFIRM.csv,VECTOR_SCHEMA_QA.csv}`.

## Actual evidence and caveats
- `python -m py_compile` PASS.
- source-missing in this disconnected container returns non-PASS (exit 2) and complete JSON/CSV evidence: negative control as expected, **not Mac failure**.
- No actual Mac G5 raster data analysis, no validated spectral per-band values; no learned multimodal 64D/128D embeddings.
- Interpretation: validation of source input contract, not scientific accuracy, rights or causal effects.
- ZIP local CRC PASS; ZIP SHA256 `203e4305ab0bada701624afb3554e2646e5decc4fb98a41ebbcb6bc87bceec6d`. Drive raw-byte readback pending.

## Artifacts
- [Illustrated PDF](https://drive.google.com/file/d/1nfG4FI-NDKH7-j8PV2g-uVeqTCT6YuuV/view)
- [Base64 figure self-contained HTML](https://drive.google.com/file/d/19KolArlvySlXgjfeH1P1w-dTkRE98Ogh/view)
- [Script/24 SHA rows/diagram/report/SHA ZIP](https://drive.google.com/file/d/1RMXgV6GMhEcYHZHs5mEjvah6cPauKOGk/view)

Next gate Mac actual G5 summary + band/vector CSV; then decide original heterogeneous learning eligibility. Issue [#80](https://github.com/wyan60/LIT/issues/80).
