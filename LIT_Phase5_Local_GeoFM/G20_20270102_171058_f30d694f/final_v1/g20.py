"""G20 frozen control preflight, native-only objective trial and non-training recovery."""
from datetime import datetime
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import sys
import time

import numpy as np

HERE=Path(__file__).resolve().parent
RUN=HERE.parent
WS=RUN.parent.parent
G12=WS/"LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01"
G19=WS/"LIT_Phase5_G19_Runs/G19_20270102_165400_82fe9361"
G11=WS/"LIT_Phase5_G11_Runs/G11_20270102_111318_41519833/safe"
ARM="TWO_GROUP_SIMULTANEOUS"
FOLDS=("Q1","Q2","Q3")
sys.path.insert(0,str(G12/"safe"))
import g12_common as common
import train_g12 as base

def need(ok,msg):
    if not ok:
        raise ValueError(msg)

def read(path):
    return json.loads(path.read_text())

def write(path,o,replace=False):
    if replace:
        tmp=path.with_suffix(".tmp")
        write(tmp,o)
        os.replace(tmp,path)
    else:
        with path.open("x") as f:
            json.dump(o,f,ensure_ascii=False,indent=2,allow_nan=False)
            f.write("\n")

def stamp():
    return datetime.now().astimezone().isoformat()

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def arrsha(x):
    return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()

def csvread(p):
    with p.open(newline="") as f:
        return list(csv.DictReader(f))

