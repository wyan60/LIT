"""G12 versioned native MPS runner. Checks are NumPy-only; never trains Q0."""
from datetime import datetime
import argparse
import csv
import json
import os
from pathlib import Path
import platform
import sys
import time

import numpy as np

from g12_common import FOLDS,require,read,write,digest,sha_file,read_lock,legacy,load_fold,validate_arrays

VISIBLE="VISIBLE_NEIGHBOR"
GEO="TARGET_HIDDEN_GEO_CONTEXT"
BLIND="NO_CONTEXT_BLIND_CONTROL"
MODES=(VISIBLE,GEO,BLIND)
ARMS=("NATURAL_ONLY","TWO_GROUP_SIMULTANEOUS","TWO_GROUP_STAGED")
BANDS="B2 B3 B4 B5 B6 B7 B8 B8A B11 B12".split()

def stamp():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")

def atomic_json(path,obj):
    tmp=path.with_suffix(".tmp")
    write(tmp,obj);tmp.replace(path)

def csv_output(path,rows):
    if not rows:
        return
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)

def draws(a):
    train=np.flatnonzero(~a["phase"])
    rng=np.random.default_rng(42)
    samples=train[rng.integers(0,len(train),size=(60,16))]
    conditions=np.stack([rng.permutation([0]*8+[1]*6+[2]*2) for _ in range(60)])
    return samples,conditions

def slot_mask(mask,groups,categories):
    active=mask.copy()
    active[:,11:]=False
    if groups==1:
        active[:,5:11]=False
    active[categories==1,1:5]=False
    active[categories==2]=False
    return active

def rejected(fn):
    try:
        fn()
    except ValueError:
        return True
    return False

def preflight(root):
    clock=time.monotonic()
    spec,receipt=read_lock(root)
    legacy(root,"evaluate_g11")
    summary=read(root/"safe/G12_FOLD_BINDING.json")["folds"]
    tests={"Q0_rejected_before_any_payload_access":rejected(lambda:load_fold(root,"Q0"))}
    result={}; ready={}
    for fold in FOLDS:
        if summary[fold]["status"]!="PASS_INPUT_READY":
            result[fold]={"status":"HOLD_SOURCE_SUPPORT","reason":summary[fold].get("reason","Eligibility failed")}
            continue
        try:
            a,bind=load_fold(root,fold)
            sample,categories=draws(a)
            fixture=np.ones((16,13),dtype=bool)
            m=slot_mask(fixture,2,np.array([0]*8+[1]*6+[2]*2))
            na=slot_mask(fixture,1,np.ones(16,dtype=int))
            wrong=next(k for k in FOLDS if k!=fold)
            changed=dict(a,fold=np.array(wrong),original_fold_sha256=np.array(spec["upstream_folds"][wrong]))
            per={
               "relabeling_as_other_fold_rejected_by_actual_coordinates":rejected(lambda:validate_arrays(changed,wrong,spec)),
               "wrong_fold_id_rejected":rejected(lambda:validate_arrays(a,wrong,spec)),
               "samples_train_only":not a["phase"][sample].any(),
               "fixed_mask_mix":np.all((categories==0).sum(1)==8) and np.all((categories==1).sum(1)==6) and np.all((categories==2).sum(1)==2),
               "geo_masks_only_s2_and_text":m[8:14,0].all() and not m[8:14,1:5].any() and m[8:14,5:11].all() and not m[:,11:].any(),
               "query_masks_every_slot":not m[14:].any(),
               "natural_geo_has_terrain_without_objects":na[:,0].all() and not na[:,1:].any(),
               "registered_input_and_finite_payload":bool(np.isfinite(a["x"]).all() and np.isfinite(a["y"]).all()),
            }
            per={k:bool(v) for k,v in per.items()}
            if not all(per.values()):
                raise ValueError("Negative mask or fold QA failed")
            result[fold]={"status":"PASS_CHECK_NO_TORCH","tests":per,"coverage":bind["coverage"],
                          "sample_order_sha256":digest(sample.tobytes()),"mask_schedule_sha256":digest(categories.tobytes())}
            ready[fold]=(a,bind)
        except (ValueError,OSError) as e:
            result[fold]={"status":"HOLD_PREFLIGHT_VALIDATION","reason":str(e).splitlines()[0]}
    require(all(tests.values()),"Root negative test failed")
    return ready,dict(folds=result,global_tests=tests,pass_assertions=sum(len(v["tests"]) for v in result.values() if "tests" in v)+len(tests),
                    no_torch=True,optimizer_updates=0,seconds=round(time.monotonic()-clock,6),
                    preregistration_sha256=receipt["sha256"])

