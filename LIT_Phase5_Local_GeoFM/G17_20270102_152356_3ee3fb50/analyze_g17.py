"""G17 read-only NumPy/SciPy interpretation. A never accesses Knowledge Core."""
import argparse
import csv
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np
import scipy
from scipy.spatial.distance import pdist, squareform
from scipy.stats import rankdata, spearmanr


def check(ok,msg):
    if not ok: raise ValueError(msg)


def sha(p):
    with p.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()


def read(p):
    return json.loads(p.read_text())


def stamp():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def output(p,value):
    with p.open("x") as f:
        json.dump(value,f,ensure_ascii=False,allow_nan=False,indent=2)
        f.write("\n")


def writecsv(p,rows):
    cols=list(dict.fromkeys(k for r in rows for k in r))
    with p.open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def load_arrays(root):
    s=root/"safe"
    plan=read(s/"G17_ANALYSIS_PROTOCOL.json")
    proof=read(s/"G17_PROTOCOL_RECEIPT.json")
    check(sha(s/"G17_ANALYSIS_PROTOCOL.json")==proof["sha256"],"G17 protocol changed")
    base=root.parent.parent
    g=base/"LIT_Phase5_G16_Runs"
    up=plan["upstream"]
    c=g/up["g16c"]
    d=g/up["g16d_archive"]
    native=c/"restricted/G16D_derived_product_tile_v01"
    manifest=read(d/"safe/G16D_ARCHIVE_MANIFEST.json")
    receipt=read(d/"qa/G16D_REMOTE_READBACK.json")
    check(manifest["archive_status"]=="LOCAL_ONLY_REMOTE_NOT_VERIFIED"
          and receipt["archive_status"]=="ARCHIVE_PASS" and receipt["github_main_verified"],"G16D archive evidence")
    remote={x["path"].split("/")[-1]:x for x in receipt["github_readback"]}
    for n in ("G16D_ARCHIVE_MANIFEST.json","G16D_OVERLAP_AGGREGATES.csv"):
        check(remote[n]["byte_content_equal"] and remote[n]["local_sha256"]==sha(d/"safe"/n),"G16D published SHA mismatch")
    for n,expected in manifest["source_private_hashes"].items():
        path=native/n
        check(path.is_file() and not path.is_symlink() and path.stat().st_mode&0o077==0
              and sha(path)==expected,"G16D private fingerprint mismatch: "+n)
    i=read(native/"MODEL_INPUT_QA.json"); j=read(native/"INFERENCE_RESULT.json")
    expected=plan["scope"]
    a12=read(base/"LIT_Phase5_G12_Runs"/up["g12"]/"restricted/Q1/native_v1/MANIFEST.json")
    a13=read(base/"LIT_Phase5_G13_Runs"/up["g13"]/"safe/G13_RUN_MANIFEST.json")
    a15=read(base/"LIT_Phase5_G15_Runs"/up["g15"]/"safe/G15_RUN_MANIFEST.json")
    g14=read(base/"LIT_Phase5_G14_Runs"/up["g14"]/"safe/G14_RUN_MANIFEST.json")
    v13=next(x for x in a13["analysis"]["checkpoint_provenance"] if x["fold"]==expected["fold"] and x["arm"]==expected["arm"])
    v15=next(x for x in a15["inherited_checkpoint_provenance"] if x["fold"]==expected["fold"] and x["arm"]==expected["arm"])
    check(i["fold"]==j["fold"]==expected["fold"] and i["arm"]==j["arm"]==expected["arm"]
          and i["status"]=="MODEL_INPUT_PASS" and j["status"]=="TILE_OVERLAP_PASS"
          and i["union_centers"]==96 and i["overlap_centers"]==j["overlap_cells"]==32
          and j["contexts"]==3 and j["all_pass"]
          and i["new_optimizer_updates"]==j["new_optimizer_updates"]==0 and j["device"]=="mps"
          and i["checkpoint_sha256"]==a12["arms"][expected["arm"]]["checkpoint_sha256"]==v13["recorded_checkpoint_sha256"]
          and v13==v15 and g14["state"]=="INDEPENDENT_REFERENCE_UNAVAILABLE","G16D model, scope or upstream binding")
    check(i["private_input_sha256"]==manifest["source_private_hashes"]["PRIVATE_INPUT_TILES.npz"],"Input receipt SHA")
    sel=c/"restricted/TILE_SELECTION.json"
    check(sha(sel)==i["selection_sha256"]==read(c/"safe/G16C_RUN_MANIFEST.json")["private_selection_sha256"],"Tile selection SHA")
    selection=read(sel)
    ar,ac=selection["window_a_rc"]; br,bc=selection["window_b_rc"]
    check(br==ar and bc==ac+4,"G16D tile layout mismatch")
    a=[(r,k) for r in range(ar,ar+8) for k in range(ac,ac+8)]
    b=[(r,k) for r in range(br,br+8) for k in range(bc,bc+8)]
    centers=sorted(set(a)|set(b))
    check(len(centers)==96 and len(set(a)&set(b))==32,"G16D unique center key mismatch")
    lut={v:k for k,v in enumerate(centers)}
    idx=[[lut[u] for u in w] for w in (a,b)]
    with np.load(native/"PRIVATE_INPUT_TILES.npz",allow_pickle=False) as raw:
        x=raw["union_x"]; use=raw["union_mask"]
        check(x.shape==(96,13,36) and use.shape==(96,13) and use.dtype==bool
              and np.array_equal(raw["norm_types"],[0]+[1]*4+[2]*3+[3]*3+[4]*2)
              and use[:,:5].all() and not use[:,11:].any() and np.isfinite(x).all() and not x[~use].any(),"Input schema")
        for letter,k in zip(("a","b"),idx):
            check(np.array_equal(raw[letter+"_x"],x[k]) and np.array_equal(raw[letter+"_mask"],use[k]),
                  "Saved tile input alignment failed")
    modes=expected["contexts"]
    with np.load(native/"PRIVATE_TILE_EMBEDDINGS.npz",allow_pickle=False) as raw:
        z={m:raw["union_"+m] for m in modes}
        for name,m in z.items():
            check(m.shape==(96,64) and m.dtype==np.float32 and np.isfinite(m).all(),"Invalid saved latent")
            for letter,k in zip(("a","b"),idx):
                check(np.array_equal(raw[letter+"_"+name],m[k]),"Saved latent tile-to-union values differ")
    return plan,proof,np.asarray(centers,dtype=int),z,x,use,manifest


