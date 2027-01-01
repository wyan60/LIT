# G8-A 通常MacターミナルのMPS実機検証 — 2027-01-02

## User-executed terminal evidence
MacBookPro14, normal interactive terminal, cwd `LIT`, base shell. Explicit Python `~/miniforge3/envs/lit_p5_mps/bin/python`:

```text
sysctl -n hw.optional.floatingpoint
1
Torch: 2.16.0
MPS built: True
MPS available: True
MPS forward/backward: PASS
```

Executed test: `x=torch.randn(16,16,device='mps',requires_grad=True); (x@x).sum().backward()`. **NATIVE_INTERACTIVE_TERMINAL_MPS_SMOKE_PASS**: CPU capability sysctl readable and torch import and MPS forward/backward worked. This is user-supplied console evidence, not independently executed by assistant.

## Contrast to G8 Codex
The prior G8 Codex process's `hw.optional.floatingpoint` query failed with EPERM and its PyTorch 2.16.0 initialization aborted with Xbyak Error(11). Ordinary interactive terminal has success. Thus hypothesis is execution-context-dependent restriction; do NOT diagnose broken PyTorch and do NOT reinstall, modify, or replace `lit_p5_mps`. A 16x16 matrix smoke does not prove sustained Transformer MPS runtime / benchmark.

## Operating decision
Keep Codex for preparation, code/QA, data and archives; run actual MPS computational jobs in unrestricted normal Mac terminal or an appropriately supported normal user process. Distinguish ability to run a script and permission to train from source-science/rights admission; G8-B 9 source group scientific approvals remain 0 and real multimodal optimizer updates remain 0. Reuse G7 source and QA inputs. If desired, a small **synthetic-only 64D MPS transformer forward/backward** from the normal terminal can validate memory/runtime without new source permissions.

Evidence source: latest user terminal transcript in the project conversation. G8 run ID `G8_20270102_080401_1dc1725e` historical diagnosis remains valid **for its sandbox context**; do not overwrite it.
