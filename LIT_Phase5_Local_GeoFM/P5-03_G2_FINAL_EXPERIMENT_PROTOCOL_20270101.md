# P5-03 G2｜独立Local GeoFM 初回実地域学習 実験仕様案 v0.1

Run ID: **P5-03-RUN-20270101-G2PROTOCOL01**
Date 2027-01-01. Status **DESIGN_AND_SOURCE_REUSE_QA_PASS / TRAINING_NOT_RUN / SCIENTIFIC_ADMISSION_HOLD**.

## Actual execution and reused evidence
- Independently SHA256-verified actual Physical13 GeoTIFF (8,130,922 bytes): `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`; EPSG:32654; 10m; 431×402×13; common-valid 163,898.
- Re-read **actual existing** G2METRICS01 results, rather than recomputing: adjacent standardized RMS median 0.155609 (326,429 pairs), random 50,000 pair median 1.098188; smoothing boundary top decile Jaccard σ1 0.5323, σ2 0.3744, σ4 0.2714; 4 quadrant high-contrast shares 3.53/7.49/13.18/15.64%.
- 12/12 machine QA checks PASS. **3 data-derived figures + 1 explicitly schematic figure**, source-safe PDF (3 pages), self-contained HTML, 10-line experiment matrix, 8 evaluation indicator specifications, 8 science adoption gates, Python reproduction code and SHA manifest.
- **Run-version consistency:** G2METRICS01 fold0 train 109,682 / test 40,081 / embargo 14,135; other earlier G2 runs have slightly different counts, so do NOT silently combine fold-wise metrics across versions.

## Experiment matrix
B0/B1 (reused) and proposed B2 are NON-LEARNING controls. M0–M4 specify T0-only 64D/128D Transformer hypothesis comparisons: masked physical reconstruction, local context, shifted windows, safe global aggregation, 128D capacity sensitivity. None executed or approved. T1 historic point/text and T2 event/regional text remain separately HOLD due to historical time, geographical semantic support, rights, and private data concerns.

## Evaluation
Separate regional blocked generalization from random masked reconstruction, heldout-source invariance, spatial nearest-neighbor shortcuts, seed/noise stability, boundary scale sensitivity and truly independent posthoc field evidence. Same Physical13-derived edge map cannot be treated as independent truth for Physical13-trained model. No training/validation leakage via train normalization, heldout K/V, pooled context, negative sampling or checkpoint selection.

## Remaining scientific authorizations
T0 underlying DEM ground-observation epoch UNKNOWN (2025-06-20 is file date, not ground date), rights and as-of validity for 2015 epoch, primary masked objective and its meaningfulness beyond local smoothing, independent generalization evaluation, and any T1/T2 input admission need research director approval. No real weight update, embedding production or semantics adoption.

**Google Drive**
- [Illustrated PDF](https://drive.google.com/file/d/1CSpyb40SUbLsJ3W7zMZLzdcMmOXZ8jRc/view)
- [Standalone Base64 HTML](https://drive.google.com/file/d/1A08Iz4oc553kV3cWlNWbGPSruIZnSHhD/view)
- [Reproducible ZIP](https://drive.google.com/file/d/1Q2IcNgLBXO9d729KMWN02qJP9jToLXu-/view)

ZIP SHA256 locally `c7ff019055aee2e5d1b6062a051ab3255d7a34b59b024ef676a33b4670b9a3a9`, CRC and member hashes PASS; Drive upload accepted but remote byte-level hash readback pending. No private source byte content in package, no change to frozen Phase3/4.
