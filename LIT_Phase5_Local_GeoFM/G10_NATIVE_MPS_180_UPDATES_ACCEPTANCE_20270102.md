# G10 Mac通常ターミナル・64D実学習180更新 実行記録

Date 2027-01-02; initial research run `G10_20270102_095657_2c1bd9eb`, native job `native_20270102_110202_c43c686d`.

## Research director terminal evidence

Preflight stdout:
```
{"check": "PASS_INPUT_READBACK_NO_TORCH", "samples": 431, "device_not_started": true}
```

Native MPS stdout:
```
RUN_STARTED native_20270102_110202_c43c686d mps
G10_1_NATURAL completed 60 updates; details private
G10_2_SIMULTANEOUS_TWO_GROUPS completed 60 updates; details private
G10_4_STAGED_TWO_GROUPS completed 60 updates; details private
```

**Status: USER_SUBMITTED_MAC_NATIVE_MPS_REAL_TRAINING_COMPLETED_3_ARMS_180_UPDATES**. These lines establish three completed model training arms on actual prepared G10 source tensors, not numeric scientific improvement. The individual `MANIFEST.json`, per-arm `*_metrics.json` and loss files/checkpoint SHAs are **still in Mac restricted** and are not available to this session. Do not claim baseline-beating, holdout accuracy, model stability or successful geographically meaningful embeddings until true metrics are read. G10 text three-group remains NOT_RUN due 0 eligible held-out text anchors. The experiment uses one Q0 fold with 345 training and 86 held-out samples and G10's precomputed S2 target/baselines. Evaluation of visible vs blind has different information availability.

Next: read only SAFE summary fields from restricted native `MANIFEST.json` for status, paired comparisons, visible/blind model-vs-baseline error, fold counts, run timing and checkpoint SHA; do not export private polygons/raw text/coordinates/model weights. Compare all three arms and diagnose model performance/possible context masking and test before scaling. Preserve G10 original code and user-supplied console evidence. Archive a new evaluation report after actual metrics receipt.