def metrics(pred,y,scale,base):
    core=base.metric(pred,y,scale)
    band_scaled_mae=core["band_mae"]/scale
    core["fold_scaled_mae"]=float(np.mean(band_scaled_mae))
    core["band_scaled_mae"]=band_scaled_mae.tolist()
    return core

def real_baselines(a,base):
    p=a["phase"]
    y=a["y"][p].astype(np.float64)
    return {
       "visible_mean":metrics(a["visible_baseline"][p],y,a["yscale"],base),
       "train_mean":metrics(a["blind_baseline"][p],y,a["yscale"],base),
       "geo_k8_natural":metrics(base.nearest(a["x"],a["use"],a["y"].astype(np.float64),p,"natural"),y,a["yscale"],base),
       "geo_k8_two_group":metrics(base.nearest(a["x"],a["use"],a["y"].astype(np.float64),p,"simultaneous"),y,a["yscale"],base)
    }

def describe_latent(z,xy,y,scale,base):
    out=base.latent(z,xy,y,scale)
    centered=z.astype(np.float64)-z.mean(0,dtype=np.float64)
    energy=np.linalg.svd(centered,compute_uv=False)**2
    if out["collapsed_lt_1e_6"] or energy.sum()==0:
        proportions=np.zeros(64)
    else:
        proportions=np.pad(energy/energy.sum(),(0,64-len(energy)))
    out["principal_component_variance_fraction"]=proportions.tolist()
    out["coordinate_component_variance"]=np.var(centered,axis=0).tolist()
    return out

def novelty_profiles(a,pred,base):
    p=a["phase"]
    train=a["x"][~p,0,:13].astype(np.float64)
    mu=train.mean(0)
    train_distance=np.linalg.norm(train-mu,axis=1)
    threshold=np.quantile(train_distance,[.25,.5,.75])
    held_distance=np.linalg.norm(a["x"][p,0,:13].astype(np.float64)-mu,axis=1)
    groups=np.searchsorted(threshold,held_distance,side="right")
    return [dict(bin=i,n=int((groups==i).sum()),
                 metrics=metrics(pred[groups==i],a["y"][p][groups==i],a["yscale"],base) if (groups==i).any() else None)
            for i in range(4)]

