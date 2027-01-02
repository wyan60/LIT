"""Prospective, versioned G11 group-dropout pilot. G11 evaluation never calls train()."""
import argparse
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import os
import platform
import sys
import time
import uuid

import numpy as np

from evaluate_g11 import VISIBLE,GEO,BLIND,metric,nearest,require,slots


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def read_inputs(g10):
    base=g10/"restricted"
    bind=json.loads((base/"prepared_binding.json").read_text())
    p=base/"pilot_ready.npz"
    require(not p.is_symlink() and p.stat().st_mode & 0o077==0 and sha(p)==bind["sha256"],"Prepared G10 input changed")
    with np.load(p,allow_pickle=False) as d:
        data={k:d[k] for k in d.files}
    require(data["x"].shape==(431,13,36) and data["y"].shape==(431,10) and int(data["phase"].sum())==86,
            "Unexpected pilot schema")
    require(np.isfinite(data["x"]).all() and np.isfinite(data["y"]).all() and (data["yscale"]>0).all(),
            "Invalid prepared data")
    require(not data["use"][:,11:].any(),"Text excluded from this version")
    return data,bind


def mask_for_batch(use,group_count,categories):
    active=slots(use,"natural" if group_count==1 else "simultaneous",VISIBLE)
    active[categories==1,1:5]=False
    active[categories==2]=False
    return active


