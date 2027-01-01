# LIT Phase5 G9 | MPS実験環境検収と学習採用ゲート（2027-01-02）

## Current evidence / inherited decisions
- MacBookPro14 M5 32GB, normal interactive Terminal `~/miniforge3/envs/lit_p5_mps/bin/python`: PyTorch 2.16.0, `torch.backends.mps.is_built()` and `is_available()` True; 16×16 native MPS matrix forward/backward PASS as research-director terminal evidence. [G8 native record](../G8_NATIVE_TERMINAL_MPS_ACCEPTANCE_20270102.md).
- G8 Codex restricted subprocess got `sysctl hw.optional.floatingpoint` EPERM and Xbyak Error 11: sandbox-specific failure. **Do not modify/reinstall existing Torch / Conda**. Do not run PyTorch inside restricted Codex process for science tests.
- G7 real inputs prepared, not officially approved for new learning. G8 9-source matrix has source-by-source scientific/rights admission 0. G7/G8 technical QA already PASS. Do not repeat earlier G4/G5/G6/G7 audits.
- G7 fixture comparisons did not beat nonlearning baseline. No real multimodal optimizer steps authorized.

## G9-A: native Mac synthetic Transformer MPS smoke (one-time, user normal Terminal)
Runnable source [g9_mps_transformer_smoke.py](g9_mps_transformer_smoke.py); verified Python syntax (not executed on user Mac). It uses ONLY random synthetic tensors and 64D 2-layer / 4-head torch Transformer, 8×12 tokens, three AdamW optimizer steps. It requires no raster, geometry, text or sensitive data.

One-line command, run from normal Mac terminal:
```bash
curl -fL https://raw.githubusercontent.com/wyan60/LIT/main/LIT_Phase5_Local_GeoFM/G9/g9_mps_transformer_smoke.py -o /tmp/lit_g9_mps_smoke.py
~/miniforge3/envs/lit_p5_mps/bin/python /tmp/lit_g9_mps_smoke.py
```
For safer code audit, inspect the GitHub script before executing; contents are pinned by the current GitHub commit. Output in `~/LIT_Phase5_G9_Runs/G9_MPS_SMOKE/G9_MPS_SMOKE_RESULT.json` and SHA-256 file. Do not report MPS 64D pass until stdout from real Mac process is available. A smoke pass means GPU memory/forward/backward/optimizer at this tiny size only, not 3-stage scientific success.

## G9-B: Codex Agent task after G9-A
1. Read the actual G9 Mac output, environment and run manifest. If no real MPS output, mark `G9_MPS_NOT_RUN`, not PASS. Don't run the same test in Codex sandbox.
2. Read G8 `SOURCE_ADMISSION_MATRIX.csv` and exact original references, C11/C12 reuse. Convert 9-source matrix into minimal decision pack with separated `SOURCE_AND_PROVENANCE`, `RIGHTS_FOR_LOCAL_TRAINING`, `SCIENTIFIC_INPUT_FITNESS`, `TEXT_ENCODER`, `SPATIAL_HOLDOUT_SUPPORT`, `RESTRICTED_CHECKPOINT_DESTINATION`, `PUBLIC_RELEASE` columns. Existing source-level decisions inherited, no invented permissions.
3. Prepare a narrow science gate for 3 arms: T0-only source technical experiment already exists and shouldn't be repeated; 23-field natural candidate+one building group+field shape+support-aware text; staged vs simultaneous on same data/seed/compute and geography if and only if all explicitly authorized. Cross-boundary context and temporal mismatch remain constraints.
4. If any source lacks permission or science approval, no real training; prepare code/simulated contract tests only. Do not re-run synthetic G7 model merely to increase training steps. Isolate missing support / licenses as explicit researcher decisions.
5. Preserve code, runs, SHA, measured metrics, evidence-backed figures, fully illustrated standalone HTML, PDF, Markdown, source-safe ZIP; registered artifacts GitHub / Drive / Master Catalog. Do not upload private original or checkpoints publicly. User approval is required for new scientific adoption, not ordinary technical steps.

## Science acceptance and model constraints
- Independent Local GeoFM 64D; no existing AE/Global GeoFM weights or labels, H27 land-use classes, KC/ontology or posthoc derived AE-selected sample as learning teacher.
- Source epochs: H27 2015, S2 2017, LST2016/17 (100m), Fude2021 (2020 prepared), PLATEAU 2025 edition but native survey unknown, DEM file 2025 but ground observation unknown. Preserve native spatial/time support and missingness; don't equate later source to 2015.
- H27+PLATEAU one building group, 13,313 overlap pairs are provisional, PLATEAU partial only Fujisawa. Height/floors/usage orig source-backed but training decision separate. Parcels geometry only. Text broad regional/route support not forced onto 10m cell.
- New source-specific training/rights approval is not implied by technical G4-G8 PASS. `GATE_D_HOLD` until written evidence.

## Status at issuance
G9 runbook and code are created and GitHub-archived. Mac real Transformer smoke: **NOT RUN**. G9 Agent: **NOT STARTED**. Scientific source approval: **HOLD**. Existing 16×16 native MPS smoke: PASS.
