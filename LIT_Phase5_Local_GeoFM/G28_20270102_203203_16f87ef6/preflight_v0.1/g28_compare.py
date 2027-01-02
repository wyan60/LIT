"""Identical-cell PCA for prepared input sources and, when verified, native outputs."""
import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.spatial.distance import pdist,squareform
from scipy.stats import spearmanr
from g28_prepare import RUN,S,P,sha,read,write,csvwrite,save,stamp,require

def fit(mat,policy):
    x=mat.astype(float);x-=x.mean(0)
    if policy=="ZSCORE":
        sd=x.std(0)
        x=np.divide(x,sd,out=np.zeros_like(x),where=sd>1e-8)
    v,u=np.linalg.eigh(x.T@x/(len(x)-1))
    v=np.clip(v[::-1],0,None);u=u[:,::-1]
    require(v.sum()>1e-14,"collapsed source")
    signs=np.sign(u[np.argmax(abs(u),axis=0),np.arange(len(v))]);u*=signs
    ratio=v/v.sum()
    score=x@u[:,:3];np.testing.assert_allclose(np.var(score,axis=0,ddof=1),v[:3],rtol=1e-8,atol=1e-12)
    positive=ratio[ratio>0]
    return x,score,v,ratio,float(np.exp(-np.sum(positive*np.log(positive))))

def rgb(s):
    q=np.quantile(s,[.02,.98],axis=0,method="linear")
    m=np.max(abs(q),axis=0)
    u=np.clip(np.divide(s,m,out=np.zeros_like(s),where=m>0),-1,1)
    return np.rint(127.5*(u+1)).astype(np.uint8),m,u

def collect():
    folder=P/"native"
    session=read(folder/"SESSION.json"); prep=read(S/"G28_PREPARED_MANIFEST.json")
    require(session["state"]=="PASS_MPS_DENSE" and session["prepared_sha256"]==prep["prepared_sha256"] and session["checkpoint_sha256"]==prep["checkpoint_sha256"]
            and session["optimizer_updates"]==0 and all(p["passed"] for p in session["parity"]),"No verified native session")
    all_u=[];geo=[];visible=[]
    for n,h in sorted(session["completed_chunks"].items()):
        f=folder/n;require(sha(f)==h["sha256"],"Native chunk SHA")
        with np.load(f,allow_pickle=False) as a:
            require(a["geo"].shape==a["visible"].shape==(h["n"],64) and len(a["uid"])==h["n"],"Native batch shape")
            all_u.append(a["uid"]);geo.append(a["geo"]);visible.append(a["visible"])
    return np.concatenate(all_u),np.concatenate(geo),np.concatenate(visible),session

