# G10 Q0 180 real optimizer updates — director console metrics and scientific analysis
2027-01-02. Job `native_20270102_110202_c43c686d`; original G10 `G10_20270102_095657_2c1bd9eb`.
**Evidence:** user submitted Terminal excerpt of `restricted/native_.../MANIFEST.json`; raw private manifest/arm files not transferred here. GitHub original G10 `train_g10.py` consulted to inspect evaluation semantics. Do not claim publication or validation of independent Local GeoFM from Q0.

## Exact observed metrics
Q0 train345/holdout86, 64D/2layers/4heads, 60 updates per arm, native Mac MPS, real-data 180 updates, state PASS_EXECUTED.

|arm|seconds|visible raw MSE|visible baseline|blind raw MSE|blind baseline|
|---|---:|---:|---:|---:|---:|
|Natural|3.5042|0.0004969376022927463|0.0006106761866249144|0.000687338353600353|0.0006297774380072951|
|Simultaneous two groups|0.7199|0.0004678285331465304|0.0006106761866249144|0.000657981785479933|0.0006297774380072951|
|Staged two groups|0.7181|0.00046641199151054025|0.0006106761866249144|0.0006601767963729799|0.0006297774380072951|

MSE relative reduction vs relevant baseline: visible natural 18.62%; simultaneous 23.39%; staged 23.62%. Blind increase: natural 9.14%, simultaneous 4.48%, staged 4.83%. Raw visible staged vs simultaneous marginal (MSE diff -0.00000141654), cannot infer meaningful superiority. Paired **fold_scaled_mse** diff returned `staged-minus-simultaneous=+0.0034379959106445312` visible, `+0.0009357333183288574` blind, so *raw-MSE and field-scaled-MSE ranking differ on visible*. No aggregate scientific selection until metric weighting and per-field performance audited.

## Critical blind protocol limitation
Actual frozen G10 trainer code in GitHub defines test blind mode as:
```python
hide=np.ones(len(ids),dtype=bool) if mode=="blind" else None
yhat,z=model(x[ids.tolist()],types,selected_mask(ids,group_count,enc,hide))
```
and `selected_mask` calls `active_slots(...,blind_rows=hide)` which sets **all input tokens for those rows to False**. Hence blind condition has *no usable sample-specific natural/object/context input tokens*, only the learned query token. **This is not a valid test of geographic transfer using independent available context.** Its failure to beat fold-mean is not proof that learned geography cannot generalize. It is a no-context benchmark, not the desired 'blind region with allowed independent predictors'. It should be renamed `NO_CONTEXT_BLIND_CONTROL`, and a source-support-aware blind region protocol should be designed, allowing genuinely known, leakage-free geography in the heldout region while hiding targets.

## Interpretation and next step
1. Technical MPS/3-arm training success PASS.
2. With neighboring observations visible, trained model beats visible mean in Q0; narrow evidence of local source reconstruction, not automatically meaningful landscape embeddings.
3. Contribution of object group **plausible but unproven**: paired comparison is 1 fold, small sample, seed42, 60 steps; require fair ablation where input slots, masks and missingness are compared. Specifically object version is H27+parcel geometrical metadata, not full complex social semantics or actual language.
4. Need per-field MSE and scaled weighting plus training curves from restricted saved files; do not rerun learned models just to retrieve logs.
5. Fix blind generalization evaluation before scaling training: train/test support separation, train-only normalization, allow valid independent features at target heldout locations, block target/interpolated neighbors from crossing supports; keep the all-masked blind arm as diagnostic control.
6. Text had 0 eligible heldout anchors, thus no 3-group comparison. Do not fake by filling text slots with missing.
7. No unverified source training rights or raw private geometry/text/checkpoint uploaded publicly; use source-safe technical summary. No outer release asserted.

**Scientific verdict:** PILOT_LOCAL_VISIBLE_RECONSTRUCTION_POSITIVE; BLIND_EVALUATION_PROTOCOL_INSUFFICIENT; REGIONAL_GENERALIZATION_NOT_ESTABLISHED; NO_PROOF_STAGED_SUPERIOR.
