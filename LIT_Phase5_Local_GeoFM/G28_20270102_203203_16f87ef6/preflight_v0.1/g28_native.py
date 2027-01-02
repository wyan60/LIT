"""Native-only bounded MPS inference with archived and batch/overlap parity gates."""
from pathlib import Path
import os,sys,platform,time
import numpy as np
from g28_prepare import RUN,S,P,sha,read,write,require,stamp,save

def lock_check():
    lock=read(S/"EXECUTION_LOCK.json")
    require(lock["run_id"]==RUN.name,"foreign execution lock")
    for n,h in lock["files"].items():require(sha(S/n)==h,"changed execution artifact "+n)
    p=read(S/"G28_PREPARED_MANIFEST.json")
    for n,k in (("PREPARED.npz","prepared_sha256"),("SOURCE_LOCK.json","source_lock_sha256"),
                ("PARITY_REFERENCE.npz","parity_reference_sha256")):
        require(sha(P/n)==p[k],"changed private preflight artifact "+n)
    for n,h in read(P/"SOURCE_LOCK.json")["selected_source_hashes"].items():
        require(sha(Path(n))==h,"changed selected source "+Path(n).name)
    return p

def matching(a,b):
    a,b=a.astype(float),b.astype(float)
    diff=float(np.max(abs(a-b)))
    cos=float(np.max(1-np.sum(a*b,1)/(np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1))))
    return dict(max_abs_diff=diff,max_cosine_distance=cos,
                passed=bool(np.allclose(a,b,atol=3e-5,rtol=2e-5) and cos<=1e-6))
def atomic(path,value):
    tmp=path.with_suffix(".tmp")
    write(tmp,value);os.replace(tmp,path)