def time_jst():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def run(root,g10,a,binding):
    import torch
    from model_g11 import Encoder
    require(platform.machine()=="arm64" and torch.backends.mps.is_available(),"Normal arm64 Mac MPS required")
    torch.set_num_threads(2)
    if hasattr(torch.backends,"mha") and hasattr(torch.backends.mha,"set_fastpath_enabled"):
        torch.backends.mha.set_fastpath_enabled(False)
    private=root/"restricted"
    require(private.stat().st_mode&0o077==0,"private run directory must be owner-only")
    job=private/("next_geo_v01_"+datetime.now().strftime("%Y%m%d_%H%M%S")+"_"+uuid.uuid4().hex[:8])
    job.mkdir(mode=0o700)
    record=dict(status="RUN_STARTED",start_jst=time_jst(),scope="FUTURE_G11_NEXT_V01",device="mps",pytorch=torch.__version__,
         original_input_binding=binding,seed=42,arm_updates={},cpu_fallback="DISABLED",
         code_sha256={p.name:sha(p) for p in sorted(Path(__file__).parent.glob("*g11*.py"))})
    p=job/"MANIFEST.json"
    def state():
        tmp=p.with_suffix(".tmp")
        tmp.write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
        tmp.replace(p)
    state()
    try:
        part=a["phase"]
        train=np.flatnonzero(~part);evaluation=np.flatnonzero(part)
        rng=np.random.default_rng(42)
        sample=train[rng.integers(0,len(train),size=(60,16))]
        masks=np.stack([rng.permutation([0]*8+[1]*6+[2]*2) for _ in range(60)])
        record["sampler_and_mask_sha"]=hashlib.sha256(sample.tobytes()+masks.tobytes()).hexdigest()
        def tensor(data,dtype):
            return torch.tensor(data.tolist(),dtype=dtype,device="mps")
        types=tensor(a["types"],torch.long)
        tgt=tensor((a["y"]-a["ymean"])/a["yscale"],torch.float32)
        raw=a["y"].astype(np.float64)
        def data_batch(ids,use):
            return tensor(np.where(use[...,None],a["x"][ids],0),torch.float32),tensor(use,torch.bool)
        init_pin=None
        for name,staged,full in (("NATURAL_ONLY",False,1),("TWO_GROUP_SIMULTANEOUS",False,2),("TWO_GROUP_STAGED",True,2)):
            torch.manual_seed(42)
            net=Encoder()
            init=hashlib.sha256(b"".join(np.asarray(p.detach().reshape(-1).tolist(),dtype="<f4").tobytes() for p in net.parameters())).hexdigest()
            init_pin=init_pin or init
            require(init==init_pin,"initialization parity mismatch")
            net=net.to("mps")
            opt=torch.optim.AdamW(net.parameters(),lr=.001)
            info=dict(updates=0,status="RUNNING",initial_sha256=init,device="mps")
            record["arm_updates"][name]=info
            state()
            timer=time.monotonic();max_driver=0
            with (job/(name+"_loss.csv")).open("x",newline="") as f:
                w=csv.DictWriter(f,fieldnames=["step","groups","visible","geo_only","query_only","loss"],lineterminator="\n")
                w.writeheader()
                for step,ids in enumerate(sample):
                    groups=1 if staged and step<30 else full
                    x,m=data_batch(ids,mask_for_batch(a["use"][ids],groups,masks[step]))
                    opt.zero_grad(set_to_none=True)
                    pred,_=net(x,types,m)
                    loss=(pred-tgt[ids.tolist()]).square().mean()
                    require(torch.isfinite(loss).item(),"nonfinite future training loss")
                    loss.backward()
                    require(all(p.grad is None or torch.isfinite(p.grad).all().item() for p in net.parameters()),"nonfinite gradient")
                    opt.step()
                    torch.mps.synchronize()
                    max_driver=max(max_driver,int(torch.mps.driver_allocated_memory()))
                    info["updates"]+=1
                    w.writerow(dict(step=step+1,groups=groups,visible=8,geo_only=6,query_only=2,loss=float(loss.item())))
                    f.flush()
                    state()
            net.eval()
            metrics={}
            with torch.inference_mode():
                for mode,c in ((VISIBLE,0),(GEO,1),(BLIND,2)):
                    values=[]
                    for start in range(0,len(evaluation),16):
                        ids=evaluation[start:start+16]
                        x,available=data_batch(ids,mask_for_batch(a["use"][ids],full,np.full(len(ids),c)))
                        yhat,_=net(x,types,available)
                        values.extend(yhat.detach().cpu().tolist())
                    yhat=np.asarray(values)*a["yscale"]+a["ymean"]
                    base=a["visible_baseline"][part] if mode==VISIBLE else a["blind_baseline"][part]
                    results=dict(model=metric(yhat,raw[part],a["yscale"]),mean_reference=metric(base,raw[part],a["yscale"]))
                    if mode==GEO:
                        lookup=nearest(a["x"],a["use"],raw,part,"natural" if full==1 else "simultaneous")
                        results["geo_k8_lookup"]=metric(lookup,raw[part],a["yscale"])
                    metrics[mode]=results
            weights=job/(name+".pt")
            with weights.open("xb") as f:
                torch.save({"model_state":net.state_dict(),"version":"G11_NEXT_v0.1","groups":full},f)
            info.update(status="PASS_EXECUTED",metrics=metrics,checkpoint_sha256=sha(weights),
                        elapsed_seconds=round(time.monotonic()-timer,4),sampled_mps_driver_peak_bytes=max_driver)
            state()
        record["status"]="PASS_EXECUTED"
        return 0
    except Exception as err:
        record["status"]="FAILED"
        record["error_type"]=type(err).__name__
        raise
    finally:
        record["end_jst"]=time_jst()
        state()


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,required=True)
    p.add_argument("--g10",type=Path,required=True)
    p.add_argument("--run",action="store_true")
    a=p.parse_args()
    os.umask(0o077)
    data,binding=read_inputs(a.g10)
    if not a.run:
        modes=np.array([0]*8+[1]*6+[2]*2)
        original=np.ones((16,13),dtype=bool)
        mask=mask_for_batch(original,2,modes)
        require(mask[:8,1:5].all() and mask[8:14,0].all() and mask[8:14,5:11].all()
                and not mask[8:14,1:5].any() and not mask[14:].any() and not mask[:,11:].any(),"Schedule test failed")
        print(json.dumps({"status":"CHECK_PASS_NO_TORCH_NO_TRAINING","sample_counts":[345,86],"mask_counts":[8,6,2]}))
        raise SystemExit(0)
    require(not os.environ.get("CODEX_SANDBOX"),"Use authorized normal Mac Terminal for future MPS job")
    raise SystemExit(run(a.root,a.g10,data,binding))
