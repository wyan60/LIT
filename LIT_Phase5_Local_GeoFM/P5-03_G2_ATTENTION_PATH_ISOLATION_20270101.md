# P5-03 G2｜Attention経路と連続地域Holdoutの情報到達性監査

Run ID **P5-03-RUN-20270101-G2ATTN01** · 2027-01-01

## 判定
**TECHNICAL_PATH_REACHABILITY_PASS / ACTUAL_MODEL_FORWARD_NOT_RUN / G2_REAL_TRAINING_HOLD**

- Source: 8,130,922B original Physical13 TIFF, independently SHA256 verified `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`; 431×402×13, EPSG:32654, 10m, 163,898 all-band common valid.
- Compared 3 contiguous holdout layouts (quadrant / 4 vertical bands / 4 horizontal bands) × 4 folds × 4 guard widths (4,8,16,32 cells) × 5 symbolic attention paths (pointwise, local 8x8, shifted 8x8 offset 4, coarse 32x32, global) × 3 depths (2,4,8) = **720 conditions**.
- Pure binary graph reachability test: models whether an evaluation-region signal **could** propagate through unmasked model paths into train-eligible cells. It is **not** a trained Transformer or observed gradient leakage.
- At 32-cell guard and 4 abstract attention layers, local/shifted/coarse32 have zero train reach under this specified windowing; global path can reach 100% of train cells in all 12 region folds. With smaller guards, windows/coarse contexts can transmit across boundaries. Therefore spatial exclusion alone cannot certify independence if global/shared context tokens incorporate held-out features.
- Mechanically verified **11/11 QA assertions**, all 720 result rows saved. Verified with real spatial mask and original source hash. No individual restricted survey content/TIFF values reproduced.
- Key methodological requirement: for any future learning **mask heldout + embargo source IDs from all training attention keys/values, coarse/global summary tokens, preprocessing stats, negative sampling and loss**, independent of physical guard geometry. Architecture-specific, effective RF and actual tensor isolation tests remain pending.
- T0 measurement epoch and license, 2015 original T2 publication-time and geographic coverage, T1 historic scientific admission remain HOLD. No weights, actual model optimization, 64D/128D embeddings, Phase3/4 modification.

## Evidence
- [Illustrated PDF](https://drive.google.com/file/d/1JXb9Dc9lQUm0ggCj2A7xuaYwcLLP5nRv/view)
- [Self-contained HTML with execution figures](https://drive.google.com/file/d/1t8e5RwB_Kt4iU5kgEO2VQLwVu4CihxGp/view)
- [ZIP: complete 720-row CSV, Python test, QA, diagrams, MD, SHA](https://drive.google.com/file/d/1tROKtTSC8zkXGRc_PcbCEjjPeNf88rGp/view)

Local ZIP CRC and members' SHA verified; official Drive upload accepted, remote byte-level SHA re-download not completed.
