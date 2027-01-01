# P5-02 Mac MPS First Smoke — synthetic-only trial v0.1

Date: 2027-01-01
Status: CHATGPT_CPU_PREFLIGHT_PASS / MAC_MPS_NOT_YET_RUN / GATE_B_HOLD

## Research lead instruction
「了解、まず試しましょう。」 Initial small Mac-side MPS experiment is authorized as **non-training synthetic inference smoke**. No real LIT dataset, model fitting, optimizer updates or checkpoints are authorized.

## Delivered reproducible Mac trial
- Package: `P5-02_Mac_MPS_FirstSmoke_v0.1.zip` (created as an attached artifact in the ChatGPT conversation). Standalone `p5_02_mps_smoke.py`, `README_MAC.md`, and CPU-only preflight JSON.
- Archive SHA256: `62b26dea4abbcbd50138a7ec930e8fffaa1ee85a269375538e904aa36ad44cc9`.
- Script SHA256: `8da9d0dbd31cb88a80361b8f57acc10128733ed60dc46d65d396ab074f48c15a`.
- Script uses randomly initialized local spatial Transformer + independent local text Transformer, non-cyclic shifted windows, interior/edge missing-cell mask and 4x pooled context. This remains **a computational skeleton**, not final scientific hierarchical architecture A, not trained.
- Default Mac command after extracting archive and entering its directory:
```bash
conda activate lit
python -c "import torch; print(torch.__version__); print('MPS:',torch.backends.mps.is_available())"
python p5_02_mps_smoke.py --device mps --size 64 --window 8 --dims 64 128 --warmup 1 --repeats 2 --output p5_02_mps_smoke_result.json
```
MPS requested explicitly: do not silently fall back to CPU. Unavailable MPS or missing torch -> report prerequisite issue, do not make unapproved environment changes.

## Actually verified here (ChatGPT CPU)
- PyTorch `2.10.0+cpu`, Python 3.13.5, device CPU.
- `py_compile` PASS.
- Synthetic 64x64 terrain cells, 13 bands, window 8, 2 alternating-window Transformer layers + separate local text tower.
- 64D output: `[1,64,64,64]`, PASS finite and missing-mask-zero.
- 128D output: `[1,64,64,128]`, PASS finite and missing-mask-zero.
- Warmup 1, repeat 2. Median CPU inference reported 25.1ms for 64D and 30.4ms for 128D **for this environment only**; never present as Mac performance.
- Not all adjacency-boundary invariance conditions mathematically proven by shape smoke. MPS memory snapshots in script (current/driver allocated), **not training peak**. Real 173,262-cell region, memory/backprop feasibility and scientific semantics remain untested.

## Expected Mac result
`p5_02_mps_smoke_result.json` produced in user's chosen working folder, with device, torch/Python versions, timings and MPS current/driver memory snapshots if available. The user needs to run the command on their own Mac; ChatGPT has **not** run on the Mac and cannot mark MPS PASS until result is supplied.

## Gate boundary
Real source data loading, learned embedding generation, optimizer, model weights, class discovery, Mac GPU training benchmark = NOT_RUN. Gate B scientific training approval remains separate. Frozen Phase3/4 and existing DEM5A/Physical13 unchanged. This is purely a functional GPU compatibility smoke.
