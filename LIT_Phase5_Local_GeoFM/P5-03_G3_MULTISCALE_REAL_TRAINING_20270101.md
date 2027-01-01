# P5-03 G3 実地域マルチスケールトークン比較（2027-01-01）

Run ID: P5-03-RUN-20270101-G3MULTISCALE01. **12実モデル/1920 optimizer steps completed; source+leakage+repro QA 14/14 PASS; science improvement NOT demonstrated.**

T0-only Physical13 SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`, 163898 all-13-band valid EPSG32654 10m cells. 4 quadrant contiguous folds +32 cell embargo, 2500 8×8 train/512 held-out region evaluation patches, 25% masked, 160 updates/variant/fold, 64D 2-layer 4-head Transformer Encoder, AdamW, parameter count 73037 fixed, seed 20270101. A/B/C coordinates and boundaries not used to train. 3 variants: LOCAL central 8×8, LOCAL_MID +24×24 outer ring mean token, LOCAL_MID_WIDE +56×56 outer ring mean token excluding central tokens. Same normalization, fold, mask, parameter count.

Results (standardized within-heldout patch masked MSE, lower is better):
|Fold|Local|Local+mid|Local+mid+wide|Untrained visible-patch mean|
|---|---:|---:|---:|---:|
|0|0.094594|0.094479|0.094628|0.083103|
|1|0.241487|0.241495|0.241625|0.227634|
|2|0.635988|0.636115|0.636021|0.546245|
|3|0.629117|0.629085|0.629222|0.603614|

4-fold means 0.400296332 / 0.400293413 / 0.400374139. Difference between local and mid -0.00000292 is negligible; adding wide difference +0.00007781. **0/12 trained models beat the nonlearning visible-cell mean**. Negative result retained. The context rings are 24×24 and 56×56: outer area 560m, NOT arbitrary region-size tokens or fully hierarchical attention. These tests do NOT reject geographical wide context generally. Interpretation compatible with already encoded T0 regional differences, but also model/context design, target shortcut, insufficient training. Cannot distinguish mechanisms on current evidence. Single seed, 160 updates, heldout patches still observe 75% local cells. The G2 original first-training fold uses a different masking sequence: don't pool numeric scores across runs. Private checkpoints are in temporary workspace only, not durably archived, not publicly distributed.

**Deliverables:** [PDF with three real training result figures](https://drive.google.com/file/d/1_M77lH5SQ1peww4efICeqWjpd39wSZcR/view), [Base64 self-contained HTML](https://drive.google.com/file/d/1BefqsW2U2M5a-Hm6O3tSg7NAr3DqgxyA/view), [source-safe reproducible ZIP with full 12-run and 60 training curve logs, code and QA](https://drive.google.com/file/d/1RkfZJvOvbA6B_gHz0vEruLnYnrMk2i4t/view). Local ZIP SHA256 e51c18bc473ccb3aab6d6198ea49f168f96183ad488ab89906a5a87f3615235b; CRC PASS. Drive uploads accepted, remote-byte SHA recheck pending.

**Scientific next step:** freeze these as negative reference experiment, keep simple 64D default, and investigate feature redundancy vs learned utilization in a separate observational embedding analysis. Do not add more context mechanisms absent material evidence.
