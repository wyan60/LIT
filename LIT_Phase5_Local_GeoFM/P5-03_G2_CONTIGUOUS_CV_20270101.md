# P5-03 G2 contiguous spatial holdout and embargo sensitivity (2027-01-01)

Run ID: **P5-03-RUN-20270101-G2CONTIG01**. Status **MECHANICAL_SOURCE_QA_PASS / ARCHITECTURE_LEAKAGE_HOLD / REAL_LEARNING_NOT_STARTED**.

## Real-source execution
Independently source-SHA checked owner-controlled Physical13 TIFF: 8,130,922 bytes, SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`. Raster EPSG:32654, 10m, 431×402, 13 channels; 163,898 all-13-channel valid cells.

Replaced 64×64 four-color patch layout with three **contiguous geographical** holdout candidates: quadrants, four vertical stripes, four horizontal stripes. Tested all four folds and Chebyshev embargo widths 4/8/16/32 cells: **48 geometry/mask validations PASS**, with exact train+test+purged sum 163898 and no train/embargo overlap.

At 32-cell embargo, mean training valid cells (4 folds): quadrants **108970**, vertical stripes **104369**, horizontal stripes **102958**; worst-fold counts 108237, 96571, 94809, respectively. Prior alternating-patch fold0 at 32 cells left only **132** train-valid cells; contiguous regional layouts substantially improve retained sample availability. This establishes geometry feasibility, **not** scientific independence. Global/coarse token and shifted-window model receptive fields, as-of temporal leakage and spatial autocorrelation still require architecture-aware guard tests and separate distribution holdouts. No particular guard width is approved.

## Stored technical evidence
- [PDF, 4 pages, executed results and 3 figures](https://drive.google.com/file/d/1CfEJC1fRg0dbL_cD5H01PNTBmq-8I8-Y/view)
- [Base64 self-contained HTML](https://drive.google.com/file/d/1gEAZO_fGhcg7cfBxvWKDP4lA9XQjcHTc/view)
- [Source-safe ZIP with reproducible code, CSV, PNG, Run manifest and SHA](https://drive.google.com/file/d/1vQpi9tj5HuzZLd0XokNh_LGXLmvxRnq5/view)

ZIP SHA256 local: `410886f1090d0e13e0eca449e23435e1980e5ed0b86749fd342b25b67a4e72dd`. 14 structural/guard tests PASS; ZIP CRC and local SHA256 manifest PASS. Drive upload accepted; remote byte-level readback **PENDING**.

No training, gradients, 64D/128D embedding or private point data published. Phase3/4 frozen assets unchanged. T0 measurement epoch/rights, T1/T2 text admissibility and scientific model training remain HOLD.
