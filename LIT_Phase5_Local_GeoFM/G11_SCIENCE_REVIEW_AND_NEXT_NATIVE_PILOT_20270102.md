# G11｜既存モデルの科学的再評価と次期MPSパイロット判断
Date: 2027-01-02. G11 run `G11_20270102_111318_41519833`, fixed commit `db0c08c057256c6da5e445598be30430b706ee60`.

## Evidence readback
- [Real G11 report](https://github.com/wyan60/LIT/blob/db0c08c057256c6da5e445598be30430b706ee60/LIT_Phase5_Local_GeoFM/G11_20270102_111318_41519833/G11_REPORT_JA.md)
- [Three-context metrics](https://github.com/wyan60/LIT/blob/db0c08c057256c6da5e445598be30430b706ee60/LIT_Phase5_Local_GeoFM/G11_20270102_111318_41519833/G11_THREE_CONTEXT_METRICS.csv)
- [Latent diagnostics](https://github.com/wyan60/LIT/blob/db0c08c057256c6da5e445598be30430b706ee60/LIT_Phase5_Local_GeoFM/G11_20270102_111318_41519833/G11_LATENT_DIAGNOSTICS.json)
- [Prospective contract](https://github.com/wyan60/LIT/blob/db0c08c057256c6da5e445598be30430b706ee60/LIT_Phase5_Local_GeoFM/G11_20270102_111318_41519833/G11_NEXT_EXPERIMENT_PROTOCOL.json), plus actual `train_g11_next.py` and `run_g11_next_native.sh` source readback.

## Scientific adjudication
G11 successfully reloaded three G10 Q0 models (180 prior real optimizer updates), performed new CPU evaluation under three controlled masked-input contexts with 38 checks, **0 new optimizer updates**. Same 86 held-out target observations, 10 observed 2017 S2 bands.

Geo-only condition (neighbor S2 withheld; terrain and object tokens retained) raw MSE: natural .00096009, simultaneous .00056087, staged .00055459; training mean .00062978. Simultaneous and staged show raw-MSE reduction about 10.94% and 11.94% relative to train mean. **But train-standardized MSE fails to improve over mean**: simultaneous .731990, staged .696406, mean .694487. A geography lookup control: .000676526 raw MSE / .793243 scaled MSE, weaker than the two-group Transformer. These metrics are descriptive one-fold, one-seed pilot, not scientific accuracy/generalization proof.

Visible raw MSE staged .000466412 vs simultaneous .000467829; scaled MSE staged .570888 vs simultaneous .567450—opposite rankings. B5 relative standardization weighting exceeds B8 by 5.74x, confirming variable weighting matters. Do not declare staged better.
Spatial near/far latent cosine evidence is not an independent validation and 64D effective-rank remains low (~1.42–2.43 with geo-only) thus landscape representation richness is NOT established. Distinguish geometric proximity correlation from meaning.
All-input-mask condition returns constant query-based embedding, a **no-context control**, not a realistic unknown-region transfer test. G10 model was not trained with geo-only masks, so this posthoc condition has train/evaluation mask-shift.

## Prioritized next action
**G11-NEXT_v0.1** prospective masked-modality curriculum pilot is justified as a new task to align training conditions and evaluation: available script `run_g11_next_native.sh`, `train_g11_next.py` tested in `--check` mode only. 3 new models, each 60 real MPS optimizer updates planned, synthetic? NO: uses same G10 real 431 prepared inputs / Q0, writes new restricted checkpoints and data. Explicit mask mix in each batch: visible8 / geo-only6 / no-context2; one arm natural, two arm simultaneous, two arm staged. Same seed 42, Q0 and input source. This is an **exploratory diagnostic on Q0 only**: the mask schedule was designed after seeing Q0 G11 results, so no confirmatory success claim may be made on the same Q0. A separate blocked geography / predeclared new fold is necessary for confirmatory test.
Run only from normal user Mac terminal where MPS operates; Codex restricted subprocess can hit sysctl EPERM. Shell default invokes --check, `--run` executes actual pilot. Do not overwrite original G10/G11 frozen records, private data, source. No user re-approval needed under director's G10 inclusive research permission. No S2 PC1–3, AE/Global GeoFM, H27 LU teachers, KC.
After pilot, read real manifests and report source-safe natural/geo-only/visible baseline and per-band raw/scaled results, source-mask, performance and latent rank, actual time and checkpoints SHA. Log even negative findings; don't repeat C11/C12/G4-G10 source integrity audits.
**At present no G11-NEXT real run has been executed in this chat.**
