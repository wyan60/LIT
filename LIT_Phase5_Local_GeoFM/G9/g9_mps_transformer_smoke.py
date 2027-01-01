#!/usr/bin/env python3
"""G9: synthetic-only Apple MPS Transformer smoke. Never reads LIT data."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import platform
import time

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--output', type=Path, default=Path.home()/'LIT_Phase5_G9_Runs'/'G9_MPS_SMOKE')
    p.add_argument('--steps', type=int, default=3)
    args = p.parse_args()
    if args.steps < 1 or args.steps > 20:
        p.error('steps must be between 1 and 20 for a bounded smoke test')
    import torch
    from torch import nn
    if not torch.backends.mps.is_available():
        raise RuntimeError('MPS unavailable; do not silently fall back to CPU')
    torch.manual_seed(20270102)
    device = torch.device('mps')
    m = nn.Sequential(nn.Linear(4, 64), nn.TransformerEncoder(
        nn.TransformerEncoderLayer(64, 4, 128, dropout=0.0, batch_first=True),
        num_layers=2, enable_nested_tensor=False), nn.Linear(64, 1)).to(device)
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3)
    x = torch.randn(8, 12, 4, device=device)
    target = torch.randn(8, 12, 1, device=device)
    start = time.perf_counter()
    losses = []
    for _ in range(args.steps):
        opt.zero_grad(set_to_none=True)
        out = m(x)
        loss = (out - target).square().mean()
        if not torch.isfinite(loss).item():
            raise RuntimeError('nonfinite loss')
        loss.backward()
        if not all(torch.isfinite(v.grad).all().item() for v in m.parameters() if v.grad is not None):
            raise RuntimeError('nonfinite gradient')
        opt.step()
        losses.append(float(loss.item()))
    torch.mps.synchronize()
    elapsed = time.perf_counter() - start
    data = {
        'run':'G9_SYNTHETIC_MPS_TRANSFORMER_SMOKE',
        'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'status':'MPS_64D_SYNTHETIC_SMOKE_PASS',
        'device':'mps', 'torch':torch.__version__, 'python':platform.python_version(),
        'machine':platform.machine(), 'steps':args.steps,
        'dim':64,'layers':2,'heads':4,'batch':8,'sequence_tokens':12,
        'synthetic_optimizer_updates':args.steps,'real_data_optimizer_updates':0,
        'losses':losses,'elapsed_seconds':round(elapsed,6),
        'limitations':'Synthetic runtime test only. No G7 data or scientific model validation. G8-B source admission HOLD.',
    }
    args.output.mkdir(parents=True,exist_ok=True)
    dest = args.output/'G9_MPS_SMOKE_RESULT.json'
    dest.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (args.output/'G9_MPS_SMOKE_SHA256.txt').write_text(hashlib.sha256(dest.read_bytes()).hexdigest()+'  G9_MPS_SMOKE_RESULT.json\n',encoding='utf-8')
    print(json.dumps(data,ensure_ascii=False,indent=2))
    print('OUTPUT',args.output)

if __name__=='__main__':
    main()
