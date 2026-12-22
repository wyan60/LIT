# ES-M02-A01 surface v0.8-preflight — parcel diagnostic (2026-12-22)
## Status
REUSE: existing parcel archive (188,488 parcel polygons), 2026 N03 municipal boundary, existing v0.7.2 extracted road/label registers and v0.7.3 relative alignment acceptance. NEW: read-only source schema and CRS sensitivity audit. HOLD: source licence, exact datum, parcel-scale registration, price unit approval, distance cutoff. Do not rerun mosaic/OCR or overwrite prior resources.
- Parcel source has parcel identifiers/quality attributes, no price attribute; no embedded CRS.
- Municipal boundary IoU 98.3% in both EPSG:2451 and EPSG:6677 (no axis swap), centroid distance 18.9 m; EPSG:30169 IoU 77.9%, centroid distance 471.4 m. Axis swap incompatible. Not a parcel-level accuracy acceptance or proof of datum.
- Suggested primary output: municipality-conditioned nearest valued road 10 m proxy, source/distance/confidence bands; reuse validated official-grid computations. Parcel-based frontage assignment is a comparative optional local layer; flag multiple frontage/no frontage. Do not invent values or assume legal valuations. No new surface generated in this preflight.

## Private deliverables
Saved and byte-equal readback verified:
- ES-M02-A01_PRIVATE_parcel_preflight_v0.8.zip (73,201 bytes; SHA256 88ddb22ff0b6e2568257dfd3ade9fe4bc51090be6f3973845aa1242f8c8bea18)
- ES-M02-A01_PRIVATE_parcel_preflight_v0.8.html (51,753 bytes; SHA256 5d2fc4a59f0544cffc4d61e6642013dfd42651f88fed2d86489d1486b176d52b)
ZIP includes actual parcel_audit.py, build_report.py, inputs.json, run.log, summary.json, RUN_MANIFEST.json, illustrated HTML and Markdown, original PNG. Embedded PNG bytes verified locally; visual rendering not independently checked. Private source not redistributed. This is an ES specialist progress registration; consolidated DM01 script/workflow inventory still queued.
