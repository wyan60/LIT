"""Read-only diagnosis of frozen G12 tensors and archived metrics. No Torch or optimizer."""
import csv
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import sys
import time

import numpy as np
from scipy.stats import spearmanr

FOLDS=("Q1","Q2","Q3")
ARMS=("NATURAL_ONLY","TWO_GROUP_SIMULTANEOUS","TWO_GROUP_STAGED")
CONTEXTS=("VISIBLE_NEIGHBOR","TARGET_HIDDEN_GEO_CONTEXT","NO_CONTEXT_BLIND_CONTROL")
GEO=CONTEXTS[1]
CUTS=[(0,150),(150,300),(300,500),(500,750),(750,1000),(1000,np.inf)]
BANDS="B2 B3 B4 B5 B6 B7 B8 B8A B11 B12".split()

def check(ok,msg):
    if not ok:
        raise ValueError(msg)

def read(p):
    return json.loads(p.read_text())

def readcsv(p):
    with p.open() as f:
        return list(csv.DictReader(f))

def dump(p,d):
    p.write_text(json.dumps(d,indent=2,ensure_ascii=False,allow_nan=False)+"\n")

def csvout(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def val(v):
    return float(v) if v is not None and v!="" else None

def mean(a):
    return float(np.mean(a)) if len(a) else None

def q(a,p):
    return float(np.quantile(a,p)) if len(a) else None

def rho(a,b):
    if len(a)<3 or np.ptp(a)<1e-12 or np.ptp(b)<1e-12:
        return None
    return float(spearmanr(a,b).statistic)

def geometry(xy):
    a,b=np.triu_indices(len(xy),1)
    dist=np.linalg.norm(xy[a]-xy[b],axis=1)*10
    sq=((xy[:,None,:]-xy[None,:,:])**2).sum(2).astype(float)
    np.fill_diagonal(sq,np.inf)
    near=np.argsort(sq,axis=1,kind="stable")[:,:4]
    graph=np.zeros(sq.shape,dtype=bool)
    graph[np.arange(len(xy))[:,None],near]=True
    graph=graph|graph.T
    return a,b,dist,near,graph

def factor(z):
    centered=z.astype(float)-z.mean(0,dtype=float)
    u,s,v=np.linalg.svd(centered,full_matrices=False)
    collapse=bool(np.ptp(z,axis=0).max()<1e-6)
    energy=s**2
    share=energy/energy.sum() if not collapse else np.zeros_like(energy)
    ss=share[share>0]
    rank=float(np.exp(-(ss*np.log(ss)).sum())) if not collapse else 0.0
    sign=np.sign(v[np.arange(len(s)),np.abs(v).argmax(1)])
    scores=(u[:,:3]*s[:3])*sign[:3] if not collapse else np.zeros((len(z),3))
    return centered,share,rank,scores,collapse

def moran(scores,graph):
    c=scores-scores.mean()
    v=c@c
    return float(len(c)/graph.sum()*((graph@c)@c)/v) if v>1e-12 else None

def source_stats(x,use):
    def obj(low,high):
        mask=use[:,low:high]
        n=mask.sum(1)
        shape=np.where(mask[...,None],x[:,low:high,:7],0).sum(1)/np.maximum(n,1)[:,None]
        return shape,n
    return x[:,0,:13],*obj(5,8),*obj(8,11)

def filtered_rows(path):
    r=readcsv(path)
    check(len(r)==27 and {x["fold"] for x in r}==set(FOLDS),"bad G12 cross-fold model table")
    check(len({(x["fold"],x["arm"],x["context"]) for x in r})==27,"duplicate G12 result rows")
    return r

def main(root,g12):
    start=datetime.now().astimezone().isoformat(timespec="milliseconds")
    clock=time.monotonic();safe=root/"safe";private=root/"restricted"
    source=g12/"restricted"
    ag=source/"G12_NATIVE_AGGREGATES"
    diag=read(ag/"G12_REPLICATION_SUMMARY.json")
    check(diag["completed_folds"]==list(FOLDS) and diag["new_updates_count_from_completed_folds"]==540,
          "G12 completed runs different from G13 scope")
    records=filtered_rows(ag/"G12_CROSS_FOLD_MODEL_METRICS.csv")
    bands=readcsv(ag/"G12_CROSS_FOLD_PER_BAND.csv")
    paired=readcsv(ag/"G12_GEO_PAIRED_DIFFERENCES.csv")
    check(len(bands)==270 and len({(b["fold"],b["arm"],b["context"],b["band"]) for b in bands})==270
          and {b["band"] for b in bands}==set(BANDS),"band result shape mismatch")
    fold_result={ (r["fold"],r["arm"],r["context"]):r for r in records }
    existing_sources={p.name:sha(p) for p in (ag/"G12_REPLICATION_SUMMARY.json",ag/"G12_CROSS_FOLD_MODEL_METRICS.csv",
                                              ag/"G12_CROSS_FOLD_PER_BAND.csv",ag/"G12_GEO_PAIRED_DIFFERENCES.csv")}
    out=[];rankout=[];distout=[];spatial=[];abd=[];coarse=[];pcrows=[];novrows=[];mrefs=[]
    archived_pca_count=0
    plots={}
    for fold in FOLDS:
        g=source/fold/"native_v1"
        m=read(g/"MANIFEST.json")
        e=read(source/fold/"G12_FOLD_BINDING.json")
        check(m["fold"]==fold and m["status"]=="PASS_EXECUTED" and m["device"]=="mps" and m["optimizer_updates"]==180,
              "native fold record mismatch")
        check(m["input_sha256"]==e["processed_sha256"] and m["normalizer_sha256"]==e["normalizer_sha256"] and m["preregistration_sha256"]==e["preregistration_sha256"],
              "native/prepared binding mismatch")
        with np.load(source/fold/"prepared.npz",allow_pickle=False) as p:
            phase=p["phase"]
            xy=p["xy"][phase]
            yt=p["y"][phase]
            x=p["x"][phase]
            use=p["use"][phase]
        n=len(xy)
        check(n==m["coverage"]["heldout"]["eligible"] and x.shape==(n,13,36) and yt.shape==(n,10) and np.isfinite(x).all(),
              "native heldout data schema mismatch")
        check(len(set(map(tuple,xy)))==n and (xy%10==0).all(),"unexpected held-out anchor grid")
        a,b,dist,near,graph=geometry(xy)
        check((dist>0).all(),"duplicate location in geometry")
        adjacency=np.isclose(dist,100)
        sources=source_stats(x,use)
        terrain,hsh,hct,fsh,fct=sources
        td=np.linalg.norm(terrain[a]-terrain[b],axis=1)
        hd=(hct[a]>0)!=(hct[b]>0)
        fd=(fct[a]>0)!=(fct[b]>0)
        hshape=np.linalg.norm(hsh[a]-hsh[b],axis=1)
        fshape=np.linalg.norm(fsh[a]-fsh[b],axis=1)
        maps=[]
        # Source-safe coverage only: 4x4 normalized to each sampled envelope, not to original coordinates.
        minimum=xy.min(0)
        dims=xy.max(0)-minimum+1
        bins=((xy-minimum)*4//dims).clip(0,3)
        hist=np.zeros((4,4),dtype=int)
        np.add.at(hist,(bins[:,0],bins[:,1]),1)
        for i in range(4):
            for j in range(4):
                count=int(hist[i,j])
                coarse.append(dict(fold=fold,row_bin=i,col_bin=j,count=count if count>=3 else "",status="DISPLAY" if count>=3 else "SUPPRESSED_LT3"))
        for arm in ARMS:
            arm_rec=m["arms"][arm]
            check(arm_rec["updates"]==60 and arm_rec["status"]=="PASS_EXECUTED","non-complete G12 arm")
            ck=g/arm_rec["checkpoint_name"]
            check(ck.is_file() and ck.parent==g and ck.stat().st_mode&0o077==0,"checkpoint is not a registered private file")
            check(len(arm_rec["checkpoint_sha256"])==64,"missing checkpoint provenance")
            mrefs.append(dict(fold=fold,arm=arm,job_seconds=arm_rec["wall_seconds"],
                              original_updates=60,recorded_checkpoint_sha256=arm_rec["checkpoint_sha256"],
                              checkpoint_bytes_present=ck.stat().st_size,checkpoint_reopened=False,
                              prepared_binding_sha256_record=m["input_sha256"]))
            legacy=read(g/(arm+"_LATENT_AND_ABLATIONS.json"))
            with np.load(g/(arm+"_restricted_predictions.npz"),allow_pickle=False) as payload:
                check(np.array_equal(payload["xy"],xy) and np.array_equal(payload["y"],yt),"prediction/latent anchors and targets not aligned")
                for c in CONTEXTS:
                    rec=fold_result[fold,arm,c]
                    check(int(rec["n"])==n,"G12 scoring n differs from saved embeddings")
                    check(payload[c+"_pred"].shape==(n,10),"G12 saved prediction shape differs")
                    z=payload[c+"_latent"]
                    check(z.shape==(n,64) and np.isfinite(z).all(),"invalid archived latent shape or values")
                    centered,share,erank,pc,collapse=factor(z)
                    raw=legacy[c]
                    check(abs(erank-raw["effective_rank"])<2e-5 and np.allclose(share,raw["principal_component_variance_fraction"],atol=2e-6),
                          "Archived latent diagnostics not reproduced")
                    archived_pca_count+=1
                    near150=dist<=150;far500=dist>=500
                    norm=np.linalg.norm(z.astype(float),axis=1)
                    unit=z.astype(float)/np.maximum(norm[:,None],1e-12)
                    cosine=(unit[a]*unit[b]).sum(1)
                    eu=np.linalg.norm(centered[a]-centered[b],axis=1)
                    near_c=mean(cosine[near150]);far_c=mean(cosine[far500])
                    for name,count,cv in (("within_150m",int(near150.sum()),near_c),("beyond_500m",int(far500.sum()),far_c)):
                        check(raw[name]["pairs"]==count and abs(raw[name]["mean_cosine"]-cv)<2e-5,
                              "Archived distance checks disagree")
                    delta=near_c-far_c
                    e2=(eu**2).mean()
                    rankout.append(dict(fold=fold,arm=arm,context=c,n=n,effective_rank=erank,pc1_variance=float(share[0]),
                         pc3_cumulative=float(share[:3].sum()),pc10_cumulative=float(share[:10].sum()),collapsed=collapse,
                         near150_n=int(near150.sum()),far500_n=int(far500.sum()),near150_cosine=near_c,far500_cosine=far_c,near_minus_far_cosine=delta))
                    for pc_index,pct in enumerate(share,1):
                        pcrows.append(dict(fold=fold,arm=arm,context=c,component=pc_index,variance_fraction=float(pct),
                                           cumulative_fraction=float(share[:pc_index].sum()),basis="WITHIN_HELDOUT_EXPLORATORY"))
                    for lo,hi in CUTS:
                        inc=(dist>lo)&(dist<=hi)
                        distout.append(dict(fold=fold,arm=arm,context=c,bin_low_m=lo,bin_high_m=hi if np.isfinite(hi) else "",
                              pair_count=int(inc.sum()),mean_cosine=mean(cosine[inc]),mean_euclidean=mean(eu[inc]),
                              semivariance_over_all_pair_mean=float((eu[inc]**2).mean()/e2) if inc.any() and e2>1e-12 and not collapse else None))
                    local=(unit[:,None,:]*unit[near]).sum(-1).mean(1)
                    inc=adjacency
                    spatial.append(dict(fold=fold,arm=arm,context=c,n=n,adjacent_pair_n=int(inc.sum()),moran_pc1_knn4_sym=moran(pc[:,0],graph),
                         local_cosine_knn4_p10=q(local,.1),local_cosine_knn4_p50=q(local,.5),local_cosine_knn4_p90=q(local,.9),
                         r_spearman_distance_vs_euclidean=rho(dist,eu) if not collapse else None,
                         r_spearman_adjacent_terrain_vs_latent=rho(td[inc],eu[inc]) if not collapse else None,
                         r_spearman_adjacent_h27_shape_vs_latent=rho(hshape[inc],eu[inc]) if not collapse else None,
                         r_spearman_adjacent_parcel_shape_vs_latent=rho(fshape[inc],eu[inc]) if not collapse else None,
                         adjacent_terrain_high_p75_median_euclidean=q(eu[inc & (td>=np.quantile(td[inc],.75))],.5) if inc.any() and not collapse else None,
                         adjacent_terrain_low_p25_median_euclidean=q(eu[inc & (td<=np.quantile(td[inc],.25))],.5) if inc.any() and not collapse else None,
                         h27_presence_changing_n=int((inc&hd).sum()),h27_presence_same_n=int((inc&~hd).sum()),
                         h27_presence_changing_median=q(eu[inc&hd],.5) if not collapse else None,
                         h27_presence_same_median=q(eu[inc&~hd],.5) if not collapse else None,
                         parcel_presence_changing_n=int((inc&fd).sum()),parcel_presence_same_n=int((inc&~fd).sum()),
                         parcel_presence_changing_median=q(eu[inc&fd],.5) if not collapse else None,
                         parcel_presence_same_median=q(eu[inc&~fd],.5) if not collapse else None,
                         archived_spearman_cosine_s2_distance=raw["spearman_cosine_s2_distance"]))
                    ref=float(rec["reference_mse"]);err=float(rec["raw_mse"])
                    ref_s=float(rec["reference_scaled_mse"]);err_s=float(rec["scaled_mse"])
                    bb=[r for r in bands if (r["fold"],r["arm"],r["context"])==(fold,arm,c)]
                    delta_b=[float(r["band_delta"]) for r in bb]
                    k8=val(rec["lookup_mse"]);sk8=val(rec["lookup_scaled_mse"])
                    out.append(dict(fold=fold,arm=arm,context=c,n=n,raw_mse=err,scaled_mse=err_s,raw_mae=float(rec["raw_mae"]),scaled_mae=float(rec["scaled_mae"]),
                            reference_mse=ref,reference_scaled_mse=ref_s,k8_mse=k8,k8_scaled_mse=sk8,
                            gain_vs_mean_or_visible_raw=1-err/ref,gain_vs_mean_or_visible_scaled=1-err_s/ref_s,
                            gain_vs_k8_raw=1-err/k8 if k8 else None,gain_vs_k8_scaled=1-err_s/sk8 if sk8 else None,
                            bands_improved=sum(d<0 for d in delta_b),bands_worsened=sum(d>0 for d in delta_b),
                            effective_rank=erank,pc10_variance=float(share[:10].sum())))
                    if c==GEO:
                        plots[fold+"_"+arm]=dict(xy=xy.copy(),pc=pc.copy())
                        maps.append(arm)
            check(len(maps)==ARMS.index(arm)+1,"missing GEO private scores")
            full=fold_result[fold,arm,GEO]
            raw0=float(full["raw_mse"]);scaled0=float(full["scaled_mse"])
            for ab,vr in legacy["geo_inference_ablations"].items():
                m1=vr["metrics"];rep=vr["representation"]
                abd.append(dict(fold=fold,arm=arm,removed=ab,n=n,original_raw_mse=raw0,ablated_raw_mse=m1["mse"],
                     raw_mse_delta=m1["mse"]-raw0,raw_pct_delta=100*(m1["mse"]/raw0-1),
                     original_scaled_mse=scaled0,ablated_scaled_mse=m1["fold_scaled_mse"],
                     scaled_mse_delta=m1["fold_scaled_mse"]-scaled0,scaled_pct_delta=100*(m1["fold_scaled_mse"]/scaled0-1),
                     raw_mae=m1["mae"],scaled_mae=m1["fold_scaled_mae"],ablated_effective_rank=rep["effective_rank"]))
            for v in legacy.get("geo_by_terrain_novelty",[]):
                metrics=v["metrics"]
                novrows.append(dict(fold=fold,arm=arm,train_terrain_distance_bin=v["bin"],n=v["n"],
                                    raw_mse=metrics["mse"] if metrics else None,
                                    scaled_mse=metrics["fold_scaled_mse"] if metrics else None))
        print(fold,"archived arrays and six shape/source comparisons ready",flush=True)
    check(archived_pca_count==27 and len(abd)==27,"not all latent/ablation records present")
    for outname,table in [
      ("G13_SCIENCE_SUMMARY.csv",out),("G13_LATENT_RANK_CROSS_FOLD.csv",rankout),("G13_SOURCE_ABLATION_METRICS.csv",abd),
      ("G13_GEO_SPATIAL_DIAGNOSTICS.csv",spatial),("G13_DISTANCE_BINS.csv",distout),("G13_PCA_SPECTRUM.csv",pcrows),
      ("G13_COARSE_COVERAGE.csv",coarse),("G13_TERRAIN_NOVELTY.csv",novrows),("G13_G12_PER_BAND_REUSED.csv",bands),
      ("G13_G12_PAIRED_DIFFERENCES_REUSED.csv",paired)]:
        csvout(safe/outname,table)
    dump(safe/"G13_G12_FROZEN_VERDICT_REUSED.json",diag)
    pca_path=private/"heldout_pca_scores_and_anchor_indices.npz"
    with pca_path.open("xb") as f:
        np.savez_compressed(f,**{key+"_"+item:arr for key,data in plots.items() for item,arr in data.items()})
    dump(safe/"G13_RUNTIME_QA.json",dict(run_id=root.name,start_jst=start,end_jst=datetime.now().astimezone().isoformat(timespec="milliseconds"),
          seconds=round(time.monotonic()-clock,6),process_arch=__import__("platform").machine(),python=sys.version.split()[0],numpy=np.__version__,
          g12_training_updates_inherited=540,new_optimizer_updates=0,models_seen=9,checkpoint_weight_bytes_read=0,
          scope="27 saved heldout arrays and archived error/ablation metrics; PCA independently checked against saved variance and rank, no raw-source audit.",
          checks={"models_with_private_paths_and_g12_checkpoint_hash_records":9,"latent_arrays_aligned_and_pca_near_far_readback":archived_pca_count,
                  "frozen_metric_rows":27,"per_band_rows":270,"inference_ablation_records":len(abd)},
          g12_aggregate_sha256=existing_sources,checkpoint_provenance=mrefs,
          private_pca_receipt={"sha256":sha(pca_path),"bytes":pca_path.stat().st_size}))
    print(json.dumps(dict(status="PASS_DIAGNOSTICS_EXECUTED",models_seen=9,arrays=27,blocks=3,new_optimizer_updates=0,
                          seconds=round(time.monotonic()-clock,5))))

if __name__=="__main__":
    os.umask(0o077)
    main(*(Path(v).resolve() for v in sys.argv[1:3]))
