# P5-03 G2 guard-width sensitivity (v0.2; 2027-01-01)

Run ID: P5-03-RUN-20270101-G2PREFLIGHT01 | Status: TECHNICAL_REAL_SOURCE_AND_4FOLD_GUARD_SENSITIVITY_PASS / SCIENCE_TRAIN_HOLD.

Starting from v0.1 (16/16 QA PASS), extended **actual** Physical13 common-valid 10m raster fold-mask tests across guard radii 4,8,16,32 cells (4 folds × 4 widths = 16 checks). Each train/test/purged sum equals 163,898 common-valid T0 source cells. Example fold 0 train-valid 106,751 / 94,856 / 67,720 / **132** cells as guard grows; fold 1 116,140 / 105,179 / 79,734 / 15,496. A 32-cell guard can make the originally selected 64x64 checkerboard tile scheme unusable; **do not recommend a specific guard or holdout layout without architecture-specific effective receptive-field check and independent region-block evaluation.**

No optimization, loss training, checkpoints, actual GeoFM 64D/128D embeddings. Source and private survey records unrepublished. Frozen Phase3/4 unchanged. Scientific admissions T0 rights/epoch and T1/T2 as-of/geography HOLD. Local ZIP CRC and 16-member manifest SHA PASS.

- [Illustrated PDF v0.2](https://drive.google.com/file/d/1LgFz98oFD8GL-j_iGbweDB9eHdyI1-vX/view)
- [Self-contained HTML v0.2](https://drive.google.com/file/d/1wTMIKsgenUnILtJ8HIMGyXODlZ-VjoqV/view)
- [Public-safe ZIP v0.2 including reproducible T0 QA code and guard sensitivity CSV/SVG](https://drive.google.com/file/d/1xn7p5wbqYg2N4VqfUr3hX6XAuCu9xeNK/view)

ZIP SHA256 locally measured `bd1be3aa54a97cfb9688ec17a898675bfa47901a6f7c164bd872ea13b105a818`. Remote Drive byte-level recheck pending.
