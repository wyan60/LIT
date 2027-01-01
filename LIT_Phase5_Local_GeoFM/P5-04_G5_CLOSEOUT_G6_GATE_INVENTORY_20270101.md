# Phase5棚卸し／P5-04 G1–G5 Closeout と G6移行判断
Date 2027-01-01 · Run P5-04-G5-CLOSEOUT-20270101 · Research director requested inventory before continuation.
Status: **TECHNICAL_CLOSEOUT_COMPLETE; SCIENCE_ADMISSION_HOLD; REAL_MULTIMODAL_TRAINING_NOT_STARTED**.

## 1. Confirmed study progression
|Step|Actual evidence|Verdict|
|---|---|---|
|P5-01|11 material groups / 12 source integrity series; source-time-rights separately tracked|CORPUS_REGISTERED, training admission conditional|
|P5-02|64D/128D Transformer synthetic input/attention experiments|SYNTHETIC TECH PASS ≠ real science|
|P5-03 G1–G2|T0 raster 431×402×13, 163898 all-band-valid 10m cells; G2 5 actual T0 models / 800 updates|Actual T0 training works, learned scientific value unproved|
|P5-03 G3|3 variants ×4 regions = 12 real models / 1920 updates; mean masked MSE local .400296332, +mid .400293413, +wide .400374139|No meaningful context gain; 0/12 beat visible-mean nonlearning baseline|
|P5-04 G1|Three-group nature→composite→text 64D technical forward/backward, 32 real T0 samples and *synthetic* composite/text branches, 19/19 QA|Input mechanism tech pass; 0 new optimizer updates|
|P5-04 G2–G3|Drive original spectral report + GEE migration logs + original GEE JS; identified 10 observed spectral bands vs 3 PC derived; building/parcel genealogy|Source lineages verified, real use still conditional|
|P5-04 G4|User-executed Mac 24/24 original-manifest file size/SHA, 0 missing/mismatch, 2027-01-01T13:02:16.913142Z|Mac archival fidelity PASS|
|P5-04 G5|User-executed Mac 6/6 raster fully valid, 92 bands, 12/12 vector SHA + 12/12 vector schema read pyarrow, problems=[], 2027-01-01T13:16:28.997532Z|Complete technical input schema PASS, science rights not adjudicated|
|P5-04 G6|Real multimodal input scientific/rights/epoch admission and staged vs simultaneous experimental design|NEXT, no actual 3-group training yet|

## 2. Existing sources and assigned roles
- **Natural** T0 Physical13 (real original and duplicate Phase2 export; byte SHA differ, *pixel-wise equality not independently checked*), plus C11 Spectral2017 13-band raster of which B2/B3/B4/B5/B6/B7/B8/B8A/B11/B12 are ten observation features and PC1/2/3 are derived excluded training add-ons; original instrument resolution 4×10m and 6×20m, 2017 L1C/TOA.
- **Composite** existing Morphology24 = built/parcel 50m/150m derived indicators, 2015 buildings/PLATEAU and 2021+ parcels have version/date/rights questions. Existing H27 land-use classification, AE/Global GeoFM, KC ontology/labels and AE-selected 68,613-row C12 CSV **strictly EVAL_ONLY / no training**.
- **Text** historic survey points 1748 TXT, XLS 1661 (2006-06-30 assigned, observation time unknown); 2015 Y06 2 events / 12 statements have region/route support not 10m point truth. Rights, publication times and support remain HOLD.

## 3. Phase5 real T0 negative results preserved
- Exactly 17 actual T0-only models, 2720 optimizer updates (G2 5+G3 12). None beat within-run visible mean nonlearning baseline. Trivial smoothness shortcut makes masked reconstruction a limited objective; source/mask differences prevent pooling numeric G2 and G3 loss. Single random seed, short 160 updates/model and observed-within-holdout patches do not establish blind transfer. No 64D regional landscape classification or interpretation scientifically accepted.
- G2/G3 private model checkpoints were made only in temporary runtime and have **no verified durable restricted archival location**.
- All prior G1–G5 PDF/HTML/ZIP were uploaded to Drive; remote raw-byte SHA readback is still separate HOLD. Master Catalog ASSET/LOCATION/AUDIT reflects completed technical runs, no independent asynchronous Agent startup.

## 4. G6 source-specific admission and decision boundary
|Stage|Proposed real sources|Technical read|Science/rights and temporal admission|Next action|
|---|---|---|---|---|
|Nature|Physical13 plus raw S2 reflectance 10 (without PCA3)|G4 and G5 Mac pass|**CONDITIONAL**: GSI DEM true ground epoch UNKNOWN; S2 2017≠2015, L1C/TOA, 20m native support, source rights|Source-per-band inclusion rules; optionally restrict an explicitly 2017 reference instead of quietly treating as 2015 truth|
|Composite|Physical building/parcel observations, Morphology24 candidates|G4/G5 archive and schema pass|**HOLD**: mixed source years + original property/rights/feature lineage unresolved; exclude H27 land-use category labels and AE-filtered tables|Inspect original field dictionary and lineage, select source-safe physical attributes; retain native source dates|
|Text|Historic private survey + Y06 regional/route documents|Source indexed / prior intake technical pass|**HOLD**: private rights, observation and publication date uncertainties, imprecise spatial support|Prepare regional/point/support tokens with missingness and uncertainty; actual loading only after source approval|

**Authorized non-destructive G6 work:** source selection/admissibility matrix, code contract and fixed spatial fold/seed/time+support metadata, offline tests without reading held sources. **STOP for director** before formally admitting or running restricted source 3-stage actual scientific training. Treat learning order (nature→composite→text) as curriculum design, not causal determination. Compare one sequential and one simultaneous scheme rather than all permutations. Evaluate cross-group structure, local heterogeneity, stability and substantial effect alongside error. Do not assume tiny MSE advantage establishes science.

## 5. Artifacts
- [Illustrated 1-page PDF](https://drive.google.com/file/d/1gpJ_v_HJkgD4Do2nEAlm7TfpsQeWiKKS/view)
- [Self-contained illustrated HTML](https://drive.google.com/file/d/1cstDwUlOu8AHhKxfO73r7Xbr94XWelgq/view)
- [MD, 9-stage matrix CSV, figure PNG, SHA and report ZIP](https://drive.google.com/file/d/1hvhVRSs_2CttcTmDa-aSLgyh1cNaccSu/view)
- ZIP local SHA256 d849b212cc5f681a5c12def5a4e5b5fc4da4919de8c9f2dad0e465ed1cba060c; CRC pass. Upload accepted; remote SHA HOLD. No private source or checkpoint re-distributed.

**Gate result** P5-04 **G1–G5 technical Closeout PASS**, G6 **source-scientific/rights decision open**. This inventory is a handoff, not confirmation of independent Agent execution or training.