def train_fold(root,fold,a,binding,torch,Encoder,metric_api):
    directory=root/"restricted"/fold/"native_v1"
    state_path=directory/"MANIFEST.json"
    if directory.exists():
        if state_path.is_file():
            prior=read(state_path)
            require(prior["fold"]==fold and prior["preregistration_sha256"]==binding["preregistration_sha256"]
                    and prior["input_sha256"]==binding["processed_sha256"],"Existing job binding mismatch")
            return {"status":"REUSE_"+prior["status"],"updates":prior["optimizer_updates"]}
        raise ValueError("Existing directory without verified manifest; no automatic retry")
    directory.mkdir(mode=0o700)
    started=time.monotonic()
    baseline=real_baselines(a,metric_api)
    sample,categories=draws(a)
    state=dict(status="RUN_STARTED",fold=fold,run_id=root.name,start_jst=stamp(),device="mps",torch=torch.__version__,
               machine=platform.machine(),python=platform.python_version(),preregistration_sha256=binding["preregistration_sha256"],
               preregistration_commit=binding["preregistration_commit"],input_sha256=binding["processed_sha256"],
               original_fold_sha256=binding["original_fold_sha256"],anchor_partition_sha256=binding["anchor_partition_sha256"],
               normalizer_sha256=binding["normalizer_sha256"],source_sha256=binding["prior_prepared_source_sha256"],coverage=binding["coverage"],
               sample_order_sha256=digest(sample.tobytes()),mask_schedule_sha256=digest(categories.tobytes()),
               optimizer_updates=0,arms={},baselines=baseline)
    atomic_json(state_path,state)
    print(fold,"RUN_STARTED",flush=True)
    p=a["phase"];held=np.flatnonzero(p)
    def tensor(q,dtype):
        return torch.tensor(q.tolist(),dtype=dtype,device="mps")
    targets=types=None
    mask_codes={VISIBLE:0,GEO:1,BLIND:2}
    def get_batch(ids,use):
        return tensor(np.where(use[...,None],a["x"][ids],0),torch.float32),tensor(use,torch.bool)
    def predict(model,groups,code,ablation=None):
        yhat=[];z=[]
        with torch.inference_mode():
            for i in range(0,len(held),16):
                ids=held[i:i+16]
                active=slot_mask(a["use"][ids],groups,np.full(len(ids),code))
                if ablation is not None:
                    active[:,ablation]=False
                x,m=get_batch(ids,active)
                value,latent=model(x,types,m)
                yhat.extend(value.detach().cpu().tolist());z.extend(latent.detach().cpu().tolist())
        return np.asarray(yhat)*a["yscale"]+a["ymean"],np.asarray(z)
    init_ref=None;score_rows=[];band_rows=[]
    try:
        targets=tensor((a["y"]-a["ymean"])/a["yscale"],torch.float32)
        types=tensor(a["types"],torch.long)
        for name,staged,full in ((ARMS[0],False,1),(ARMS[1],False,2),(ARMS[2],True,2)):
            arm_start=time.monotonic()
            torch.manual_seed(42)
            net=Encoder()
            init=digest(b"".join(np.asarray(t.detach().reshape(-1).tolist(),dtype="<f4").tobytes() for t in net.parameters()))
            init_ref=init_ref or init
            require(init==init_ref,"Within-fold initialization mismatch")
            net=net.to("mps")
            opt=torch.optim.AdamW(net.parameters(),lr=.001)
            info=dict(status="RUNNING",updates=0,init_sha256=init,sampler_sha256=state["sample_order_sha256"],
                      mask_schedule_sha256=state["mask_schedule_sha256"],groups=full,parameter_count=sum(t.numel() for t in net.parameters()))
            state["arms"][name]=info;atomic_json(state_path,state)
            peak=0
            with (directory/(name+"_loss.csv")).open("x",newline="") as f:
                w=csv.DictWriter(f,fieldnames=["step","groups","visible","geo","query","loss","elapsed_seconds"],lineterminator="\n")
                w.writeheader()
                for j,ids in enumerate(sample):
                    groups=1 if staged and j<30 else full
                    x,use=get_batch(ids,slot_mask(a["use"][ids],groups,categories[j]))
                    opt.zero_grad(set_to_none=True)
                    yhat,_=net(x,types,use)
                    loss=(yhat-targets[ids.tolist()]).square().mean()
                    require(torch.isfinite(loss).item(),"Nonfinite optimization loss")
                    loss.backward()
                    require(all(q.grad is None or torch.isfinite(q.grad).all().item() for q in net.parameters()),"Nonfinite gradient")
                    opt.step();torch.mps.synchronize()
                    info["updates"]+=1;state["optimizer_updates"]+=1
                    peak=max(peak,int(torch.mps.driver_allocated_memory()))
                    w.writerow(dict(step=j+1,groups=groups,visible=8,geo=6,query=2,loss=float(loss.item()),elapsed_seconds=round(time.monotonic()-arm_start,6)))
                    f.flush();atomic_json(state_path,state)
            net.eval()
            archive={};result={};diagnostics={}
            for mode,code in mask_codes.items():
                yhat,z=predict(net,full,code)
                require(np.isfinite(yhat).all() and np.isfinite(z).all(),"Nonfinite heldout results")
                if mode==BLIND:
                    require(float(np.ptp(yhat,axis=0).max())<1e-6,"Query-only prediction is not constant")
                output=metrics(yhat,a["y"][p],a["yscale"],metric_api)
                ref=baseline["visible_mean" if mode==VISIBLE else "train_mean"]
                lookup=baseline["geo_k8_natural" if full==1 else "geo_k8_two_group"]
                result[mode]=output
                diagnostics[mode]=describe_latent(z,a["xy"][p],a["y"][p],a["yscale"],metric_api)
                score_rows.append(dict(fold=fold,arm=name,context=mode,n=len(held),
                   raw_mse=output["mse"],raw_mae=output["mae"],scaled_mse=output["fold_scaled_mse"],scaled_mae=output["fold_scaled_mae"],
                   reference_mse=ref["mse"],reference_scaled_mse=ref["fold_scaled_mse"],
                   lookup_mse=lookup["mse"] if mode==GEO else "",lookup_scaled_mse=lookup["fold_scaled_mse"] if mode==GEO else ""))
                for h,band in enumerate(BANDS):
                    band_rows.append(dict(fold=fold,arm=name,context=mode,band=band,n=len(held),train_std=float(a["yscale"][h]),
                          raw_mse=output["band_mse"][h],raw_mae=output["band_mae"][h],scaled_mse=output["band_scaled_mse"][h],
                          scaled_mae=output["band_scaled_mae"][h],reference_mse=ref["band_mse"][h],
                          band_delta=output["band_mse"][h]-ref["band_mse"][h]))
                archive[mode+"_pred"]=yhat;archive[mode+"_latent"]=z
                if mode==GEO:
                    diagnostics["geo_by_terrain_novelty"]=novelty_profiles(a,yhat,metric_api)
            ablations={"drop_terrain":slice(0,1)}
            if full==2:
                ablations.update(drop_all_objects=slice(5,11),drop_h27=slice(5,8),drop_fude=slice(8,11))
            changes={}
            for label,idx in ablations.items():
                prediction,z=predict(net,full,1,idx)
                changes[label]={"metrics":metrics(prediction,a["y"][p],a["yscale"],metric_api),
                                "representation":describe_latent(z,a["xy"][p],a["y"][p],a["yscale"],metric_api)}
            diagnostics["geo_inference_ablations"]=changes
            checkpoint=directory/(name+".pt")
            with checkpoint.open("xb") as f:
                torch.save(dict(model_state=net.state_dict(),fold=fold,architecture="64D/2layers/4heads",group_count=full,
                                preregistration_sha256=binding["preregistration_sha256"]),f)
            with (directory/(name+"_restricted_predictions.npz")).open("xb") as f:
                np.savez_compressed(f,xy=a["xy"][p],y=a["y"][p],**archive)
            write(directory/(name+"_LATENT_AND_ABLATIONS.json"),diagnostics)
            info.update(status="PASS_EXECUTED",metrics=result,checkpoint_name=checkpoint.name,checkpoint_sha256=sha_file(checkpoint),
                        wall_seconds=round(time.monotonic()-arm_start,5),sampled_mps_driver_peak_bytes=peak)
            atomic_json(state_path,state)
        require(state["optimizer_updates"]==180 and len({r["init_sha256"] for r in state["arms"].values()})==1
                and all(r["updates"]==60 for r in state["arms"].values()),"Fold optimizer count/initialization mismatch")
        csv_output(directory/"G12_FOLD_TRAINED_METRICS.csv",score_rows)
        csv_output(directory/"G12_FOLD_PER_BAND.csv",band_rows)
        state["status"]="PASS_EXECUTED"
    except BaseException as e:
        state.update(status="HOLD_NATIVE_OR_QA_FAILURE",error_type=type(e).__name__)
        raise
    finally:
        state.update(end_jst=stamp(),wall_seconds=round(time.monotonic()-started,5))
        atomic_json(state_path,state)
    return {"status":state["status"],"updates":state["optimizer_updates"]}

