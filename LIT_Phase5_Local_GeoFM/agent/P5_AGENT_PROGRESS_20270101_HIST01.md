# P5-01 Agent 差分実行記録 — 2027-01-01 HIST01
Run ID: P5-01-RUN-20270101-HIST01
Status: G1 primary historical PDF text RETRIEVED; G2 10 historical claims INITIAL_SCREEN; G3 text provenance seed EXTENDED; scientific TRAIN 0
## Preflight
Master Catalog README/POLICY, agent runbook, C1-v0.2, prior 10 text docs and 7 claim candidate records, 18 material candidates, preceding progress and Issue #77 + latest comment read.
## New executed source audit
Google Drive original PDF identities were found by targeted search and verified from metadata:
- EcoGIS REVIEW 2005 primary PDF; 11,309,664 bytes, provider SHA256 b68f11786c2b244998f95c37210af3fe2f233c2c61d9c036127177125affdf52; text read; 2006 January publication vs 2005 research, distinct from missing 2006 master's thesis.
- EcoGIS REVIEW 2008 primary PDF; 21,719,628 bytes, provider SHA256 cfad805ec6447edbf27c000d30e0bdde8d9ef10c6aab83e65bc112f748a17165; text read; 2008 July publication.
- B05 closeout derived HTML and B01 Y06 derived HTML read and provider SHA metadata checked; no re-publication of restricted original material.
SHA above is Google provider metadata matching historic registration, not a new independent hash of downloaded original byte arrays.
## New artifacts (GitHub readback PASS)
- P5-01_HISTORICAL_SOURCE_ACCESS_v0.1.csv: original PDF 2 + derived HTML 2, with source date, provenance and preservation scope.
- P5-01_HISTORICAL_CLAIMS_SCREENED_v0.1.csv: HC01–HC10, individual predicate/valid time/evidence type, seven screening grades, role and limitation.
- P5-01_HISTORICAL_REVIEW_v0.1.md: full reasoned screening decision.
- P5-01_HISTORICAL_REVIEW_v0.1.html: image-independent self-contained inline SVG, HTML structural readback.
- figures/P5-01_HISTORICAL_REVIEW_FLOW_v0.1.svg: standalone editable diagram original.
## Decision and limits
All 10 HC items are historical-context/observational/methodological candidates, none accepted as 2015 state or training source. HC04 HC05 HC08 causal interpretation HOLD, HC10 proposal vs observation split; 1954–2000 land use cannot be relabeled as 2015 outcome. Y06 2006 observations postdate park opening 2001. Later Y06 activity (2025/2026) excluded from 2015 learning. 2017 NDVI possible temporally under v0.2 but existing AE classification/supervision remains EXCLUDE_TRAIN. Phase3/4 freeze unaffected; no learning, GIS rerun, source re-publication or permissions changed.
## Verification
New five artifact file contents fetched from GitHub after write; Git blob SHA observed. HTML includes inline SVG and has no external image requirement; real Mac/browser GUI not tested. Drive formal archive of new P5 files not done; preservation full-gate HOLD.
## Next run
1. Exact article page/span verification for HC01–HC10 and original geography scope (not auto full-text copy). 2. Source statement split distinguishing direct observation, interview, proposed policy; neutral geography IDs and 2015 historical validity. 3. Targeted source retrieval (not broad new collection) for Y06 2008 preservation plan; 2015-time evidence only. 4. Publish separate version and update Issue #77. Preserve rights and stop at scientific acceptance gate.
