# G11-NEXT Native Mac MPS real-source model update acceptance and Q0 analysis
Date 2027-01-02. Parent G11 `G11_20270102_111318_41519833`. Native run `next_geo_v01_20270102_112641_afb7ae96`. User-submitted Mac Terminal MANIFEST excerpts.

## Actual execution
`status=PASS_EXECUTED`, device `mps`, 2027-01-02 11:26:41.220–11:26:45.250 JST. Model NATURAL_ONLY 60 optimizer steps 1.5417s; TWO_GROUP_SIMULTANEOUS 60 steps 0.7597s; TWO_GROUP_STAGED 60 steps 0.7594s. **Total 180 new real-source updates**, not the previous G10 180. Sample heldout Q0 n86; G10 source and mask/preprocess reused. These are console-supplied results; the restricted raw MANIFEST, per-field files and checkpoint bytes were **not independently acquired in this chat**.

## Exact Q0 metrics and context
|Arm|Visible raw MSE|Visible scaled MSE|Geo-only raw MSE|Geo-only scaled MSE|No context raw MSE|
|---|---:|---:|---:|---:|---:|
|Natural|0.0005259370186425016|0.6456533289071537|0.0005412911801265019|0.6939380017419394|0.0007458196646978465|
|Simultaneous|0.0004814190476326948|0.5963237450846737|0.00047125626899786644|0.582430805714187|0.000729502283183577|
|Staged|0.00048376984359537546|0.5982084991860234|0.00047859390619167284|0.5844605262353422|0.0007341858498268333|

Baseline visible raw=0.0006106762355938228, scaled=0.7446673894014595; geo-only and no-context train-mean raw=0.0006297774460372014, scaled=0.6944870775530978.
Geo-only vs train mean **raw MSE** reductions: natural 14.05%, simultaneous 25.17%, staged 24.00%. **Scaled MSE** reductions: natural 0.08%, simultaneous 16.13%, staged 15.84%. Both two-group arms beat baseline on both scales. The simultaneous arm has small advantage over staged here, **not definitive**.
Visible raw MSE versus neighbor mean reductions: natural 13.88%, simultaneous 21.17%, staged 20.78%. None of the all-masked no-context arms beats train-mean. This contrast supports reliance on actual available geospatial context, but cannot alone prove semantic geospatial representation.

## Scientific limitations and next gate
- The 8 visible / 6 geo-only / 2 query-only mask mix was selected after the *same Q0* G11 posthoc diagnostic. Re-evaluation on Q0 is **exploratory**, not confirmatory; no hyperparameter tuning to Q0 and claiming validation.
- S2 target is center spectral 2017; geo-only context is Physical13 plus H27/parcel, subject to source date and geometry support. 3-modality original text still NOT_RUN because heldout eligible text anchors were 0. Do not substitute missing text tokens.
- MSE improvement is a narrow regression result. 64D effective-rank, independent landscape truth, regional meaning and stability require separate diagnostic. Do not infer success in automatically forming meaningful landscape classes from S2 reconstruction alone.
- Next: first **archive the actual per-arm outputs/checkpoints and summarize read-only results** via Codex with no further source reprocessing. Then conduct *pre-registered* Q1/Q2/Q3 support-safe splits, compare matched baseline and metadata; no repeated rechecking C11/C12/G4/G5. Include natural-only vs composite ablation, and fixed input mask schedule, no new substantial architecture tuning before confirmatory test. Preserve raw vs standardized metrics separately and negative results.
- Source-safe artifacts are allowed on public GitHub; private model checkpoints/raw geometry/source text remain Mac owner-only. Recorded user terminal evidence is not independent Mac file SHA check.

**Verdict:** NATIVE_MPS_TRAINING_TECH_PASS / EXPLORATORY_Q0_GEO_CONTEXT_GAIN / CONFIRMATORY_GENERALIZATION_NOT_ESTABLISHED.
