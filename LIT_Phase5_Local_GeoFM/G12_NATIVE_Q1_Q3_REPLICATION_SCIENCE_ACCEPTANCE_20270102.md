# G12 Q1–Q3 fixed-protocol real Mac MPS replication — research result
Date 2027-01-02; source run G12_20270102_113825_748f0c01; this record is based on the research director's submitted printout of restricted/G12_NATIVE_AGGREGATES/G12_REPLICATION_SUMMARY.json, not independently fetched private contents.

## Actual Mac execution verified via submitted terminal outputs
Q1, Q2, Q3 each PASS_EXECUTED 180 new native MPS real updates; total **540** real optimizer updates (9 trained models). Score routine returned `scored completed frozen folds ['Q1','Q2','Q3']`. Q0 previous exploration not counted.
Native aggregation `status=FROZEN_PROTOCOL_CROSS_FOLD_REPLICATION`, completed folds Q1/Q2/Q3, new_updates=540. Original pre-registration SHA256 `4793660b80dfaf2c10e790530b444ff2035f2ea0ac1940d345864ba1e17c755f`, fixed before input preparation, matches G12 archived prior report.

## Exact relative improvements versus train-only band mean in GEO (S2 neighbors hidden, terrain/object context retained)
|Fold|Natural raw|Natural scaled|2grp simultaneous raw|2grp simultaneous scaled|2grp staged raw|2grp staged scaled|
|---|---:|---:|---:|---:|---:|---:|
|Q1|+5.67%|+8.76%|+9.53%|+10.33%|+10.27%|+10.41%|
|Q2|-13.97%|-6.39%|+10.57%|+8.41%|+10.60%|+9.02%|
|Q3|+7.69%|+8.59%|+20.28%|+15.50%|+20.13%|+15.27%|

Strict predeclared criteria: >=1% dual raw and train-scaled improvement on >=2/3 folds, all 3 fold evaluable, and no fold >5% worse on either scale. `NATURAL_ONLY` 2 dual folds but **NOT_MET** because Q2 deteriorated beyond 5%. `TWO_GROUP_SIMULTANEOUS` 3/3 and **PASS_THRESHOLD**; `TWO_GROUP_STAGED` 3/3 and **PASS_THRESHOLD**.

Paired composite effect: simultaneous versus natural, and staged versus natural, both PASS_THRESHOLD and 3/3 meaningful dual gain. Staged versus simultaneous: 0/3 meaningful gain, **NOT_MET**. No claim of staged superiority. Particularly Q2 signals material added value from the composite geometry/group.

**Important caveat stronger k=8 same-information geographic lookup:** from director output, Q2 GEO raw/scaled lookup relative gain simultaneous -2.60%/-1.86%, staged -2.57%/-1.18%. Thus paired models do **not** beat k8 in Q2; check all-fold k8 score before claiming robust learned superiority over more relevant baselines.

## Scientific interpretation, boundaries and follow-up
- This is an important reproducibility result under fixed existing Q1–Q3 geographic folds, not a pristine external-region test. G10/G11's Q0 selected the input-mask schedule, so Q0 excluded from replication.
- 1 seed, Q1–Q3 training domains overlap, small 64D two-layer Transformer; geometric input support and 2015/2017/2021 source time differences retained. Improvements in 2017 S2 target regression do not prove independent meaningful landscape classification, geographic semantic understanding, or 64D representation richness. G11's effective rank was low.
- Next scientific priority: inspect G12 per-band raw/scaled errors, actual held-out64D effective ranks, Q1–Q3 spatial structure, matched object ablations and same-information k8; compare natural-only versus composite in each fold with identical eligibility, no additional training until readback and interpretation. Do not repeatedly run C11/C12 and G4/G5 source integrity tests.
- Keep old raw private coordinates/checkpoints in Mac restricted; GitHub/Drive only source-safe aggregates, plots, technical report, SHA and catalog. This record does not claim direct independent SHA for private G12 run.
**Verdict: FIXED_CROSS_FOLD_COMPOSITE_OVER_MEAN_REPLICATED; NATURAL_NOT_MET; STAGED_SUPERIORITY_NOT_MET; K8_SUPERIORITY_NOT_ESTABLISHED; INDEPENDENT_LANDSCAPE_REPRESENTATION_NOT_ESTABLISHED.**
