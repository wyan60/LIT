# P5-04 G3 — Original vector and Spectral2017 retrievability check (2027-01-01)

**Status:** ORIGINAL_MANIFEST_AND_SCRIPT_TRACE_EXECUTED / SOURCE_PIXELS_AND_GEOMETRIES_NOT_REACQUIRED / GEE_ACCESS_HOLD / REAL_MULTIMODAL_TRAINING_NOT_STARTED.

## Read exact evidence
- Google Drive `ENV-07d1_20261217_205205_t9n8ze` folder (ID `1MBqOPFngN8GTyoUH-eKoGV9gcyJxuXzt`) contains vector_source_manifest.json and vector migration log, not standalone all source geometry files in its six direct children. Historical `vector_source_migration_log.txt` (ID `14DfbGA-fbshIwJAgX-QafhIOfut3s5qS`) recorded GEE source-to-GeoJSON *roundtrip PASS*:
  - `C03_Fujisawa_PLATEAU_Buildings`: **17,142** feature snapshots, 17,068 polygons (plus mixed geometries), fields `bldg_id,height_m,usage,created` etc.
  - `C08_H27_HOUSE2015_ROI`: **17,904** snapshots, mixed geometry; classification/year caveat.
  - `C11_Fude2021_4cities_ROI`: **6,138** snapshots, includes `edit_year,pub_year`.
  - `C06_Fujisawa_Chigasaki_Samukawa_MAFF_Fude2026_ROI`: **5,916**, post-2015 source; avoid silent anachronistic input.
  - `C11_H27_LAND2015_4cities_ROI`: **12,198** snapshots; land-use 2015 labels forbidden learning.
- `ENV-07d2_20261217_210910_CVNCUo` Drive folder ID `1pFi-8YRNgKLsSrxZVg4bLC7tIzTUY6Cq` contains metadata artifacts, property dictionary (ID `1EUN35cQPbYAzpq7C6SmFEGLk6W3WMVy9`), vector_spatial_log (ID `1DCpWPMCx4MD2iPFH757zvCrVJLSe7Mv9`), etc; prior spatial DB SHA `e76ab7b7ef6bb70892a19308dfdef950336b2ac7c53ae7721f3f8663f025646a` but DB bytes not present among directly listed folder files. This trace proves historical snapshot processing, not live original retrievability.
- Drive `metadata_audit_log.txt` (ID `1IdF1BJ7JqJ12NqizLo8M4pDCePpHu1w1`) separately records assets and grid. User's prior `C11_Spectral2017_Final10m` original TIFF was not returned by exact Drive name searches. Legacy GEE location `projects/japan-landscape/assets/C11_Spectral2017_Final10m` is established via [actual GEE script](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/scripts/C12_EV1a_6b_BuiltLandscape_ProfileCells_v01.js).
- `C11_Spectral2017_Final10m` contains 10 raw 2017 Sentinel-2 bands + 3 redundant PCA derivatives; raw ten only are conditional candidates. Native resolution 4×10m, 6×20m; 2017 versus 2015 epoch constraints remain.

## Source selection judgment
**Natural group:** Physical13 available and previously verified real bytes; Spectral2017 reflectance is a good candidate but not currently downloaded as pixels and no new SHA. **Complex group:** architectural geometry (PLATEAU independent 3D map) and H27 2015 building geometry are **distinct products**; their feature geometry and observation/created timestamps, license, coverage and content leakage must be independently verified. H27 **land-use category labels** forbidden, but geometrical building measurements may be possible only after source-column review and director approval. 2021/2026 parcel products are anachronistic for 2015 reference; may be separate later-year context, not contemporaneous 2015 facts. Derived Morphology24 input still under admission HOLD.
**Text:** original survey/historic reports found but source epoch/rights/spatial support separately HOLD; regional statements not placed at 10m as observations.
**No new model training or independent GEE export occurred.**

## Minimum next executor actions
1. In an authenticated GEE session, read exact source asset image metadata and per-band sampling for spectral / Quality10m, retrieve source-valid masked export of the 10 raw spectral bands only, projection/transform, native source support and cloud count; calculate source SHA from *actual exported bytes*. Maintain current mask-version and do not mutate GEE original.
2. Locate/obtain actual restricted PLATEAU buildings and 2015 H27 building geometry snapshots via registered archive/source location, check geometry and original timestamps, differentiate direct physical morphology from prior AE/H27 class-driven derived tables; rights explicit.
3. Build safe stage2 independent geometry tokens in memory only if approved; no public source reproduction; Stage3 text tokens respect original broad support and as-of.
4. Generate actual source coverage maps + source QA logs + PDF/selfcontained HTML + ZIP and append Master Catalog/issue. Report SOURCE_UNAVAILABLE not ABSENT if connector cannot access.

**Explicit STOP:** scientific training admission/major new experiment conditions and source rights not granted by prior technical QA. Never claim an Issue or runbook is an autonomous Agent execution.
