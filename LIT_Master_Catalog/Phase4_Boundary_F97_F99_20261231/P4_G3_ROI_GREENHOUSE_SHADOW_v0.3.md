# P4-G3 v0.3 — 施設農業の既存A03 ROI面積を再利用したshadow再現計算

2026-12-31 / NON-DESTRUCTIVE TECHNICAL REPRODUCTION PASS / SCIENCE HOLD

## Existing GIS evidence reused, not rebuilt
From the existing ES-M02-A03 productivity report and Regional Ontology B04–B06, GH-A/B **proxy building roof footprint** for the A03 study ROI is **19.8824 ha = 198,824 m²**. It is NOT actual growing area, operational area, farmer-reported greenhouse area, Fujisawa municipality-wide area or a newly calculated GIS geometry. For reference, Fujisawa citywide candidate GH footprint 46.77 ha belongs to a **different spatial scope** and must never be substituted.

Registered PR-GH candidate amounts: 1,950 / 3,070 / 4,400 JPY/m²/year. Legacy 5,940 is separate; all are unapproved. Application to this GH-A/B proxy is a documented earlier diagnostic hypothesis, not approved field-specific real productivity.

## Calculation
\(value_{JPY/year}=198824m² × coefficient_{JPY/m²/year}\).
Low 387,706,800 JPY/year = 3.877068 億円/year.
Middle 610,389,680 = 6.1038968 億円/year.
High 874,825,600 = 8.748256 億円/year.
Hypothesis span high–low = **487,118,800 JPY/year**.
Legacy standalone reference 1,181,014,560 JPY/year (not mixed with the 3 candidate band).
The middle hypothesis reproduces existing A03 report's displayed **約6.10億円/year** at two decimal places. This checks arithmetic and reuse of archived ROI proxy, **not external accuracy** or empirical greenhouse output.

## Validation and limits
Seven deterministic tests PASS: hectares→m², prior report mid-scenario reproduction, three scenario ordering, high–low spread, proxy label preservation, NOT_ADOPTED state, and legacy separation. Reproducible CSV/Python, SVG original and self-contained inline SVG HTML, PDF (rendered and visually inspected), Markdown, SHA manifest and ZIP CRC PASS.
Original source A03 geospatial raster/polygon objects were not re-accessed and re-hashed in this run; no new GIS zonal statistics, spatial class 160 cross-tab or cell-level sensitivity. Actual land/crop production, planted floor area, occupancy and explicit PR04 formula-ID scenario binding remain HOLD. Do not use these numbers as observed sales or independent regional evaluation.

## Artifact and preservation
`LIT-P4-G3_ROI_Greenhouse_Shadow_v0.3_20261231_PRIVATE.zip`, 7,501 bytes, SHA256 `b865f93e096b7d24dd26338bc1376fec66bfe381dd58235129784b4b6bc351e7`.
Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file id `1CNR-dFBqdICkKjL3TkgW1sMlqUIytYtU`; upload, re-materialization, SHA and actual bytewise comparison PASS. Frozen RC8, Knowledge Core, original coefficient DB and 216 science HOLD unchanged.

## Next
If needed, retrieve the archived A03 private calculation GIS package and examine exact Z03 / GH50 distributions for shadow spatial variation rather than create new area estimates; do not equate building footprint proxy with cultivation area. Scientific approval of coefficient, formula and target spatial scale remains researcher gate.
