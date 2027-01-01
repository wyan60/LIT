# P5-03 G2 T0独立Physical13モデル：初回実地域学習・結果
Run ID: P5-03-RUN-20270101-T0FIRSTMULTIFOLD01 · 2027-01-01
Actual PyTorch optimizer training executed; scientific advantage NOT ESTABLISHED; model checkpoints PRIVATE/temporary and not released; T1/T2 learning HOLD.

### Actual source and run
Source Physical13 SHA256 5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812, 431×402×13, 10m, EPSG:32654, 163,898 all-band-valid. Four contiguous quadrant folds / 32-cell Chebyshev purge, train-only per-channel normalization, 2,500 8×8 train patches and 512 evaluation patches per fold, 25% masked, PyTorch 2-layer/4-head Transformer Encoder 64D, AdamW 160 optimizer updates per run (4fold). Extra 128D sensitivity Fold0, also 160 updates. Total 5 actual trained models / 800 weight-updating steps, one seed 20270101. No AE, H27 LU, Global GeoFM, KC, 2020 population, T1/T2 or historic private text as learning inputs.

| fold | untrained model 64D MSE | trained 64D MSE | no-learning visible-patch mean MSE | trained / baseline |
|---|---:|---:|---:|---:|
|0|1.047545|0.093909|0.085352|1.100|
|1|1.184605|0.229392|0.216227|1.061|
|2|2.373762|0.639091|0.549801|1.162|
|3|1.925534|0.623605|0.599497|1.040|

128D Fold0 = 0.093648 vs 64D 0.093909 and non-learning visible-patch mean 0.085352. All 5 trained runs improved on random initializations, but none beat the non-learning visible-patch mean; no scientific claim of superior contextual or semantic landscape representations. Model masked-input perturbation check max output change 0 for each run. QA 12/12 PASS (technical/source/leakage scope), NOT scientific landscape success.

Evaluation limitation: At inference, within each geographically heldout 8×8 patch the model observes the other 75% cells; it is NOT predicting the whole unseen region without observed context. Prior region-wide nearest-neighbor tests use a DIFFERENT task and must not be numerically pooled. Test loss observed each 20 steps, though checkpoint at fixed 160 steps; no independent blind evaluation, no multiseed repeat or multiscale context. Ground observation date UNKNOWN; 2025-06-20 file date not measurement.

### Source-safe deliverables
- [Illustrated 3-page PDF](https://drive.google.com/file/d/1E2MIKmbR-Yzrsz4hQ_LPXQ1H6jaFyBbu/view)
- [Self-contained image-embedded HTML](https://drive.google.com/file/d/1XjODTeHFClV3vNmA-w58VPTNIGjZqxUv/view)
- [ZIP: experiment CSV, training curves, code, 3 PNG figures, QA, source hash, reports](https://drive.google.com/file/d/17yd85DIVy0P2GopjP7tB8RsJQ1OIhASN/view)

Public ZIP locally measured SHA256 03f5ab312eb58df18aafbccdc6c186e3fcfa806d2f5bc5efcd07180650feae17; CRC and member SHA PASS. PDF rendered and visually checked. Drive uploads accepted; remote byte-SHA recheck pending.

Checkpoint governance: Five .pt model checkpoints produced in restricted /mnt/data private temporary working directory, omitted from public ZIP/GitHub. They are NOT durably archived/released. Approved restricted location and source rights confirmation remain HOLD. Phase3/4 frozen resources unchanged.