def spatial_geometry(rc):
    ia,ib=np.triu_indices(len(rc),1)
    d=pdist(rc)*10
    near=d==10
    graph=squareform(near)
    local=rc-rc.min(0)
    block=(local[:,0]//4)*3+local[:,1]//4
    bins=np.select([near,d<=20,d<=40,d<=60],[0,1,2,3],default=4)
    seam=near & (local[ia,0]==local[ib,0]) & np.isin(local[ia,1],[3,7])
    ordinary=near & (local[ia,0]==local[ib,0]) & ~seam
    return ia,ib,d,near,graph,local,block,bins,seam,ordinary


DISTANCE_NAMES=["10","10_20","20_40","40_60","over60"]


def nn(d):
    w=squareform(d);np.fill_diagonal(w,np.inf)
    return np.argsort(w,axis=1,kind="stable")[:,:4]


def jaccard(a,b):
    i=(a[:,:,None]==b[:,None,:]).any(2).sum(1)
    return float(np.mean(i/(8-i)))


def rho(a,b):
    if np.ptp(a)>0 and np.ptp(b)>0:
        return float(spearmanr(a,b).statistic)
    return None


def null_summary(values,obs,prefix):
    return {prefix+"_mean":float(np.mean(values)),prefix+"_p025":float(np.quantile(values,.025)),
            prefix+"_p975":float(np.quantile(values,.975)),
            prefix+"_fraction_at_least_observed":float((1+(values>=obs).sum())/(len(values)+1))}


def dist_stats(x,prefix):
    if not len(x): return {}
    return {prefix+"_p10":float(np.quantile(x,.1)),prefix+"_median":float(np.median(x)),
            prefix+"_p90":float(np.quantile(x,.9))}


def pca(x):
    z=x.astype(np.float64)-x.mean(axis=0,dtype=np.float64)
    _,s,v=np.linalg.svd(z,full_matrices=False)
    v=v*np.where(v[np.arange(len(v)),np.abs(v).argmax(1)]>=0,1,-1)[:,None]
    return z,s,v


def stage_a(root):
    started=time.perf_counter();start=stamp()
    plan,proof,rc,z,_,_,manifest=load_arrays(root)
    aa,bb,gd,near,graph,local,block,bins,seam,horiz=spatial_geometry(rc)
    rng=np.random.default_rng(171702)
    permutations=np.stack([rng.permutation(len(rc)) for _ in range(999)])
    pa,pb=permutations[:,aa[near]],permutations[:,bb[near]]
    report=[];dist_rows=[];spectra=[];coarse=[];all_private={"row_col":rc}
    pool={}
    for m,raw in z.items():
        zz,ss,v=pca(raw)
        lam=ss**2
        shape=dict(context=m,n=96,dimensions=64,centered_total_variance=float(lam.sum()/95))
        dd=pdist(zz)
        if lam.sum()<=1e-14:
            report.append(dict(**shape,status="COLLAPSED",effective_rank=0))
            for j in range(64):spectra.append(dict(context=m,pc=j+1,status="COLLAPSED",variance_share=None,cumulative=None))
            for name in DISTANCE_NAMES:dist_rows.append(dict(context=m,distance_band_m=name,status="COLLAPSED"))
            continue
        ev=lam/lam.sum()
        rank=float(np.exp(-np.sum(ev[ev>0]*np.log(ev[ev>0]))))
        pc=zz@v[:3].T
        anchors=nn(dd)
        absd=dd/np.sqrt(np.mean(dd**2))
        cos=pdist(zz,metric="cosine")
        for j,e in enumerate(ev):
            spectra.append(dict(context=m,pc=j+1,status="MEASURED",variance_share=float(e),cumulative=float(ev[:j+1].sum())))
        for j,name in enumerate(DISTANCE_NAMES):
            mask=bins==j
            dist_rows.append(dict(context=m,distance_band_m=name,status="MEASURED",n_pairs=int(mask.sum()),
                                  **dist_stats(absd[mask],"rms_euclidean"),
                                  **dist_stats(cos[mask & np.isfinite(cos)],"centered_cosine_distance")))
        pc1=pc[:,0]
        # For an undirected rook graph, the factor of two cancels in Moran's I.
        factor=len(rc)/(near.sum()*np.square(pc1).sum())
        moran=float(factor*np.dot(pc1[aa[near]],pc1[bb[near]]))
        moran_null=factor*np.sum(pc1[pa]*pc1[pb],axis=1)
        hit=float(graph[np.arange(len(rc))[:,None],anchors].mean())
        hit_null=graph[permutations[:,:,None],permutations[:,anchors]].mean(axis=(1,2))
        align=[]; sub=[]
        for b in np.unique(block):
            _,_,vd=pca(raw[block!=b])
            align.append(abs(float(v[0]@vd[0])))
            sub.append(float(np.linalg.svd(v[:3]@vd[:3].T,compute_uv=False).min()))
        local_gradient=(squareform(absd)*graph).sum(1)/graph.sum(1)
        report.append(dict(**shape,status="MEASURED",effective_rank=rank,pc1_share=float(ev[0]),
                        pc2_cumulative=float(ev[:2].sum()),pc3_cumulative=float(ev[:3].sum()),pc10_cumulative=float(ev[:10].sum()),
                        moran_pc1=moran,**null_summary(moran_null,moran,"moran_null"),
                        hit_10m_in_latent_4nn=hit,**null_summary(hit_null,hit,"hit_null"),
                        pca3_knn_jaccard=jaccard(anchors,nn(pdist(pc))),
                        pca3_pair_distance_spearman=rho(dd,pdist(pc)),pc1_min_block_alignment=min(align),
                        pc3_min_block_subspace_cosine=min(sub),near_median=float(np.median(absd[near])),
                        far_median=float(np.median(absd[gd>60])),
                        seam_horizontal_pairs=int(seam.sum()),other_horizontal_pairs=int(horiz.sum()),
                        seam_median=float(np.median(absd[seam])),other_horizontal_median=float(np.median(absd[horiz])),
                        **dist_stats(local_gradient,"per_center_edge")))
        grouped=pc/pc.std(0)
        for value in range(6):
            mask=block==value
            coarse.append(dict(context=m,relative_block_row=int(value//3),relative_block_col=int(value%3),n=int(mask.sum()),
                               pc1_mean_sd=float(grouped[mask,0].mean()),pc2_mean_sd=float(grouped[mask,1].mean()),
                               pc3_mean_sd=float(grouped[mask,2].mean()),edge_mean_rms=float(local_gradient[mask].mean())))
        all_private[m+"_pca"]=pc
        all_private[m+"_local_gradient"]=local_gradient
        pool[m]=(dd,anchors)
    keys=list(pool)
    cross=[]
    for i,a in enumerate(keys):
        for b in keys[i+1:]:
            cross.append(dict(context_a=a,context_b=b,distance_rank_rho=rho(pool[a][0],pool[b][0]),
                              knn4_jaccard=jaccard(pool[a][1],pool[b][1])))
    for n,rows in [("G17A_CONDITIONS.csv",report),("G17A_PCA_SPECTRUM.csv",spectra),
                   ("G17A_DISTANCE_BANDS.csv",dist_rows),("G17A_COARSE_BLOCKS.csv",coarse),("G17A_CROSS_CONTEXT.csv",cross)]:
        writecsv(root/"safe"/n,rows)
    with (root/"restricted/G17A_PRIVATE_PCA.npz").open("xb") as f:np.savez_compressed(f,**all_private)
    output(root/"safe/G17A_LOCK.json",dict(run_id=plan["run_id"],protocol_sha256=proof["sha256"],start=start,end=stamp(),
        seconds=round(time.perf_counter()-started,6),stage="FROZEN_BEFORE_POSTHOC_KNOWLEDGE",n=96,input_slots=[13,36],
        latents=3,g16d_sha=manifest["source_private_hashes"],source_checkpoint_loaded=False,
        unique_cells_validated=True,exact_a_b_subset_of_union=True,full_grid_inference=0,
        measured_sha256={p.name:sha(p) for p in sorted((root/"safe").glob("G17A_*.csv"))}))
    print("G17-A PASS: 96 centers, 3 saved conditions, frozen aggregate statistics")


def field_scale(v):
    w=v.astype(float)-v.mean(0,dtype=float)
    s=w.std(0)
    w=w[:,s>1e-12]
    if not w.shape[1]:return None
    return pdist(w/s[s>1e-12])/np.sqrt(w.shape[1])


def object_summary(x,use,low,high):
    applied=use[:,low:high]
    count=applied.sum(1)
    result=np.where(applied[...,None],x[:,low:high,:7],0).sum(1)/np.maximum(count[:,None],1)
    return np.column_stack((count,result))


def aligned_rank_dist(v,groups):
    r=rankdata(v)
    for group in np.unique(groups):
        ids=groups==group
        r[ids]-=r[ids].mean()
    return r


def stage_b(root):
    start=time.perf_counter()
    lock=read(root/"safe/G17A_LOCK.json")
    check(lock["stage"]=="FROZEN_BEFORE_POSTHOC_KNOWLEDGE"
          and all(sha(root/"safe"/name)==fp for name,fp in lock["measured_sha256"].items()),"A-stage lock changed")
    _,_,rc,z,x,use,_=load_arrays(root)
    _,_,d,near,_,_,_,bins,_,_=spatial_geometry(rc)
    fields={"TERRAIN13":x[:,0,:13],"S2_4_NEIGHBOR_10_BAND":x[:,1:5,:10].reshape(len(x),-1),
            "H27_BUILDING":object_summary(x,use,5,8),"FUDE2021_PARCEL":object_summary(x,use,8,11)}
    rows=[]
    for m,latent in z.items():
        ld=pdist(latent)
        for name,f in fields.items():
            fd=field_scale(f)
            check(fd is not None,"Input group has no spatial variation")
            if not np.ptp(ld):
                rows.append(dict(context=m,factor=name,status="LATENT_COLLAPSED"))
                continue
            r1,r2=aligned_rank_dist(ld,bins),aligned_rank_dist(fd,bins)
            adjusted=float(np.corrcoef(r1,r2)[0,1]) if np.ptp(r1) and np.ptp(r2) else None
            rows.append(dict(context=m,factor=name,status="EXPLORATORY_INPUT_ASSOCIATION",pairs=len(d),
                             spearman_all=rho(ld,fd),distance_bin_centered_rank_r=adjusted,
                             spearman_10m=rho(ld[near],fd[near]),pairs_10m=int(near.sum()),
                             same_input_origin=True,independent_label=False))
    writecsv(root/"safe/G17B_INPUT_ASSOCIATIONS.csv",rows)
    output(root/"safe/G17B_RUN_RECEIPT.json",dict(status="EXPLORATORY_NOT_TESTED",g17a_lock_sha=sha(root/"safe/G17A_LOCK.json"),
                                                 seconds=round(time.perf_counter()-start,6),knowledge_injection=False,
                                                 train_or_infer_calls=0))
    print("G17-B measured exploratory input associations after G17-A lock")


if __name__=="__main__":
    os.umask(0o077)
    parser=argparse.ArgumentParser()
    parser.add_argument("root",type=Path)
    parser.add_argument("stage",choices=["A","B"])
    arg=parser.parse_args()
    {"A":stage_a,"B":stage_b}[arg.stage](arg.root.resolve())