def run():
    require(not os.environ.get("CODEX_SANDBOX"),"WAITING_NATIVE_EXECUTION")
    require(os.environ.get("PYTORCH_ENABLE_MPS_FALLBACK","0")=="0","CPU fallback forbidden")
    os.umask(0o077)
    src=lock_check()
    import torch
    require(platform.machine()=="arm64" and torch.__version__=="2.16.0" and torch.backends.mps.is_available(),"Native Mac MPS environment mismatch")
    q12=RUN.parent.parent/"LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01"
    sys.path.insert(0,str(q12/"safe"))
    import g12_common
    import train_g12
    encoder=g12_common.legacy(q12,"model_g11").Encoder
    ck=q12/"restricted/Q1/native_v1/TWO_GROUP_SIMULTANEOUS.pt"
    require(sha(ck)==src["checkpoint_sha256"],"checkpoint byte identity")
    pack=torch.load(ck,map_location="cpu",weights_only=True)
    require(pack["fold"]=="Q1" and pack["architecture"]=="64D/2layers/4heads" and pack["group_count"]==2 and
            pack["preregistration_sha256"]==g12_common.read_lock(q12)[1]["sha256"],"checkpoint architecture or binding")
    net=encoder();net.load_state_dict(pack["model_state"],strict=True)
    net.requires_grad_(False).to("mps").eval()
    out=P/"native";out.mkdir(mode=0o700,exist_ok=True)
    mf=out/"SESSION.json"
    state=read(mf) if mf.exists() else dict(run_id=RUN.name,state="RUN_STARTED",checkpoint_sha256=sha(ck),
      prepared_sha256=src["prepared_sha256"],optimizer_updates=0,new_forwards=0,completed_chunks={},start=stamp(),
      runtime={"device":"mps","torch":torch.__version__,"python":platform.python_version()},lineage="fixated single Q1")
    require(state["run_id"]==RUN.name and state["checkpoint_sha256"]==sha(ck) and
            state["prepared_sha256"]==src["prepared_sha256"],"resume state binding")
    if not mf.exists():write(mf,state)
    elif state["state"]=="PASS_MPS_DENSE":
        for n,v in state["completed_chunks"].items():require(sha(out/n)==v["sha256"],"completed chunk changed")
        return
    with np.load(P/"PREPARED.npz",allow_pickle=False) as f:
        X=f["x"];U=f["use"]; typ=f["types"]; uid=f["uid"];geo=f["geo"]
        ia,ib,iu=(f["parity_"+n] for n in ("A","B","union"))
    types=torch.tensor(typ.tolist(),dtype=torch.long,device="mps")
    def forward(rows,visible,batch):
        result=[]
        with torch.inference_mode():
            for i in range(0,len(rows),batch):
                ix=rows[i:i+batch]; m=(U if visible else geo)[ix]
                x=torch.tensor(np.where(m[...,None],X[ix],0).tolist(),dtype=torch.float32,device="mps")
                t=torch.tensor(m.tolist(),dtype=torch.bool,device="mps")
                _,z=net(x,types,t)
                state["new_forwards"]+=1
                require(z.device.type=="mps" and z.shape==(len(ix),64) and torch.isfinite(z).all().item(),"non-finite MPS result")
                result.append(z.detach().cpu().numpy().astype(np.float32))
        torch.mps.synchronize()
        return np.concatenate(result)
    if "parity" not in state:
        checks=[]
        try:
            common,ai,bi=np.intersect1d(ia,ib,return_indices=True)
            require(len(common)==32,"overlap size")
            with np.load(P/"PARITY_REFERENCE.npz",allow_pickle=False) as old:
                for visible,tag in ((False,"TARGET_HIDDEN_GEO_CONTEXT"),(True,"VISIBLE_NEIGHBOR")):
                    pred={n:forward(ix,visible,16) for n,ix in (("a",ia),("b",ib),("union",iu))}
                    for n in pred:
                        checks.append(dict(mode=tag,test="archived_"+n,**matching(pred[n],old[n+"_"+tag])))
                    checks.append(dict(mode=tag,test="overlap_32",**matching(pred["a"][ai],pred["b"][bi])))
                    for size in (128,256,512):
                        ix=np.resize(iu,size)
                        tic=time.perf_counter();z=forward(ix,visible,size)
                        checks.append(dict(mode=tag,test="batch_"+str(size),seconds=time.perf_counter()-tic,
                                           mps_allocated_bytes=int(torch.mps.driver_allocated_memory()),**matching(z[:96],pred["union"])))
            require(all(v["passed"] for v in checks),"native overlap/archived parity failed")
        except Exception as e:
            state.update(state="HOLD_NATIVE_PARITY",parity_attempt=checks,error=type(e).__name__)
            atomic(mf,state);raise
        state["parity"]=checks;state["state"]="PARITY_PASS";atomic(mf,state)
    for i in range(0,len(X),4096):
        j=min(i+4096,len(X));rows=np.arange(i,j);n=f"chunk_{i:06d}.npz"; internal=out/n
        if n in state["completed_chunks"]:
            require(sha(internal)==state["completed_chunks"][n]["sha256"],"chunk SHA")
            continue
        require(not internal.exists(),"uncommitted chunk present")
        tic=time.perf_counter();before=state["new_forwards"]
        try:
            primary=forward(rows,False,128)
            secondary=forward(rows,True,128)
            save(internal,uid=uid[rows],geo=primary,visible=secondary)
        except Exception as e:
            state.update(state="HOLD_PARTIAL_MPS",error=type(e).__name__,attempted_chunk=i)
            atomic(mf,state);raise
        state["completed_chunks"][n]=dict(start=i,stop=j,n=j-i,sha256=sha(internal),
            forward_calls=state["new_forwards"]-before,seconds=time.perf_counter()-tic)
        state["state"]="IN_PROGRESS";atomic(mf,state)
    state.update(state="PASS_MPS_DENSE",end=stamp(),centers=len(uid),modes=["geo","visible"])
    atomic(mf,state)
    print("G28 PASS_MPS_DENSE",len(uid),state["new_forwards"],flush=True)

if __name__=="__main__":run()
