# P5-04 G6-D — PLATEAU source-first corrective verification (2027-01-01)
**Status: SOURCE_EXTRACTION_PROVENANCE_AND_PRIOR_REAL_DATA_SUMMARY_VERIFIED / RAW_GML_BYTES_NOT_RELOADED / SCIENCE_ADMISSION_PENDING**.

## Correction
The previous unconditional statement "PLATEAU contains no usable height" was wrong. This investigation did not take the research director's recollection as authoritative; it recovered the **original 2026-11-11 C03 extraction provenance record** and 2026-12-20 Mac-derived actual attribute-level dataset summary.

### Original extraction definition and record
Primary project source: [C03 research plan / 2026-11-11 original PLATEAU extraction](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C03_fujisawa_endo_landscape/01_research_plan.md).
- Source archive `C03_Fujisawa_Buildings.zip` from user, 20 CityGML mesh files, extracted `bldg:Building` 25,419 buildings in input and **17,142 intersecting ROI** as non-duplicated building features.
- The **height** attribute `height_m` maps to **`bldg:measuredHeight`** in original CityGML, not a posthoc calculation from floors. 17,007/17,142 present, 135 missing, median 5.8m, maximum 47.7m. Code 9999 converted to NULL.
- `floors_ag` ground floor count present 12,472/17,142, missing 4,670. `usage` classification code values present 17,142/17,142 across 15 observed codes; full code meaning may need original specification.
- Shape drawn from **`bldg:lod0RoofEdge` roof outline**, not precisely ground building footprint: roof overhang possible. Source original coordinate order was lat/lon/elevation then re-ordered lon/lat for EPSG4326 shapefile; strict datum transformation was not done.
- Crucially **PLATEAU source only covers part of Fujisawa**; ROI across other municipalities is not a complete PLATEAU building inventory. When combining with H27, missing coverage must not equal missing buildings.
- Generated export `C03_Fujisawa_PLATEAU_Buildings_GEE.zip` and extraction code `C03_extract_PLATEAU_buildings.py` exist as recorded prior conversation artifacts; actual original GML archive was not byte-read in this session, so retain limits.

### Independent actual-asset corroboration
2026-12-20 saved Mac attribute summary in user's Library `貼り付けたMarkdown(20261220-061619).md`, lines 503–632: `height_m` **17,007** valid, min 0.6, mean 5.653707, median 5.8, max 47.7; `floors_ag` **12,472** valid, classes 1–14; `usage` **17,142** valid /15 codes. Prior Phase2 `vector_property_dictionary.csv` from Drive file ID `1EUN35cQPbYAzpq7C6SmFEGLk6W3WMVy9` independently records null vs numeric data types: height 135 null/17,007 numeric, floor 4,670 null/12,472 int.
Phase2 G4/G5 original asset 24 SHA and schema checks accepted by user Mac, unchanged.

## Research-director-scoped decision
- Withdraw "no height" on technical grounds. **Height is genuinely present** in original mapped CityGML source and processed snapshot. Whether to learn height on Local GeoFM is an independent scientific choice; default present as conditional candidate, not automatic inclusion. Retain existing design focusing on one unified **PLATEAU+H27 building source group** (polygon shape, height optional, floor, usage), and agricultural parcel shapes only.
- G6-D did not independently load native CityGML bytes, evaluate feature-level positional uncertainty, or certify year/rights/overlap. **Scientific/rights adoption HOLD**.
- Do not over-audit all source fields. Inspect only target fields and original semantics; no AE/H27 landuse label teachers.
- Supersedes prior [G6-D simplified selection](P5-04_G6D_RESEARCH_DIRECTOR_SIMPLIFIED_SOURCE_SELECTION_20270101.md) statement "height unavailable" and [G6-D definition locator](P5-04_G6D_EXISTING_DATA_DEFINITIONS_LOCATOR_20270101.md) where it repeated same; other parts remain intact.
