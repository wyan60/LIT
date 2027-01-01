# P5-02 Mac MPS compatibility patch v0.2 — Nested Tensor fast-path
Date: 2027-01-01
Evidence: user MacBookPro14, Miniforge env `lit_p5_mps`, PyTorch `2.16.0`, MPS True.
Issue: https://github.com/wyan60/LIT/issues/78

## Actual failure
Mac's MPS available, spatial Transformer executed until the local **Text Encoder** call, where `torch.nn.TransformerEncoder` attempted `aten::_nested_tensor_from_mask_left_aligned` (unsupported on MPS). Thus this is **not an environment activation failure or lack of MPS**.

## Patch
In `p5_02_mps_smoke.py`, LocalTextEncoder.__init__, change:

```python
self.encoder = nn.TransformerEncoder(
    nn.TransformerEncoderLayer(dim, 4, dim*4, dropout=0.0, batch_first=True),
    num_layers=2,
    enable_nested_tensor=False)
```

This explicitly disables nested-tensor fast path while retaining masked attention, the Transformer structure and MPS backend. Do **not** rely on `PYTORCH_ENABLE_MPS_FALLBACK=1` for this initial MPS benchmark because that would silently execute unsupported operator on CPU and confound the measured time.

## Acceptance and verification
- User's first Mac run: `MPS: True`, inference halted in local Text Encoder. **Mac MPS trial FAILED_COMPATIBILITY_V0.1**.
- Corrected script `v0.2` has full independent CPU smoke checks for 64D and 128D, shape [1,32,32,64] / [1,32,32,128], finite and masked cells PASS in ChatGPT CPU. It has not yet run on this user's Mac.
- User Mac next run: `conda activate /Users/w.yan16/miniforge3/envs/lit_p5_mps`, then `python p5_02_mps_smoke.py --device mps --size 64 --window 8 --dims 64 128`.
- NumPy import warning is a separate optional dependency warning and was **not** the cause of the Nested Tensor crash. The script does not use NumPy as a direct dependency.
- No training, real regional data or checkpoint is involved. Gate B remains HOLD, and frozen Phase3/4 assets unchanged.