def csvwrite(p,rows):
    if rows:
        with p.open("x",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
            w.writeheader()
            w.writerows(rows)

def source_files():
    return {str(p.relative_to(WS)):sha(p) for p in (
        G12/"safe/G12_PREREGISTRATION.json",G12/"safe/G12_PREREGISTRATION_RECEIPT.json",
        G12/"safe/g12_common.py",G12/"safe/train_g12.py",G11/"model_g11.py",G11/"evaluate_g11.py",
        G19/"safe/G19_REPORT_JA.md",G19/"safe/G19_RANK.csv",G19/"safe/G19_FROZEN_NUMBERS.json")}

def fold_paths(fold):
    need(fold in FOLDS,"Only Q1 Q2 Q3 are supported")
    d=G12/"restricted"/fold/"native_v1"
    return d,[d/n for n in ("MANIFEST.json",ARM+".pt",ARM+"_loss.csv",ARM+"_restricted_predictions.npz")]

def check_fold(fold,metric):
    a,bind=common.load_fold(G12,fold)
    _,paths=fold_paths(fold)
    receipt,ck,lossfile,pred=paths
    m=read(receipt)
    arm=m["arms"][ARM]
    for k in ("preregistration_sha256","original_fold_sha256","normalizer_sha256","anchor_partition_sha256"):
        need(m[k]==bind[k],f"{fold} {k} binding")
    need(m["input_sha256"]==bind["processed_sha256"] and m["fold"]==fold and m["device"]=="mps" and
         m["torch"]=="2.16.0" and m["python"]=="3.11.11" and m["machine"]=="arm64" and
         m["status"]==arm["status"]=="PASS_EXECUTED" and arm["updates"]==60 and
         m["optimizer_updates"]==180 and arm["groups"]==2 and arm["parameter_count"]==70346 and
         sha(ck)==arm["checkpoint_sha256"],"Archived CONTROL provenance mismatch")
    s,c=base.draws(a)
    need(arrsha(s)==m["sample_order_sha256"]==arm["sampler_sha256"] and
         arrsha(c)==m["mask_schedule_sha256"]==arm["mask_schedule_sha256"] and
         s.shape==c.shape==(60,16) and not a["phase"][s].any(),"Train-only sample/mask schedule")
    masks=np.stack([base.slot_mask(a["use"][ids],2,cat) for ids,cat in zip(s,c)])
    need(not masks[c==1,1:5].any() and masks[c==1,0].all() and
         np.array_equal(masks[c==1,5:11],a["use"][s[c==1],5:11]) and
         not masks[c==2].any() and not masks[:,:,11:].any() and
         all(np.all((c==j).sum(axis=1)==n) for j,n in enumerate((8,6,2))),"GEO/BLIND negative mask QA")
    log=csvread(lossfile)
    need(len(log)==60 and all((int(r["step"]),int(r["groups"]),int(r["visible"]),int(r["geo"]),int(r["query"]))==
                            (j,2,8,6,2) and math.isfinite(float(r["loss"])) for j,r in enumerate(log,1)),"CONTROL update log invalid")
    p=a["phase"]
    with np.load(pred,allow_pickle=False) as old:
        need(np.array_equal(old["xy"],a["xy"][p]) and np.array_equal(old["y"],a["y"][p]),"CONTROL heldout ordering/labels mismatch")
        for mode in base.MODES:
            yhat,z=old[mode+"_pred"],old[mode+"_latent"]
            need(yhat.shape==(p.sum(),10) and z.shape==(p.sum(),64) and
                 np.isfinite(yhat).all() and np.isfinite(z).all(),"CONTROL predictions or latents invalid")
            v=base.metrics(yhat,a["y"][p].astype(float),a["yscale"],metric)
            for k in ("band_mse","band_mae","band_scaled_mse","band_scaled_mae"):
                need(np.allclose(v[k],arm["metrics"][mode][k],atol=1e-12,rtol=1e-10),"CONTROL archived metric mismatch")
    out=dict(status="CONTROL_ARCHIVE_BOUND_NATIVE_BATCH0_PENDING",fold=fold,train=int((~p).sum()),heldout=int(p.sum()),
             original_g7_fold_sha256=bind["original_fold_sha256"],partition_sha256=bind["anchor_partition_sha256"],
             input_sha256=bind["processed_sha256"],normalizer_sha256=bind["normalizer_sha256"],
             sample_order_sha256=arrsha(s),category_schedule_sha256=arrsha(c),actual_mask_sha256=arrsha(masks),
             batch0_actual_mask_sha256=arrsha(masks[0]),checkpoint_sha256=arm["checkpoint_sha256"],
             archived_init_sha256=arm["init_sha256"],archived_batch0_mse=float(log[0]["loss"]),archived_control_updates=60,
             source_files={str(p.relative_to(WS)):sha(p) for p in paths})
    return a,s,c,masks,m,out

def numpy_negative():
    fixture=np.zeros((16,64))
    variant=fixture.copy()
    variant[:8]=.4
    def v(z):
        s=np.sqrt(z.var(axis=0)+1e-4)
        centered=z-z.mean(axis=0)
        loss=np.maximum(0,1-s)
        grad=(-2/64)*loss*centered/(len(z)*s)
        return float(np.mean(loss**2)),grad
    loss,g=v(fixture)
    l2,g2=v(variant)
    eps=1e-5
    plus=variant.copy();minus=variant.copy()
    plus[0,0]+=eps;minus[0,0]-=eps
    approx=(v(plus)[0]-v(minus)[0])/(2*eps)
    need(np.isclose(loss,.9801) and np.isfinite(g).all() and not g.any() and l2<loss and
         np.isfinite(g2).all() and np.isclose(approx,g2[0,0],atol=1e-8),"Auxiliary mathematical negative QA")
    return dict(constant_loss=loss,constant_gradient_zero=True,numeric_grad_check=True,
                perturbed_loss=l2,target_free_signature=True)

def check_sources():
    common.read_lock(G12)
    spec=read(G12/"safe/G12_PREREGISTRATION.json")
    for n,key in (("model_g11.py","g11_model_blob"),("evaluate_g11.py","g11_metrics_blob")):
        need(common.git_blob(G11/n)==spec["upstream_assets"][key],n+" CODE OWNER PIN")
    for basepath,names in ((G12/"safe",{"train_g12.py","g12_common.py"}),
                           (G19/"safe",{"G19_REPORT_JA.md","G19_RANK.csv","G19_FROZEN_NUMBERS.json"})):
        for line in (basepath/"SHA256SUMS").read_text().splitlines():
            fields=line.split()
            if fields[-1] in names:
                need(sha(basepath/fields[-1])==fields[0],"Upstream SHA mismatch")
                names.remove(fields[-1])
        need(not names,"Missing selected checksum")
    text=(G12/"safe/train_g12.py").read_text()
    need("loss=(yhat-targets[ids.tolist()]).square().mean()" in text and
         "opt=torch.optim.AdamW(net.parameters(),lr=.001)" in text,"Historical training path differs")

def freeze():
    start=stamp()
    check_sources()
    metric=common.legacy(G12,"evaluate_g11")
    desktop=read(RUN/"qa/G20_RUNTIME_PROBE.json")
    checks=numpy_negative()
    try:
        common.load_fold(G12,"Q0")
    except ValueError as e:
        need("Q0 rejected" in str(e),"Q0 did not fail at eligibility gate")
    else:
        raise ValueError("Q0 accepted")
    binds={}
    for fold in FOLDS:
        binds[fold]=check_fold(fold,metric)[-1]
    prereg=HERE/"G20_PREREGISTRATION.json"
    cfg=read(prereg)
    need(cfg["folds"]==list(FOLDS) and cfg["q0_prohibited"],"G20 protocol fold scope")
    lock=dict(run_id=RUN.name,start=start,frozen_at=stamp(),status="PREFLIGHT_CPU_PASS_NATIVE_PAIRING_REQUIRED",
              lock_sha256={n:sha(HERE/n) for n in ("g20.py","G20_PREREGISTRATION.json","run_g20_native.sh")},
              source_sha256=source_files(),folds=binds,synthetic=checks,runtime_probe=desktop,
              no_q0=True,baseline_policy="REUSE_ONLY_AFTER_NATIVE_PAIRING; no control retraining authorized by this frozen run",
              optimizer_updates=0,new_model_forwards=0,
              stage_A="WAITING_FOR_NATIVE_TERMINAL_EXECUTION",
              stage_B="NOT_RUN",landscape_accuracy="NOT_TESTED",independent_boundary="INDEPENDENT_REFERENCE_UNAVAILABLE")
    write(HERE/"G20_PRE_EXECUTION_LOCK.json",lock)

def frozen_check(verify_fold=True):
    lock=read(HERE/"G20_PRE_EXECUTION_LOCK.json")
    need(lock["run_id"]==RUN.name,"Wrong run")
    for n,v in lock["lock_sha256"].items():
        need(sha(HERE/n)==v,"Changed G20 code or preregistration")
    for n,v in lock["source_sha256"].items():
        need(sha(WS/n)==v,"Changed upstream evidence")
    if verify_fold:
        for result in lock["folds"].values():
            for n,v in result["source_files"].items():
                need(sha(WS/n)==v,"Changed G12 archive")
    return lock

def aux(z):
    s=(z.var(dim=0,unbiased=False)+1e-4).sqrt()
    return (1-s).relu().square().mean()

def native_test(torch):
    z=torch.zeros((16,64),dtype=torch.float32,device="mps",requires_grad=True)
    loss=aux(z)
    loss.backward()
    need(math.isclose(loss.item(),.9801,abs_tol=2e-6) and torch.isfinite(z.grad).all().item()
         and torch.count_nonzero(z.grad).item()==0,"Constant-latent MPS failure")
    x=(torch.arange(16,device="mps",dtype=torch.float32)[:,None]/16).repeat(1,64).requires_grad_()
    loss2=aux(x)
    loss2.backward()
    need(loss2.item()<loss.item() and torch.isfinite(x.grad).all().item() and torch.count_nonzero(x.grad).item()>0,
         "Perturbed-latent MPS failure")
    return dict(constant_loss=loss.item(),finite_constant_grad=True,constant_grad_zero=True,
                finite_nonzero_perturbed_grad=True,perturbed_loss=loss2.item())

def native_fold(torch,Encoder,fold,data,record,directory):
    a,s,c,masks,m,pin=data
    def tens(v,dtype):
        return torch.tensor(v.tolist(),dtype=dtype,device="mps")
    p=a["phase"]
    train=np.flatnonzero(~p)
    ti=np.full(len(p),-1,dtype=int)
    ti[train]=np.arange(len(train))
    need((ti[s]>=0).all(),"Heldout index in optimizer schedule")
    # No heldout labels reside in the device training target tensor.
    targets=tens((a["y"][train]-a["ymean"])/a["yscale"],torch.float32)
    types=tens(a["types"],torch.long)
    def batch(ids,mask):
        return tens(np.where(mask[...,None],a["x"][ids],0),torch.float32),tens(mask,torch.bool)
    def fingerprint(t):
        return arrsha(np.asarray(t.detach().cpu().tolist(),dtype="<f4"))
    torch.manual_seed(42)
    net=Encoder()
    init=common.digest(b"".join(np.asarray(t.detach().reshape(-1).tolist(),dtype="<f4").tobytes() for t in net.parameters()))
    need(init==pin["archived_init_sha256"],"Initial parameter SHA mismatch")
    net=net.to("mps")
    with torch.no_grad():
        bx,bm=batch(s[0],masks[0])
        y0,z0=net(bx,types,bm)
        mse0=float((y0-targets[ti[s[0]].tolist()]).square().mean().item())
        need(y0.device.type==z0.device.type=="mps" and y0.shape==(16,10) and z0.shape==(16,64)
             and torch.isfinite(y0).all().item() and torch.isfinite(z0).all().item(),"Batch0 forward shape/device")
    record.update(init_sha256=init,first_s2_mse=mse0,archived_first_s2_mse=pin["archived_batch0_mse"],
                  batch0_forward_sha256=fingerprint(y0),batch0_latent_sha256=fingerprint(z0),
                  actual_mask_sha256=pin["actual_mask_sha256"],batch0_actual_mask_sha256=pin["batch0_actual_mask_sha256"])
    need(math.isclose(mse0,pin["archived_batch0_mse"],abs_tol=1e-6,rel_tol=1e-6),"Archived first scalar loss mismatch")
    record["status"]="PAIRING_PASS"
    write(directory/"MANIFEST.json",record,replace=True)
    opt=torch.optim.AdamW(net.parameters(),lr=.001)
    record["status"]="RUN_STARTED"
    with (directory/"LOSS.csv").open("x",newline="") as f:
        fields=["step","mse","var_aux","total","elapsed_seconds"]
        w=csv.DictWriter(f,fieldnames=fields)
        w.writeheader()
        clock=time.perf_counter()
        for j,ids in enumerate(s):
            x,use=batch(ids,masks[j])
            opt.zero_grad(set_to_none=True)
            y,z=net(x,types,use)
            mse=(y-targets[ti[ids].tolist()]).square().mean()
            penalty=aux(z)
            loss=mse+.01*penalty
            need(torch.isfinite(loss).item(),"Nonfinite optimization loss")
            if j==0:
                need(math.isclose(mse.item(),mse0,abs_tol=1e-6,rel_tol=1e-6),"Train first loss differs from gate")
            loss.backward()
            need(all(q.grad is None or torch.isfinite(q.grad).all().item() for q in net.parameters()),"Nonfinite gradient")
            opt.step()
            torch.mps.synchronize()
            record["optimizer_updates"]+=1
            w.writerow(dict(step=j+1,mse=mse.item(),var_aux=penalty.item(),total=loss.item(),
                            elapsed_seconds=time.perf_counter()-clock))
            f.flush()
            write(directory/"MANIFEST.json",record,replace=True)
    net.eval()
    held=np.flatnonzero(p)
    archive=dict(xy=a["xy"][p],y=a["y"][p])
    with torch.inference_mode():
        for code,mode in enumerate(base.MODES):
            values=[];latents=[]
            for i in range(0,len(held),16):
                ids=held[i:i+16]
                use=base.slot_mask(a["use"][ids],2,np.full(len(ids),code))
                x,use=batch(ids,use)
                y,z=net(x,types,use)
                need(y.device.type==z.device.type=="mps","Wrong evaluation backend")
                values.extend(y.detach().cpu().tolist())
                latents.extend(z.detach().cpu().tolist())
            archive[mode+"_pred"]=np.asarray(values)*a["yscale"]+a["ymean"]
            archive[mode+"_latent"]=np.asarray(latents)
            need(np.isfinite(archive[mode+"_pred"]).all() and np.isfinite(archive[mode+"_latent"]).all(),"Nonfinite heldout")
    ck=directory/"VARIANCE_AUX.pt"
    pp=directory/"PREDICTIONS.npz"
    with ck.open("xb") as f:
        torch.save(dict(model_state=net.state_dict(),fold=fold,architecture="64D/2layers/4heads",
                        objective="VARIANCE_AUX",preregistration_sha256=sha(HERE/"G20_PREREGISTRATION.json")),f)
    with pp.open("xb") as f:
        np.savez_compressed(f,**archive)
    record.update(status="PASS_EXECUTED",checkpoint_sha256=sha(ck),prediction_sha256=sha(pp),
                  loss_log_sha256=sha(directory/"LOSS.csv"),end=stamp())
    write(directory/"MANIFEST.json",record,replace=True)

def native():
    need(not os.environ.get("CODEX_SANDBOX"),"Normal Mac Terminal required")
    need(os.environ.get("PYTORCH_ENABLE_MPS_FALLBACK","0")=="0","MPS fallback not permitted")
    os.umask(0o077)
    lock=frozen_check()
    import torch
    need(platform.machine()=="arm64" and torch.backends.mps.is_available() and
         torch.__version__=="2.16.0" and platform.python_version()=="3.11.11","Historical Mac MPS runtime mismatch")
    torch.set_num_threads(2)
    if hasattr(torch.backends,"mha") and hasattr(torch.backends.mha,"set_fastpath_enabled"):
        torch.backends.mha.set_fastpath_enabled(False)
    negative=native_test(torch)
    Encoder=common.legacy(G12,"model_g11").Encoder
    metric=common.legacy(G12,"evaluate_g11")
    path=RUN/"restricted/NATIVE_SESSION.json"
    need(not path.exists(),"Native session exists; collect existing results only")
    state=dict(run_id=RUN.name,status="RUN_STARTED",start=stamp(),device="mps",torch=torch.__version__,
               python=platform.python_version(),machine=platform.machine(),negative_qa=negative,
               prereg_sha256=lock["lock_sha256"]["G20_PREREGISTRATION.json"],folds={})
    write(path,state)
    for fold in FOLDS:
        directory=RUN/"restricted"/fold
        directory.mkdir(mode=0o700)
        record=dict(fold=fold,status="NATIVE_PAIRING",start=stamp(),optimizer_updates=0,
                    control_optimizer_updates_new=0,binding=lock["folds"][fold])
        write(directory/"MANIFEST.json",record)
        try:
            data=check_fold(fold,metric)
            need(data[-1]==lock["folds"][fold],"Fold changed after preregistration")
            native_fold(torch,Encoder,fold,data,record,directory)
        except Exception as e:
            record.update(status="HOLD_UNPAIRED_CONTROL" if record["status"]=="NATIVE_PAIRING" else "HOLD_NATIVE_QA",
                          error_type=type(e).__name__,reason=str(e).splitlines()[0],end=stamp())
            write(directory/"MANIFEST.json",record,replace=True)
        state["folds"][fold]=dict(status=record["status"],optimizer_updates=record["optimizer_updates"],
                                  receipt_sha256=sha(directory/"MANIFEST.json"))
        write(path,state,replace=True)
    state["optimizer_updates"]=sum(r["optimizer_updates"] for r in state["folds"].values())
    state["status"]="PASS_MPS_180" if state["optimizer_updates"]==180 and all(
        r["status"]=="PASS_EXECUTED" for r in state["folds"].values()) else "HOLD_PARTIAL_OR_UNPAIRED"
    state["end"]=stamp()
    write(path,state,replace=True)
    print(state["status"],state["optimizer_updates"],flush=True)
    return int(state["status"]!="PASS_MPS_180")

def rank(z):
    def measure(x):
        s=np.linalg.svd(x,compute_uv=False)
        power=s*s
        v=float(power.sum()/(len(x)-1))
        if v<=1e-14:
            return dict(effective_rank=0.,pc1=0.,pc3=0.,rank_rel_1e5=0,rank_rel_1e4=0,collapse=True)
        p=power/power.sum()
        nz=p[p>0]
        return dict(effective_rank=float(np.exp(-(nz*np.log(nz)).sum())),pc1=float(p[0]),pc3=float(p[:3].sum()),
                    rank_rel_1e5=int((s>s[0]*1e-5).sum()),rank_rel_1e4=int((s>s[0]*1e-4).sum()),collapse=False)
    z=z.astype(float)
    x=z-z.mean(0)
    sd=x.std(0)
    r=measure(x)
    r.update({f"zscore_{k}":v for k,v in measure(np.divide(x,sd,out=np.zeros_like(x),where=sd>1e-8)).items()})
    return r

def geo(z,xy,terrain,collapse):
    from scipy.spatial.distance import pdist,squareform
    from scipy.stats import rankdata
    if collapse:
        return dict(geo_4nn_recall=None,terrain_rank_r=None,terrain_pairs=0)
    zd=pdist(z)
    gd=pdist(xy)*10
    td=pdist(terrain)/np.sqrt(13)
    def nearest(d):
        a=squareform(d)
        np.fill_diagonal(a,np.inf)
        return np.argsort(a,axis=1,kind="stable")[:,:4]
    recall=float(np.mean([len(set(a)&set(b))/4 for a,b in zip(nearest(zd),nearest(gd))]))
    bins=np.digitize(gd,[100,200,500],right=True)
    k,c=np.unique(bins,return_counts=True)
    groups=k[c>=12]
    use=np.isin(bins,groups)
    r=None
    if len(groups)>=2:
        a,b=rankdata(zd[use]),rankdata(td[use])
        for k in groups:
            mask=bins[use]==k
            a[mask]-=a[mask].mean()
            b[mask]-=b[mask].mean()
        if np.ptp(a) and np.ptp(b):
            r=float(np.corrcoef(a,b)[0,1])
    return dict(geo_4nn_recall=recall,terrain_rank_r=r,terrain_pairs=int(use.sum()))

def collect():
    lock=frozen_check()
    n=RUN/"restricted/NATIVE_SESSION.json"
    need(n.is_file(),"WAITING_FOR_NATIVE_TERMINAL_EXECUTION")
    session=read(n)
    need(session["run_id"]==RUN.name and session["status"]!="RUN_STARTED","Native session incomplete")
    dest=RUN/"native_summary"
    if (dest/"G20_FROZEN_NUMBERS.json").is_file():
        old=read(dest/"G20_FROZEN_NUMBERS.json")
        need(old["native_session_sha256"]==sha(n) and all(sha(dest/k)==v for k,v in old["file_sha256"].items()),"Existing recovery differs")
        print("G20_FROZEN_NUMBERS_REUSE")
        return
    work=RUN/"native_summary_staging"
    work.mkdir(mode=0o700)
    metric=common.legacy(G12,"evaluate_g11")
    rows=[];bands=[];diagnostics=[];paired=[];losses=[]
    for fold in FOLDS:
        if session["folds"].get(fold,{}).get("status")!="PASS_EXECUTED":
            continue
        d,old=fold_paths(fold)
        q=RUN/"restricted"/fold
        rec=read(q/"MANIFEST.json")
        need(sha(q/"MANIFEST.json")==session["folds"][fold]["receipt_sha256"] and rec["optimizer_updates"]==60
             and sha(q/"PREDICTIONS.npz")==rec["prediction_sha256"] and sha(q/"VARIANCE_AUX.pt")==rec["checkpoint_sha256"]
             and sha(q/"LOSS.csv")==rec["loss_log_sha256"],"Native results fail byte closure")
        a,binding=common.load_fold(G12,fold)
        need(binding["processed_sha256"]==lock["folds"][fold]["input_sha256"],"Fold input changed before recovery")
        p=a["phase"]
        prior=read(d/"MANIFEST.json")["baselines"]
        update_log=csvread(q/"LOSS.csv")
        need(len(update_log)==60 and all(int(x["step"])==j for j,x in enumerate(update_log,1)),"Recovery update log mismatch")
        losses.extend(dict(fold=fold,arm="VARIANCE_AUX",**r) for r in update_log)
        losses.extend(dict(fold=fold,arm="CONTROL",step=x["step"],mse=x["loss"],elapsed_seconds=x["elapsed_seconds"]) for x in csvread(old[2]))
        for arm,path in (("CONTROL",old[-1]),("VARIANCE_AUX",q/"PREDICTIONS.npz")):
            with np.load(path,allow_pickle=False) as z:
                need(np.array_equal(z["xy"],a["xy"][p]) and np.array_equal(z["y"],a["y"][p]),"Heldout pair mismatch")
                for mode in base.MODES:
                    m=base.metrics(z[mode+"_pred"],a["y"][p].astype(float),a["yscale"],metric)
                    row=dict(fold=fold,arm=arm,context=mode,n=int(p.sum()),raw_mse=m["mse"],raw_mae=m["mae"],
                             scaled_mse=m["fold_scaled_mse"],scaled_mae=m["fold_scaled_mae"])
                    rows.append(row)
                    for i,band in enumerate(base.BANDS):
                        bands.append(dict(fold=fold,arm=arm,context=mode,n=int(p.sum()),band=band,
                                          raw_mse=m["band_mse"][i],raw_mae=m["band_mae"][i],
                                          scaled_mse=m["band_scaled_mse"][i],scaled_mae=m["band_scaled_mae"][i]))
                    zz=z[mode+"_latent"]
                    r=rank(zz)
                    diagnostics.append(dict(fold=fold,arm=arm,context=mode,**r,
                                            **geo(zz,a["xy"][p],a["x"][p,0,:13],r["collapse"])))
        for name in ("train_mean","visible_mean","geo_k8_two_group"):
            m=prior[name]
            rows.append(dict(fold=fold,arm=name,context="REFERENCE",n=int(p.sum()),raw_mse=m["mse"],raw_mae=m["mae"],
                             scaled_mse=m["fold_scaled_mse"],scaled_mae=m["fold_scaled_mae"]))
            for i,band in enumerate(base.BANDS):
                bands.append(dict(fold=fold,arm=name,context="REFERENCE",n=int(p.sum()),band=band,
                                  raw_mse=m["band_mse"][i],raw_mae=m["band_mae"][i],
                                  scaled_mse=m["band_scaled_mse"][i],scaled_mae=m["band_scaled_mae"][i]))
        old,new=[next(r for r in rows if r["fold"]==fold and r["context"]==base.GEO and r["arm"]==arm)
                 for arm in ("CONTROL","VARIANCE_AUX")]
        a1,a2=[next(r for r in diagnostics if r["fold"]==fold and r["context"]==base.GEO and r["arm"]==arm)
               for arm in ("CONTROL","VARIANCE_AUX")]
        raw=new["raw_mse"]/old["raw_mse"]-1
        scaled=new["scaled_mse"]/old["scaled_mse"]-1
        paired.append(dict(fold=fold,n=old["n"],rank_control=a1["effective_rank"],rank_aux=a2["effective_rank"],
                           rank_gain=a2["effective_rank"]-a1["effective_rank"],raw_mse_cost=raw,scaled_mse_cost=scaled,
                           raw_mae_cost=new["raw_mae"]/old["raw_mae"]-1,scaled_mae_cost=new["scaled_mae"]/old["scaled_mae"]-1,
                           pc1_delta=a2["pc1"]-a1["pc1"],
                           knn_recall_delta=None if a1["geo_4nn_recall"] is None or a2["geo_4nn_recall"] is None else a2["geo_4nn_recall"]-a1["geo_4nn_recall"],
                           terrain_r_delta=None if a1["terrain_rank_r"] is None or a2["terrain_rank_r"] is None else a2["terrain_rank_r"]-a1["terrain_rank_r"],
                           warning=raw>.05 or scaled>.05))
    for name,records in (("SCORES",rows),("BANDS",bands),("LATENT",diagnostics),("PAIRED_GEO",paired),("LOSS",losses)):
        csvwrite(work/f"G20_{name}.csv",records)
    candidate=len(paired)==3 and sum(r["rank_gain"]>0 for r in paired)>=2 and not any(r["warning"] for r in paired)
    result=dict(run_id=RUN.name,frozen_at=stamp(),native_session_sha256=sha(n),native=session,
                paired=paired,descriptive_decision="DESCRIPTIVE_RANK_GAIN_WITH_BOUNDED_PREDICTION_COST" if candidate else
                ("CRITERION_NOT_MET" if len(paired)==3 else "HOLD_INCOMPLETE_PAIRED_COMPARISON"),
                new_control_updates=0,independent_boundary="INDEPENDENT_REFERENCE_UNAVAILABLE",landscape_accuracy="NOT_TESTED",
                knowledge_core_used=False,file_sha256={f.name:sha(f) for f in sorted(work.glob("*.csv"))})
    write(work/"G20_FROZEN_NUMBERS.json",result)
    need(not dest.exists(),"Summary destination already exists")
    work.rename(dest)
    print("G20_FROZEN_NUMBERS",result["descriptive_decision"])

if __name__=="__main__":
    os.umask(0o077)
    raise SystemExit({"freeze":freeze,"native":native,"collect":collect}[sys.argv[1]]())
