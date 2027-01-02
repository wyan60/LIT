# G16B small overlapping 10m tile support preflight
Status: CODE_PREPARED / MAC_NOT_EXECUTED (2027-01-02)

The director reports G16 native MPS `PARITY_PASS`. This outcome is only user-terminal evidence until the private `NATIVE_PARITY_RESULT.json` is read by the runner. Do not overwrite G16A's archived `PARITY_HOLD` manifest: append a new, versioned result.

This non-training preflight must be executed in the normal Mac environment:
```bash
"$HOME/miniforge3/envs/lit_p5_mps/bin/python" -B "$HOME/LIT/LIT_Phase5_G16_Runs/G16_20270102_134812_1a1cc9d6/safe/g16b_support_preflight.py"
```

The script needs to be placed into the existing G16 `safe/` directory first. It loads the already bound Q1 G7 source NPZ/parquet, checks the byte hashes against the original G7 manifest, reads the G16 private parity receipt, checks the 10m transform and fold, and locates potential overlapping 8×8 windows offset by four cells. It performs **zero optimizer updates, zero checkpoint inference, zero dense grid output**. Writes a private, no-overwrite `restricted/g16b_support_preflight/RESULT.json`.

The G7 `anchor_context` tables are tied to existing anchors. Their absence at a new 10m center is not proof that no building or parcel exists. Likewise, 20m Sentinel-2 contributor pixel support is not established merely by resampled 10m NPZ availability. Until provenance for both is checked, preflight deliberately returns `SUPPORT_HOLD_NATIVE_20M_PROVENANCE_AND_OBJECT_COVERAGE`, even if candidate tiles exist. Do not convert that HOLD to PASS or perform tiled embeddings by bypassing it.

Next implementation step, conditional on source evidence: create native-resolution contributor and dense center object context adapters (using verified G7 sources), rerun spatial-support QA, then infer with the **unchanged** Q1 two-group simultaneous checkpoint and check matched overlap using the preregistered latent tolerances. Do not redraw 100m anchors as dense 10m embeddings. G14 independent boundary HOLD is preserved.

Public code and this note can be committed. Private G7 original arrays, per-anchor coordinates, model weights and embeddings must remain on Mac. New validation must use a distinct supplement/report, self-contained diagram HTML and PDF with GitHub/Drive/catalog readback rather than overwriting existing G16 results.