def run(root,check_only):
    ready,check=preflight(root)
    if check_only:
        write(root/"safe/G12_NATIVE_PREFLIGHT.json",check)
        print(json.dumps({"mode":"CHECK_ONLY_NO_TORCH","ready":list(ready),"assertions":check["pass_assertions"]}))
        return 0 if ready else 3
    require(not os.environ.get("CODEX_SANDBOX"),"Cannot start MPS inside restricted Codex")
    if not ready:
        return 3
    import torch
    require(platform.machine()=="arm64" and torch.backends.mps.is_available(),"Normal Mac MPS required")
    torch.set_num_threads(2)
    if hasattr(torch.backends,"mha") and hasattr(torch.backends.mha,"set_fastpath_enabled"):
        torch.backends.mha.set_fastpath_enabled(False)
    model=legacy(root,"model_g11")
    base=legacy(root,"evaluate_g11")
    status={}
    for fold in FOLDS:
        if fold not in ready:
            status[fold]=check["folds"][fold]
            continue
        try:
            status[fold]=train_fold(root,fold,*ready[fold],torch,model.Encoder,base)
        except Exception as e:
            p=root/"restricted"/fold/"native_v1/MANIFEST.json"
            count=read(p).get("optimizer_updates",0) if p.exists() else 0
            status[fold]=dict(status="HOLD_NATIVE_OR_QA_FAILURE",updates=count,error=type(e).__name__)
            print(fold,type(e).__name__,str(e),file=sys.stderr,flush=True)
    write(root/"restricted/G12_NATIVE_SESSION_STATUS.json",status)
    print(json.dumps(status))
    return 1 if any("FAILURE" in x["status"] for x in status.values()) else 0

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,required=True);p.add_argument("--check",action="store_true")
    args=p.parse_args()
    os.umask(0o077)
    raise SystemExit(run(args.root.resolve(),args.check))
