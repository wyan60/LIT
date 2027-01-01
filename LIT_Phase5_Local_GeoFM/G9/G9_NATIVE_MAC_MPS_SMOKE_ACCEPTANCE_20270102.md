# G9｜通常Macターミナル実機64D Transformer MPS検収
Date 2027-01-02 JST. User-executed run `G9_SYNTHETIC_MPS_TRANSFORMER_SMOKE` UTC `2027-01-01T23:55:43.839933+00:00`.

## User-submitted stdout
```json
{
 "run": "G9_SYNTHETIC_MPS_TRANSFORMER_SMOKE",
 "utc": "2027-01-01T23:55:43.839933+00:00",
 "status": "MPS_64D_SYNTHETIC_SMOKE_PASS",
 "device": "mps", "torch": "2.16.0", "python": "3.11.11", "machine": "arm64",
 "steps": 3, "dim": 64, "layers": 2, "heads": 4,
 "batch": 8, "sequence_tokens": 12,
 "synthetic_optimizer_updates": 3,
 "real_data_optimizer_updates": 0,
 "losses": [1.3154194355010986,1.0958759784698486,1.0651787519454956],
 "elapsed_seconds": 0.815606,
 "limitations": "Synthetic runtime test only. No G7 data or scientific model validation. G8-B source admission HOLD."
}
```
Output path `~/LIT_Phase5_G9_Runs/G9_MPS_SMOKE`; actual local JSON & SHA manifest not separately transferred in this chat.

## Verdict
**USER_SUBMITTED_NATIVE_MAC_MPS_64D_OPTIMIZER_3_STEPS_PASS.** The normal user terminal has a working arm64 torch 2.16.0 MPS runtime even though restricted Codex process errored due to `hw.optional.floatingpoint` EPERM and Xbyak Error(11). Preserve both observations; do not reinstall Torch or re-run redundant runtime probes absent change. The 0.816s tiny smoke is not a scientifically relevant training throughput forecast.

Next: have Codex read this record and G8 9-source admission matrix; no science/rights promotion by technical PASS. Use Codex to prepare source/admission decision dossier and model test plan, and normal Mac terminal to execute eventual approved real MPS experiments. **Real multimodal training remains HOLD with zero actual optimizer updates.**
