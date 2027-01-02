"""Native Mac-only bounded G10 training. All learned artifacts stay under restricted/."""
import argparse
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import os
import platform
import resource
import sys
import time
import uuid

import numpy as np


def now():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def sha_file(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def safe_json(path,data):
    temp=path.with_suffix(".tmp")
    temp.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
    temp.replace(path)


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def read_input(root):
    base=root/"restricted"
    check(base.is_dir() and base.stat().st_mode & 0o077==0,"restricted storage must be owner-only")
    p=base/"pilot_ready.npz"
    binding=json.loads((base/"prepared_binding.json").read_text())
    check(p.is_file() and not p.is_symlink() and p.stat().st_mode&0o077==0,"private prepared input missing or exposed")
    check(sha_file(p)==binding["sha256"],"private input digest changed")
    with np.load(p,allow_pickle=False) as data:
        a={k:data[k] for k in data.files}
    n=len(a["phase"])
    check(a["x"].shape==(n,13,36) and a["y"].shape==(n,10) and a["use"].shape==(n,13)
          and a["blind"].shape==(n,13) and not a["blind"].any(),"private tensor schema does not match contract")
    check((a["phase"].sum()>=16) and ((~a["phase"]).sum()>=16) and a["use"][:,:5].all(),"insufficient eligible matched targets")
    check(np.isfinite(a["x"]).all() and np.isfinite(a["y"]).all() and np.all(a["yscale"]>0),"invalid numeric inputs")
    check(a["types"].tolist()==[0,1,1,1,1,2,2,2,3,3,3,4,4],"unexpected token layout")
    return a,binding


def active_slots(available,groups,encoder="hashed",blind_rows=None):
    mask=available.copy()
    if groups<2:
        mask[:,5:11]=False
    if groups<3:
        mask[:,11:13]=False
    else:
        mask[:,12 if encoder=="hashed" else 11]=False
    if blind_rows is not None:
        mask[blind_rows]=False
    return mask


def stage_count(step,steps,groups,staging):
    return 1+step*groups//steps if staging else groups


def numbers(pred,y,scale):
    err=pred-y
    return {"mse":float((err**2).mean()),"mae":float(np.abs(err).mean()),
            "fold_scaled_mse":float(((err/scale)**2).mean()),
            "field_mse":(err**2).mean(axis=0).tolist(),"field_mae":np.abs(err).mean(axis=0).tolist()}


def latent_diagnostic(z,xy,y):
    z=z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-8)
    iu=np.triu_indices(len(z),1)
    distance=np.sqrt(((xy[iu[0]]-xy[iu[1]])**2).sum(1))*10.
    cos=(z[iu[0]]*z[iu[1]]).sum(1)
    spectral=np.linalg.norm(y[iu[0]]-y[iu[1]],axis=1)
    near=distance<=150; far=distance>=500
    def summary(mask):
        return {"pairs":int(mask.sum()),"mean_cosine":float(cos[mask].mean()) if mask.any() else None,
                "mean_spectral_distance":float(spectral[mask].mean()) if mask.any() else None}
    return {"within_150m":summary(near),"beyond_500m":summary(far),
            "scope":"Exploratory held-out internal pair profile. No scene boundaries or semantic ground truth are asserted."}


