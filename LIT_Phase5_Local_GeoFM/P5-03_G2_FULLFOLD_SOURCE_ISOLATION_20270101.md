# P5-03 G2 — 全域4-fold DataLoader・Global pooling・実Tensor遮断検証
Run ID: P5-03-RUN-20270101-G2FULLFOLD01 (2027-01-01)
Status: REAL_T0_FOLD_LOADER_AGGREGATE_AND_PATCH_TENSOR_QA_PASS / MODEL_TRAIN_NOT_RUN / T1T2_SCIENCE_HOLD

Verified exact Physical13 8,130,922-byte original SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`; 431×402×13, EPSG:32654, 10m, all-band-valid 163,898. Four **contiguous quadrant** holdout folds with 32-cell (~320m) embargo. Train/test/embargo valid counts: fold0 109911/39884/14103; fold1 108237/41785/13876; fold2 109405/40585/13908; fold3 108325/41644/13929.

Full raster source controls: perturb only test cells. Train-only data-loader values, 13-channel train-only means/std and shared train-only global summary remain **bit-equal**. **Incorrect all-valid global summary changes by max 18.008/18.867/18.325/18.803** across four folds. Implemented source-indexed masks and checked 14/14 QA.

Actual PyTorch MultiheadAttention executed on two real 16×16 source-valid raster patches, one from train-only and one test-only, using full-fold statistics and full-fold pooled values. 2 seeds×64D/128D×3 pathways×2 isolation = 24 cases. Max train output perturbation without masking: local-only 0 (negative control), cross-region K/V 3.374375, global summary 4.874009. **Isolated cases all 0.0**. Autograd test heldout-input gradient max isolated 0, unmasked nonzero. This is NOT a full-region 163898-token attention forward or model learning. No optimizer/weights/checkpoints, no learned 64D/128D embedding. T1/T2 remain held out, source epoch and rights HOLD.

- [PDF with actual source mask and tensor charts](https://drive.google.com/file/d/1x0h7L1bRzmi8EGX5T1LuJp3KPKkcGq-l/view)
- [self-contained illustrated HTML](https://drive.google.com/file/d/1mmfvEv6u0d7Nhd2bBSdIOdpsDn3wkGI7/view)
- [source-safe ZIP with reproducible code and 3 numeric CSV, QA, manifest, member SHA](https://drive.google.com/file/d/1LbLcnR3SneEtZ7J7Sl-s3rAF7cCZJPjR/view)

ZIP SHA256 `ec9fa19833f4b6ee625560c2e724374c5eee6a603679f81459e8c2347679e436`. Local CRC+SHA PASS, Drive upload accepted, remote byte-level checksum readback PENDING. Original TIFF and private point-level source are not redistributed. Phase3/4 unchanged.