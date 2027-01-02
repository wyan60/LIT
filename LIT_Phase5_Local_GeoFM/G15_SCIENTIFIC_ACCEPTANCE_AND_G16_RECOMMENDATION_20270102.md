# G15 Local GeoFM intrinsic geography: accepted technical evidence, unresolved scientific representation
2027-01-02. Read back primary archived `LIT_Phase5_Local_GeoFM/G15_20270102_131539_a7292554/G15_REPORT_JA.md`, `G15_RUN_MANIFEST.json`, `G15_METHOD_LIMITATIONS.md`, and `G15_FULL_GRID_FEASIBILITY.json` from commit `56bbda50eb4dbfb9157e86d3e970cbe5000aa031`.

## Readback findings
- 9 models/27 saved 64D heldout arrays/264 sparse (~100m stride) anchors, 0 new optimizer steps, 0 checkpoint inference. No new full-grid embeddings.
- GEO latent 4-nearest geographic 100m adjacency hit: natural Q1 19.2%, Q2 20.8%, Q3 16.4%; two-group simultaneous 12.5%,14.3%,13.1%; staged 13.1%,14.3%,12.8%. Uniform null ~4%. **Adding object group decreases direct adjacency hit in all three folds**. Interpretation can be nonlocal similarity but is NOT proven.
- GEO group stability (Ward k2/3/4, resampled and leave-one 300m block): natural 0/9, simultaneous 8/9, staged 7/9. This is 9 fold-by-k settings, **not nine independent regions/models**. Q3 k2 stable ARI 1 yet 100m cross-group connections near random allocation: stable clusters do not imply spatially coherent geography.
- Effective rank GEO two-group 1.83–2.84 (natural 3.18–4.00). PCA3 pair distance ranks Spearman ~0.997–0.999 but local 4NN Jaccard only 0.542–0.740, so near-neighbor topology not perfectly preserved; PCA3/nominal64D information not independently diverse.
- Spatial-distance/terrain-matched strata: H27 presence mismatch gives higher latent distances for simultaneous/staged 30/30 strata; parcel mismatch in 26/26 and25/26. The input relation is expected and is not independent semantic discovery or causal explanation.
- Previous G12 spectral-regression results vs train-fold mean are positive for composite across Q1–Q3, but stronger same-information geographic k8 wins Q1 and Q2. Do not conflate prediction vs richness or independent landscape classes.
- G14 independent reference boundary condition remains 0 eligible; no validated landscape-boundary outcome. Common Master Catalog supplement integration still HOLD (don't overwrite shared register to hide conflict).
- G15 feasibility estimates single full 167245×64 FP32 embedding ~42.8MB, 9 layer ~385MB; runtime and eligible supports NOT measured and no full-grid 10m model output exists.

## Recommended next scientific gap: G16 small tile native-support inference validation
Only technical, **no model retraining**: use one chosen existing G12 checkpoint with fold-bound train-only normalizer, reproduce saved heldout anchor 64D embeddings **bitwise or predefined numeric tolerance** with exact same mask, then infer two small tiles including halo and known missing/edge cases. Validate CRS/10m anchors, object geometry coverage/ids, native 20m spectral support, terrain 56-cell window, fold/purge boundary, token ordering, no fabricated values for unobserved cells, and overlap of tiled vs untiled output. All raw tiles/latents remain Mac restricted.
If parity or support fails, don't produce a pseudo-map, report the precise discrepancy and stop before full region. If tests pass, evaluate local 10m-to-100m spatial heterogeneity vs previous sparse G15; still not yet independent landscape boundary validity. Do not auto-run 167k full region inference.
G16 is a proposed next phase, **not started by this file**.
