# P5-03 G2 — Physical13ラベル非依存の空間同質性・境界診断 v0.1
Run ID **P5-03-RUN-20270101-G2METRICS01** (2027-01-01)
Status: **REAL_SOURCE_DESCRIPTIVE_METRICS_PASS / SCIENCE_SEMANTIC_VALIDATION_HOLD / MODEL_TRAINING_NOT_RUN**.

## Real-source method
Original owner-controlled Physical13 raster exact byte SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`, EPSG:32654, 10m, 431x402x13, all-13-channel valid **163,898**. Diagnostic normalizer fitted on a **new** fold0 definition (upper-left 201x216 cells with 32-cell embargo: train 109,682/test 40,081/embargo 14,135), which is **not the same exact fold mask as prior G2-contiguous experiments**. Never treat this split as approved final science CV.

No AE/H27/Global GeoFM/Knowledge Core/class labels used. Standardized 13-band pairwise root mean squared difference: **326,429** valid 10m adjacent pairs median **0.155609**, vs 50,000 spatially randomized valid pairs median **1.098188**, ratio **7.0573**. These measure **spatial physical contrast**, not independently validated meaningful landscape identity.

Top-decile local contrast candidate boundary threshold **0.551855** (dataset-defined, not ground truth). Top-decile Jaccard versus masked Gaussian smoothing sigma 1/2/4 pixels **0.5323/0.3744/0.2714**; artificial normalized Gaussian channel noise 0.05 gives score correlation **0.99842**, top-decile boundary Jaccard **0.96960**. Four region top-decile shares 0.0353/0.07495/0.13184/0.15637. Directional lag feature contrast evaluated at 10/20/40/80/160/320/640m in East and South directions.

**Scientific caution:** agreement between future embeddings trained on Physical13 and Physical13-derived 'boundaries' is circular/descriptive validation only; independent field/text/temporal evidence or heldout materials are required to claim emergent semantic landscape knowledge. Randomized pair baseline is not an autocorrelation-preserving inferential null. Top-decile threshold and artificial-noise distribution not scientifically approved.

No Tensor forward, gradients, model weight updates, 64D/128D embeddings, landscape classes. T0 time-of-survey and source rights, T1/T2 training, semantic acceptance all HOLD; Phase3/4 untouched.

## Artifacts
- [Real-figures PDF](https://drive.google.com/file/d/1q2Ps7GkR4tQmmw0PamJj3astPIfjI_pz/view)
- [Self-contained HTML (three Base64 original executed figures)](https://drive.google.com/file/d/15Ug-0VwgftxmkxiH5aiWQMz9mNNjb1Vs/view)
- [Public-safe reproducibility ZIP (script, summary CSV/JSON, 3 actual figures, QA, SHA)](https://drive.google.com/file/d/10PnmvW94xegPwIl23g6YxfPlknubfwzg/view)
Source-safe archive ZIP SHA256 `bc69261bc39b98598468a17bd66ab6720f248b6fd25b68bda89e12a338b58188`. 14/14 local QA PASS; ZIP CRC PASS. Drive upload accepted; remote binary SHA readback pending.