def execute(root,args,a,binding):
    import torch
    from torch import nn

    torch.set_num_threads(2)
    if hasattr(torch.backends.mha,"set_fastpath_enabled"):
        torch.backends.mha.set_fastpath_enabled(False)
    device=args.device
    if device=="mps" and (platform.machine()!="arm64" or not torch.backends.mps.is_available()):
        print("MPS_UNAVAILABLE: no model updates; native Mac runtime was checked",file=sys.stderr)
        return 75

    class Encoder(nn.Module):
        def __init__(self):
            super().__init__()
            self.proj=nn.Linear(36,64)
            self.type_embed=nn.Embedding(5,64)
            self.query=nn.Parameter(torch.zeros(1,1,64))
            layer=nn.TransformerEncoderLayer(64,4,128,dropout=0.,batch_first=True)
            self.encoder=nn.TransformerEncoder(layer,2,enable_nested_tensor=False)
            self.output=nn.Linear(64,10)

        def forward(self,x,types,visible):
            z=self.proj(x)+self.type_embed(types)[None]
            z=torch.cat([self.query.expand(x.shape[0],1,64),z],dim=1)
            keep=torch.cat([torch.ones_like(visible[:,:1]),visible],dim=1)
            pooled=self.encoder(z,src_key_padding_mask=~keep)[:,0]
            return self.output(pooled),pooled

    work=root/"restricted"/f"native_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
    work.mkdir(mode=0o700)
    steps=30 if device=="cpu" else 60
    seed=42
    batch=16
    train=np.flatnonzero(~a["phase"]);test=np.flatnonzero(a["phase"])
    rng=np.random.default_rng(seed)
    draw=train[rng.integers(0,len(train),size=(steps,batch))]
    blind_dropout=np.arange(batch)%4==0
    sampler=hashlib.sha256(draw.tobytes()+blind_dropout.tobytes()).hexdigest()
    coverage=[int((a["use"][idx,11]&a["use"][idx,12]).sum()) for idx in (train,test)]
    text_ready=min(coverage)>=4 and binding["text"]=="READY_PRIVATE_AGGREGATE_TEXT"
    record={"state":"RUN_STARTED","native_job_id":work.name,"start_jst":now(),"root_run":root.name,
            "device":device,"torch":torch.__version__,"python":platform.python_version(),"machine":platform.machine(),
            "mps_available":bool(torch.backends.mps.is_available()),"input_binding":binding,"seed":seed,"batch":batch,
            "update_budget_per_arm":steps,"shared_sampler_sha256":sampler,"text_centers_train_heldout":coverage,
            "arm_status":{},"real_optimizer_updates":0,"external_export":"HOLD"}
    commit=root/"G10_CODE_COMMIT.txt"
    record["code_git_commit"]=commit.read_text().strip() if commit.exists() else "SEE_PUBLISHED_CODE_SHA"
    record["code_sha256"]={p.name:sha_file(p) for p in sorted(Path(__file__).parent.glob("*g10*.py"))}
    state=work/"MANIFEST.json"
    safe_json(state,record)
    print("RUN_STARTED",work.name,device,flush=True)
    def tensor(arr,dtype):
        return torch.tensor(arr.tolist(),dtype=dtype,device=device)

    x=y=types=None
    def selected_mask(ids,groups,enc,blind):
        return tensor(active_slots(a["use"][ids],groups,enc,blind),torch.bool)

    def snapshot_peak():
        if device=="mps":
            return {"mps_live_bytes":int(torch.mps.current_allocated_memory()),
                    "mps_driver_bytes":int(torch.mps.driver_allocated_memory())}
        return {"process_maxrss_bytes":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}

    def train_arm(name,group_count,staged=False,enc="hashed"):
        check(name not in record["arm_status"],"duplicate arm")
        t=time.monotonic()
        torch.manual_seed(seed)
        initialized=Encoder()
        initial=hashlib.sha256(b"".join(np.asarray(p.detach().reshape(-1).tolist(),dtype="<f4").tobytes() for p in initialized.parameters())).hexdigest()
        model=initialized.to(device)
        opt=torch.optim.AdamW(model.parameters(),lr=.001)
        status={"state":"RUNNING","updates":0,"groups":group_count,"initial_sha256":initial,
                "sample_order_sha256":sampler,"encoding":enc,"parameter_count":sum(p.numel() for p in model.parameters())}
        record["arm_status"][name]=status
        safe_json(state,record)
        peak={}
        with (work/(name+"_loss.csv")).open("x",newline="") as f:
            cols=["update","available_groups","active_tokens","loss","elapsed_seconds"]
            writer=csv.DictWriter(f,fieldnames=cols)
            writer.writeheader()
            for step,ids in enumerate(draw):
                count=stage_count(step,steps,group_count,staged)
                use=selected_mask(ids,count,enc,blind_dropout)
                opt.zero_grad(set_to_none=True)
                pred,_=model(x[ids.tolist()],types,use)
                loss=(pred-y[ids.tolist()]).square().mean()
                check(torch.isfinite(loss).item(),"nonfinite loss")
                loss.backward()
                check(all(p.grad is None or torch.isfinite(p.grad).all().item() for p in model.parameters()),"nonfinite gradient")
                opt.step()
                status["updates"]+=1
                record["real_optimizer_updates"]+=1
                if device=="mps":
                    torch.mps.synchronize()
                writer.writerow(dict(update=step+1,available_groups=count,active_tokens=int(use.sum().item()),
                                     loss=float(loss.item()),elapsed_seconds=round(time.monotonic()-t,6)))
                f.flush()
                for k,v in snapshot_peak().items():
                    peak[k]=max(peak.get(k,0),v)
                safe_json(state,record)
        model.eval()
        metrics={}
        visible_latent=[]
        with torch.inference_mode():
            for mode in ("visible","blind"):
                vals=[]
                for j in range(0,len(test),batch):
                    ids=test[j:j+batch]
                    hide=np.ones(len(ids),dtype=bool) if mode=="blind" else None
                    yhat,z=model(x[ids.tolist()],types,selected_mask(ids,group_count,enc,hide))
                    vals.append(np.asarray(yhat.detach().cpu().tolist(),dtype=np.float32))
                    if mode=="visible":
                        visible_latent.append(np.asarray(z.detach().cpu().tolist(),dtype=np.float32))
                prediction=np.concatenate(vals)*a["yscale"]+a["ymean"]
                metrics[mode]={"count":len(test),"model":numbers(prediction,a["y"][test],a["yscale"]),
                               "baseline":numbers(a[mode+"_baseline"][test],a["y"][test],a["yscale"])}
        diagnostics=latent_diagnostic(np.concatenate(visible_latent),a["xy"][test],a["y"][test])
        checkpoint=work/(name+".pt")
        with checkpoint.open("xb") as f:
            torch.save({"model_state":model.state_dict(),"architecture":"64D/2 layers/4 heads","encoding":enc,"groups":group_count},f)
        output={"scope":"one spatial fold; blind condition with all case inputs masked; no public release","metrics":metrics,
                "heldout_representation_diagnostic":diagnostics}
        safe_json(work/(name+"_metrics.json"),output)
        status.update(state="PASS_EXECUTED",seconds=round(time.monotonic()-t,4),sampled_memory_peak=peak,
                      checkpoint_name=checkpoint.name,checkpoint_sha256=sha_file(checkpoint),metrics=metrics)
        safe_json(state,record)
        print(name,"completed",status["updates"],"updates; details private",flush=True)
        return status

    def compare(first,second):
        for k in ("initial_sha256","sample_order_sha256","parameter_count","updates","groups","encoding"):
            check(first[k]==second[k],"paired comparison parity failed: "+k)
        modes={}
        for mode in ("visible","blind"):
            a0=first["metrics"][mode];a1=second["metrics"][mode]
            check(a0["count"]==a1["count"] and a0["baseline"]==a1["baseline"],"baseline or denominator changed")
            modes[mode]={"staged_minus_simultaneous_scaled_mse":a0["model"]["fold_scaled_mse"]-a1["model"]["fold_scaled_mse"],
                         "staged_beats_baseline":a0["model"]["fold_scaled_mse"]<a0["baseline"]["fold_scaled_mse"],
                         "simultaneous_beats_baseline":a1["model"]["fold_scaled_mse"]<a1["baseline"]["fold_scaled_mse"]}
        return modes

    try:
        x=tensor(a["x"],torch.float32)
        y=tensor((a["y"]-a["ymean"])/a["yscale"],torch.float32)
        types=tensor(a["types"],torch.long)
        train_arm("G10_1_NATURAL",1)
        if device=="cpu":
            record["scope"]="CPU control only; G10-2–4 not run in this control"
        else:
            composite=train_arm("G10_2_SIMULTANEOUS_TWO_GROUPS",2)
            if text_ready:
                length=train_arm("G10_3_SIMULTANEOUS_TEXT_LENGTH",3,enc="length")
                chosen=train_arm("G10_3_SIMULTANEOUS_TEXT_HASH",3)
                record["text_sensitivity"]={"shared_sample_and_init_match":length["initial_sha256"]==chosen["initial_sha256"],
                                            "scope":"same eligible slots; alternative encoder on same record groups"}
                staged=train_arm("G10_4_STAGED_THREE_GROUPS",3,staged=True)
            else:
                record["G10_3"]={"status":"NOT_RUN_INSUFFICIENT_TEXT_COVERAGE","text_centers":coverage}
                record["full_three_group_comparison"]="NOT_RUN"
                chosen=composite
                staged=train_arm("G10_4_STAGED_TWO_GROUPS",2,staged=True)
            record["paired"]={"groups":staged["groups"],"metrics":compare(staged,chosen),
                              "scope":"pilot Q0 only, no additional folds launched"}
        record["state"]="PASS_EXECUTED"
        return 0
    except RuntimeError as error:
        record["state"]="FAILED_NATIVE_RUNTIME"
        record["error_type"]=type(error).__name__
        (work/"runtime_error.txt").write_text(str(error)+"\n")
        if device=="mps" and any(x in str(error).lower() for x in ("mps","metal","out of memory")):
            return 75
        raise
    except Exception as error:
        record["state"]="FAILED_CONTRACT"
        record["error_type"]=type(error).__name__
        raise
    finally:
        record["end_jst"]=now()
        safe_json(state,record)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,required=True)
    p.add_argument("--check",action="store_true")
    p.add_argument("--device",choices=("mps","cpu"),default="mps")
    args=p.parse_args()
    os.umask(0o077)
    data,binding=read_input(args.root)
    if args.check:
        print(json.dumps({"check":"PASS_INPUT_READBACK_NO_TORCH","samples":len(data["x"]),"device_not_started":True}))
        return 0
    check(not os.environ.get("CODEX_SANDBOX"),"Run from authorized normal Mac Terminal, not a restricted Codex process")
    return execute(args.root,args,data,binding)

if __name__=="__main__":
    raise SystemExit(main())
