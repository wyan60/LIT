# P5-02 文字情報・三方式探索比較実験 設計 v0.1
Date: 2027-01-01
Status: PROTOCOL_DRAFT — no training executed
## Core questions
Q1 Does regional textual information improve/alter learned geographic representations beyond observations/structured geography?
Q2 Is that change beneficial to independently validated 2015 land-use/landscape category discovery, not only post-hoc descriptions?
Q3 How do learned latent/embedding similarity, geographic distance/topology and provenance-bearing logical paths differ in relation discovery and answers?
## Training axis (keep same spatial/temporal split)
T0: no text (physical, environmental, survey-based inputs with provenance).
T1: structured 2015 regional textual facts only (entities/relations, assertion and validity times recorded).
T2: full eligible 2015 regional text and T1 with separate encoder; model origin/pretraining explicitly registered, if pretrained generic LLM used it is not independent from Global knowledge and must be marked as auxiliary. Counterpart local-only text-encoder branch required for strongest independence claim.
T3: no training-text changes, knowledge core used only *after* embedding learning for interpretation. Same 64D/128D for relevant T0-T2; multiple seeds.
No high-resolution satellite images in core. Existing scientific indices such as NDVI are admissible only after date/source and leakage checks. Avoid unverified 2017 values as 2015 truths.
## Retrieval/reasoning axis
R1: embedding retrieval and learned association (model attention patterns alone are not external retrieval).
R2: explicit spatial relations, weighted adjacency/topology, optional Moran's I as a **diagnostic** not a retrieval mechanism.
R3: Knowledge Graph path/constraint/rule retrieval, original assertions and temporal validity, missing evidence and conflict.
R4: hybrid rank/verify, never automatically normalize contradictory outputs.
Factorial design T0-T2 x R1-R3 where meaningful, with R4 as secondary, and T3 for interpretive effect.
## Question benchmark
At least: physical similarity, administrative policy, land-use history, spatial accessibility, same-appearance-different-function, cross-period incompatibility, unknown evidence, incompatible known claims.
Each query: id, query_text, target_predicate, area_id, validity_time, spatial_scale, allowed_sources, heldout_sources, answer_type, gold_evidence and acceptable UNCERTAIN response.
Use independent, withheld, 2015-aligned evidence; avoid using existing AE classes as labels or query answer. Any geographic assertion should be attached to its exact source and time.
## Scores
Clustering agreement/stability with independent evidence; positive and negative relation verification; calibrated abstention; temporal/spatial constraint violations; provenance precision/recall; valid KG paths; novel discovery verified; false-positive hallucination; cost/latency; sensitivity to modality absence, text volume/location imbalance and intervention on graph/space/attention input.
Classify paired answer relations as AGREE, COMPLEMENT, CONTRADICT, UNKNOWN; first test whether answers address the same predicate/time/scale. If not mark NOT_COMPARABLE rather than conflict.
## Hypotheses
H1 text changes embedding geometry and can improve independent explanatory/functional distinctions.
H2 spatial constraints improve geographically valid retrieval, KG rules improve attributable logical inferences.
H3 combined search can improve verified discovery and uncertainty handling, not guaranteed to dominate individual approaches.
## Conditions
Study design only: original bytes and temporal audit unfinished. No numerical improvements or scientific acceptances asserted.
