# P5-04 G6-C | User-uploaded 239-row actual G6B CSV semantic audit

Date: 2027-01-01. **ACTUAL_CSV_READ_ALL_239_ROWS / SCIENCE_APPROVAL_0 / NO_NEW_TRAINING.** Source: user-uploaded `G6B_FIELD_ADMISSION_CANDIDATES.csv`; 239 rows ×10 columns. Analysed with pandas locally; no source pixel/vector raw data were transferred.

## Crucial finding
239 records are **not 239 independent geographic features**. The breakdown is **92 raster bands + 144 general GeoParquet container-schema columns (12 files ×12 same generic fields) + 3 text-corpus placeholders**. These are different units. The GeoParquet schema includes `asset_name,snapshot_row,feature_uid,source_stream_sha256,source_role,properties_json,source_geom_type,source_wkb,projected_wkb,polygon_wkb,polygon_status,polygon_area_m2`. Most are metadata or serialized geometries. In particular, **source properties nested in `properties_json` are NOT unpacked here**. PLATEAU `height_m,floors_ag,usage`, H27 `ITEM001..016`, 2021 `farm_type,edit_year,pub_year` were NOT reviewed field-by-field in G6B even though historical original source dictionaries expose them. `polygon_area_m2` is potentially a physical spatial feature with appropriate support and date, but must not be misinterpreted as an independent per-cell observed value.

## Exact status in uploaded CSV
- CONDITIONAL=23: 13 Physical13 `b1..b13` (original observation time not known), 10 2017 Sentinel2 reflectance `B2,B3,B4,B5,B6,B7,B8,B8A,B11,B12` (4 native10m, 6 native20m). *No approval inferred*.
- EXCLUDE=52: 24 H27-LAND vectors, 24 Z03/zone reference vectors, 1 H27 land-use raster, 3 Spectral2017 derived PCs. Precisely none automatically becomes a new training feature.
- HOLD=164: 20 LST, 24 Morphology24, 21 Institutional21, 96 generic vector container columns from 8 source asset series, and 3 text placeholders. NOTE generic vector HOLD per 8 assets ×12 = 96, **not original measurement attributes**. Other 48 vector generic columns were excluded by source.
- Counts across 6 stage groups: NATURAL43=23 CONDITIONAL+20 HOLD; COMPOSITE84 HOLD; COMPOSITE_CONTEXT36 HOLD; POSTHOC_CONTEXT21 HOLD; EVAL_ONLY52 EXCLUDE; TEXT3 HOLD. **23+52+164=239**.

## Decision for next G6-D
1. Freeze G6-B as *schema-level preliminary screening*, not field-level scientific admission. Set approval=0.
2. Use existing Phase2 `vector_property_dictionary.csv` from ENV-07d2 or safely read keys/types from `properties_json` on Mac into a **separate property-key metadata table**. No raw geometry/attribute values or private rows leave Mac. Reuse Mac G5 schema and SHA; no repeat source checks.
3. Distinguish source-specific physical variables vs codes/labels, timestamps/validity, native polygon support, source rights; compare 2015 / 2017 / 2021 / 2026 without treating them as same observation year. Avoid deriving supervision from H27 LAND, AE or Knowledge Core.
4. For 20 LST bands decode exact 2 observed-source bands vs derived 18 before entry. For 24 morphology disentangle 2015 building vs 2021 parcel features; apply column-level origin and temporal tests.
5. T1/T2 originals and regional claims remain HOLD until rights/valid-time/support review. Proposed model curriculum nature→composite→text, no real new training without source-science admission.

## Evidence links and integrity
The supplied CSV is analyzed as actual input. Reusable audit summary and plots: [PDF](https://drive.google.com/file/d/19QMP33XpqZN4ivfuI-EbtcwnJnFRlKMZ/view), [self-contained HTML](https://drive.google.com/file/d/11uyIuhuHAYjuVR25wG6Hovv5CdbOrZhp/view), [ZIP with stage/asset breakdown and priority subset](https://drive.google.com/file/d/1ZxUe62TWf2hhwqusJ9H0VsYkWamfjXiC/view). Local ZIP sha256 `4f1e9d31abfd0fbe0e73990072124851d3ca9d46490981d17d4e38ffa77f18ab`. Original uploaded CSV is not redistributed in the public ZIP (only aggregated / selected metadata); no source rights or scientific approval granted.
