# P5-03 G1 T0/T1/T2 heterogeneous token intake — 2027-01-01

Run: P5-03-RUN-20270101-FUSIONINPUT01. **Input-contract technical QA PASS, no model training, no learned embeddings.**

## Independent read-only verification
- T0 Physical13 source SHA256 5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812: same source, 431×402, 13 bands, EPSG:32654, 10m, 163898 all-band-valid cells.
- T1 historic 2006-assigned survey TXT 1748 point observations, SHA256 d956031e27e1d4fb187469709c78d7386e69b436638c465fcc095234cb7f5b07. 1631 inside Physical13 raster extent, 1569 in 13-band common-valid area, 1410 distinct in-grid cells and 1360 distinct all-band valid cells. These are private historical location references, not 2015 truths.
- T2 2015 March and November event: 12 previously indexed atomized claims (GitHub P5-01 source index), two valid-time dates. Primary official Web page bytes were NOT newly reacquired. Publication/update dates UNKNOWN. Spatial support is region/route and hard cell join is forbidden.
- Historical vocabulary XLS had source SHA validated in prior run; not re-parsed this run.
- 16/16 fixture, source, schema, and no-leakage QA checks PASS. T0 16×13 actual finite sample in private runtime, not released. No model forward/backward, gradient, checkpoint, 64D/128D output.

## Scientific separation
T0 Physical13 has unknown true ground observation date (2025-06-20 is file date). Historic T1 observations are assigned 2006-06-30, not directly 2015. T2 2015 event date does not establish content publication date or exact route. T1/T2 quarantined. AE, H27 classification, Global GeoFM, KC not used for learning. Phase3/4 unchanged.

## Deliverables
- [PDF](https://drive.google.com/file/d/1slddX8YAgR9qIUxdY0EMFt-nUMy-zspt/view)
- [Self-contained illustrated HTML](https://drive.google.com/file/d/1pxV-W2paxPGuayeYCJqVdYRLN2PKtPmf/view)
- [Evidence ZIP, code, CSV, SVG, PNG, MD, QA, SHA](https://drive.google.com/file/d/1SKCuNPANN-7wGKn7ljggDMvoo608BVrQ/view)

Local ZIP SHA256: 64c0ed388c2416327f90cf007cded31d4ce93675066b11d6c2f77f98b9e7aa25. Local member hashes and ZIP CRC verified. Google Drive upload accepted; remote byte-by-byte SHA readback not completed. Real multimodal training remains science HOLD.
