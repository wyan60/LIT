# P5-03 G2 source-aware science gate preflight (2027-01-01)

**Run ID** P5-03-RUN-20270101-G2PREFLIGHT01
**Status** REAL_T0_FOLD_AND_NORMALIZATION_QA_PASS / SCIENCE_TRAINING_HOLD

Executed non-destructively on *real independently SHA-verified* restricted Physical13 source raster. Confirmed SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`, EPSG:32654, 10 m, 431×402×13, **163,898** all-band-valid cells.

64×64-cell four-color block partition, each heldout cell has 4-cell guard/purge in training (NOT certified sufficient for shifted/multi-scale receptive fields). Per-fold train/test/purge valid source cells:
- fold0 106751 / 46268 / 10879
- fold1 116140 / 37900 / 9858
- fold2 109580 / 43776 / 10542
- fold3 118429 / 35954 / 9515

Train-only normalization mean/std for 13 bands×4 folds (52 rows). No-learning train-mean standardized holdout RMSE for 52 rows, overall median 1.028822. **This is a diagnostic baseline, not a trained GeoFM performance metric.** Source-label/temporal leakage gate and deterministic geometry checks 16/16 PASS. T1 historic, T2 regional event as-of, and T0 DEM epoch/rights all remain admission HOLD. H27, AE, Global GeoFM, 2020 census, later Knowledge Core blocked from model learning.

**No optimizer, backprop, checkpoint, real 64D/128D embedding, clustering, or semantic/science adoption was performed.** No source TIFF pixels, private coordinates or individual texts published. Phase3/4 frozen artifacts unchanged.

Artifacts:
- [PDF](https://drive.google.com/file/d/1k-Qvz1sambIVmFoIhj_5i-4r-rSTpZ42/view)
- [Self-contained HTML (2 embedded original SVG)](https://drive.google.com/file/d/1_BQ_hO1GZ5pWO3L506xAHlv3GzRKGWnV/view)
- [Full source-safe ZIP, reproducible code, CSVs and JSON, SHA256](https://drive.google.com/file/d/1sy156IB4JEelyIgooVJjXjEQjMdAdEdx/view)

Locally generated, rendered and visually checked 2-page PDF. ZIP CRC PASS, SHA256 manifest includes outputs. Drive upload accepted; remote byte-level SHA readback remains separate. Master Catalog registration planned/updated as tracked below. Prior P5-02 v2.1 and P5-03 G1 v0.2 retained.