# P4-G3 v0.8 — 歴史的図ラベル点と現行Z03：証拠階層の限定照合

2026-12-31 / TECHNICAL_TEST_PASS / HISTORICAL_AREA_GEOMETRY_HOLD / FACILITY_LEVEL_OUT_OF_SCOPE

## Reused evidence
- `LIT-KC-RO-001-D02-01_HISTORICAL_GEOREFERENCE_v0.1_20261230.html` (existing independently prepared overlay, table 2). Historical map text-label positions for eight yato numbers had previously been overlaid on **current Z03 display cells**. This is point-location information for **the position of a map label**, not the location or extent of a valley's surveyed polygon.
- `LIT-P4-G3_Regional_Ontology_Boundary_v0.7_20261231_PRIVATE.zip` contains 18 contextual candidates and existing PR04 zonal proxy/interpretation, none geometry-verified as an area match. Input SHA256 recorded in `PARENT_SHA256.json`.

## Results
Eight label points fall in four distinct current Z03 display zones:
- 谷戸1 → Z03-13（遠藤004）
- 谷戸2・3 → Z03-7（打戻）
- 谷戸4・5・6・7 → Z03-15（芹沢）
- 谷戸8 → Z03-14（行谷）

These are **eight already-recorded location matches**, not eight independent area/polygon overlays performed anew. They cannot validate historical valley polygons, PR04 proxy area assignment to historical areas, or causal interpretation. In particular, Z03-15 contains four historical map labels; it cannot substitute for the four historical valley study units. Z03-8 獺郷 has zero of the eight D02 labels; the v0.7 context remains name-only/geometry HOLD. No historical polygon JOIN is approved; confirmed historical area overlap **0**.

## Verification and deliverables
12 rules/negative checks PASS, including no area allocation and no inferred study-area overlap; page 1 PDF rendered and visually inspected, stand-alone HTML with inline SVG and independent SVG original. Source-derived eight-label CSV; five-zone crosswalk status CSV; source SHA register; Python code; MD/PDF; ZIP manifest/CRC verified.

`LIT-P4-G3_Historical_Label_Boundary_v0.8_20261231_PRIVATE.zip`, size 14,328 bytes, SHA256 `9eb5d57347509f45f1d79f0f5fe4c93ba0cf2553ce97b2a542ebaedd9840421c`.
Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file ID `1gmOh9y_2W5LiJMpQc_AJnhPi5r13P8t2`. Uploaded, re-materialized, SHA256 and byte-level compare PASS. No authoritative LIT-ES coefficient / Knowledge Core / frozen RC8 / 216 scientific HOLD altered.

## Follow-up
Leave historical polygon intersection as **individual HOLD**, since source polygons are unavailable or not verified. Proceed to P4-G3 technical cross-version closeout rather than treating unavailable historical geometry as a reason to stop. Facility-level production assessment remains OUT_OF_SCOPE, not missing evidence.