def main(native):
    p=read(S/"G28_PREPARED_MANIFEST.json")
    require(sha(P/"PREPARED.npz")==p["prepared_sha256"],"Prepared input changed")
    stats=RUN/("native_results" if native else "preliminary")
    closed=P/("native_maps" if native else "preliminary_maps")
    stats.mkdir();closed.mkdir(mode=0o700)
    with np.load(P/"PREPARED.npz",allow_pickle=False) as a:
        uid=a["uid"]; src={"S2_10B":a["s2"],"AE_RAW64":a["ae"]}; shape=tuple(a["shape"]); tx=a["grid_transform"]
        common=np.isfinite(src["S2_10B"]).all(1)&np.isfinite(src["AE_RAW64"]).all(1)&a["ae_valid"]
        safe=a["heldout_safe"].ravel()[uid];tag=a["fold_tag"].ravel()[uid]
        ro=a["roi"];eligible=a["eligible"];heldout=a["heldout_safe"];tr=a["train_overlap"]
    ses=None
    if native:
        actual,prim,sec,ses=collect()
        require(np.array_equal(actual,uid) and ses["centers"]==len(uid),"Cannot join native results by UID")
        require(np.isfinite(prim).all() and np.isfinite(sec).all(),"Nonfinite native result")
        src.update(GEO_Q1=prim,VISIBLE_Q1=sec)
        save(closed/"PRIVATE_64D.npz",uid=uid,geo=prim,visible=sec,affine=tx,roi=ro,eligible=eligible,
             heldout_safe=heldout,train_context=tr,fold_tag=tag,checkpoint_sha256=np.array(p["checkpoint_sha256"]))
    require(common.any(),"No common supported cells")
    summaries=[];components=[];geography=[];blocks=[];grids={}
    for population,mask in (("DENSE_COMMON",common),("HELDOUT_SAFE",common&safe),
                            ("Q1_TRAIN",common&(tag==1)),("Q1_HELDOUT",common&(tag==2)),("Q1_PURGE",common&(tag==3))):
        ids=uid[mask]; rc=np.stack(np.unravel_index(ids,shape),axis=1)
        if len(ids)<64:continue
        rng=np.random.default_rng(280102)
        pick=np.sort(rng.choice(len(ids),min(1024,len(ids)),replace=False))
        dates=pdist(rc[pick])*10
        ai,bi=np.triu_indices(len(pick),1)
        def neighbor(d):
            m=squareform(d);np.fill_diagonal(m,np.inf)
            return np.argsort(m,axis=1,kind="stable")[:,:4]
        for origin,arr in src.items():
            for policy in ("CENTER","ZSCORE"):
                x,sc,v,ratio,rank=fit(arr[mask],policy)
                name=f"{population}_{origin}_{policy}"
                color,l,u=rgb(sc)
                summaries.append(dict(population=population,origin=origin,policy=policy,n=len(ids),n_dims=x.shape[1],
                      effective_rank=rank,pc1_pct=100*ratio[0],pc3_cumulative_pct=100*ratio[:3].sum(),residual_pc4plus_pct=100*ratio[3:].sum()))
                components.extend(dict(population=population,origin=origin,policy=policy,n=len(ids),pc=i+1,
                                       eigenvalue=v[i],share=ratio[i],cumulative=ratio[:i+1].sum(),
                                       pca_rgb_extent=l[i] if i<3 else "") for i in range(10))
                d=pdist(x[pick]);e=pdist(sc[pick])
                old,new=neighbor(d),neighbor(e)
                agree=float(np.mean([len(set(a)&set(b))/4 for a,b in zip(old,new)]))
                # True 10m adjacency on all eligible cells, no missing-fill.
                idx=np.full(np.prod(shape),-1,dtype=int);idx[ids]=np.arange(len(ids))
                ah=np.flatnonzero((rc[:,1]+1)<shape[1]);av=np.flatnonzero((rc[:,0]+1)<shape[0])
                ends=np.r_[idx[ids[ah]+1],idx[ids[av]+shape[1]]]
                begins=np.r_[ah,av];good=ends!=-1
                edge=np.linalg.norm(x[begins[good]]-x[ends[good]],axis=1)
                for label,q in (("LE100",dates<=100),("100_TO_500",(dates>100)&(dates<=500)),("GT500",dates>500)):
                    geography.append(dict(population=population,origin=origin,policy=policy,band=label,pairs=int(q.sum()),
                        sampled_distance_median=float(np.median(d[q])) if q.any() else "",
                        pca3_distance_rank_r=float(spearmanr(d,e).statistic),pca3_distance_4nn_retained=agree,
                        rook_edges=int(good.sum()),rook_median=float(np.median(edge)) if len(edge) else ""))
                if population in ("DENSE_COMMON","HELDOUT_SAFE"):
                    grids[name+"_uid"]=ids;grids[name+"_rgb"]=color;grids[name+"_pc"]=u.astype(np.float32)
                if population=="DENSE_COMMON":
                    for br in (0,1):
                        for bc in (0,1):
                            keep=(rc[:,0]>=shape[0]//2)==bool(br)
                            keep&=(rc[:,1]>=shape[1]//2)==bool(bc)
                            n=int(keep.sum())
                            if n<max(64,x.shape[1]+1):continue
                            _,_,_,bpr,brank=fit(arr[mask][keep],policy)
                            blocks.append(dict(origin=origin,policy=policy,block=f"Q{2*br+bc}",n=n,
                                effective_rank=brank,pc3_pct=100*bpr[:3].sum()))
    csvwrite(stats/"PCA_SUMMARY.csv",summaries);csvwrite(stats/"PCA_VARIANCE.csv",components)
    csvwrite(stats/"SPATIAL_DIAGNOSTICS.csv",geography);csvwrite(stats/"BLOCK_SENSITIVITY.csv",blocks)
    save(closed/"PRIVATE_PCA_MAPS.npz",shape=np.asarray(shape),affine=tx,roi=ro,eligible=eligible,heldout_safe=heldout,train_context=tr,**grids)
    write(stats/"COMPARISON_MANIFEST.json",dict(run_id=RUN.name,scope="COMPLETE_SAME_CELL" if native else "PROSPECTIVE_COMMON_SUPPORT_S2_AE_ONLY",
        current_sources=list(src),centers=int(common.sum()),heldout_safe_n=int((common&safe).sum()),
        native_comparison=bool(native),mps_forwards=ses["new_forwards"] if native else 0,
        prepared_sha256=sha(P/"PREPARED.npz"),session_sha256=sha(P/"native/SESSION.json") if native else None,
        frozen_at=stamp(),landscape_accuracy="NOT_TESTED",formal_adoption="HOLD",
        csv_sha256={q.name:sha(q) for q in stats.glob("*.csv")}))
    print("G28",read(stats/"COMPARISON_MANIFEST.json")["scope"],int(common.sum()))
if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--native",action="store_true");main(q.parse_args().native)
