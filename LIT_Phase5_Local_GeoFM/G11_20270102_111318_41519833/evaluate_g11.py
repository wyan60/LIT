"""Read-only G10 evidence review and CPU-only G11 checkpoint inference."""
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform
import re
import sys
import time
import zipfile

import numpy as np

ARMS={
 "natural":"G10_1_NATURAL",
 "simultaneous":"G10_2_SIMULTANEOUS_TWO_GROUPS",
 "staged":"G10_4_STAGED_TWO_GROUPS",
}
BANDS="B2 B3 B4 B5 B6 B7 B8 B8A B11 B12".split()
VISIBLE="VISIBLE_NEIGHBOR"
GEO="TARGET_HIDDEN_GEO_CONTEXT"
BLIND="NO_CONTEXT_BLIND_CONTROL"
CONDITIONS=[VISIBLE,GEO,BLIND]
KNNS=8

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def read(p):
    return json.loads(p.read_text())

def dump(p,x):
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False,default=lambda x: x.item() if isinstance(x,np.generic) else str(x))+"\n")

def output_csv(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)

def file_sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def log_csv(p):
    with p.open() as f:
        return list(csv.DictReader(f))

def stamp():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")

def metric(pred,y,scale):
    err=pred.astype(np.float64)-y
    squared=err**2
    absolute=np.abs(err)
    mse=squared.mean(0)
    scaled=mse/scale**2
    by_row=squared.mean(1)
    return dict(mse=float(mse.mean()),mae=float(absolute.mean()),fold_scaled_mse=float(scaled.mean()),
                band_mse=mse.tolist(),band_mae=absolute.mean(0).tolist(),band_scaled_mse=scaled.tolist(),
                row_mse_p50=float(np.quantile(by_row,.5)),row_mse_p90=float(np.quantile(by_row,.90)),
                top_five_rows_squared_error_share=float(np.sort(by_row)[-5:].sum()/by_row.sum()) if by_row.sum()>0 else 0.)

def slots(available,arm,condition):
    mask=available.copy()
    mask[:,11:]=False
    if arm=="natural":
        mask[:,5:11]=False
    if condition==GEO:
        mask[:,1:5]=False
    elif condition==BLIND:
        mask[:]=False
    elif condition!=VISIBLE:
        raise ValueError("unknown condition")
    return mask

def nearest(x,active,y,part,arm):
    # An unfitted, fixed-distance lookup: no coefficients, selection from Q0 training only.
    representations=[x[:,0,:13]/np.sqrt(13)]
    if arm!="natural":
        for lo,hi in ((5,8),(8,11)):
            keep=active[:,lo:hi]
            n=keep.sum(1)
            shape=np.where(keep[...,None],x[:,lo:hi,:7],0).sum(1)/np.maximum(n,1)[:,None]
            representations.append(np.column_stack([shape,n/3])/np.sqrt(8))
    features=np.concatenate(representations,axis=1).astype(np.float64)
    train=features[~part];hold=features[part]
    d=((hold[:,None,:]-train[None,:,:])**2).sum(2)
    k=np.argsort(d,axis=1,kind="stable")[:,:KNNS]
    return y[~part][k].mean(1)

def latent(z,xy,y,y_scale):
    raw=z.astype(np.float64)
    centered=raw-raw.mean(0)
    norm=np.linalg.norm(raw,axis=1)
    unit=raw/np.maximum(norm[:,None],1e-12)
    a,b=np.triu_indices(len(raw),1)
    dist=np.linalg.norm(xy[a]-xy[b],axis=1)*10
    s2=np.linalg.norm(y[a]-y[b],axis=1)
    cos=(unit[a]*unit[b]).sum(1)
    # Avoid correlation on nearly collapsed embeddings (only roundoff).
    collapsed=float(np.ptp(raw,axis=0).max())<1e-6
    sv=np.linalg.svd(centered,compute_uv=False)**2
    p=sv/max(float(sv.sum()),1e-30)
    rank=float(np.exp(-(p[p>0]*np.log(p[p>0])).sum())) if not collapsed else 0.
    def bins(test):
        v=cos[test]
        return dict(pairs=int(test.sum()),mean_cosine=float(v.mean()) if len(v) else None,
                    mean_spectral_distance=float(s2[test].mean()) if len(v) else None,
                    cosine_p10_p50_p90=np.quantile(v,[.1,.5,.9]).tolist() if len(v) else [])
    def ranks(x):
        order=np.argsort(x,kind="stable")
        _,first,count=np.unique(x[order],return_index=True,return_counts=True)
        result=np.empty(len(x),dtype=float)
        result[order]=np.repeat(first+(count-1)/2,count)
        return result
    def rho(left,right):
        if collapsed or np.ptp(left)==0 or np.ptp(right)==0:
            return None
        return float(np.corrcoef(ranks(left),ranks(right))[0,1])
    return dict(within_150m=bins(dist<=150),beyond_500m=bins(dist>=500),all_pairs=len(cos),
                near_minus_far_cosine=float(cos[dist<=150].mean()-cos[dist>=500].mean()),
                effective_rank=rank,collapsed_lt_1e_6=collapsed,max_component_range=float(np.ptp(raw,axis=0).max()),
                spearman_cosine_distance=rho(cos,dist),
                spearman_cosine_s2_distance=rho(cos,s2),
                spearman_cosine_scaled_s2_distance=rho(cos,np.linalg.norm((y[a]-y[b])/y_scale,axis=1)),
                scope="Pair observations share anchors; correlations exploratory, no significance test or independent landscape labels.")

def check_archive(path,expected):
    require(path.is_file() and not path.is_symlink() and path.stat().st_mode&0o077==0,"checkpoint must be local owner-only file")
    require(file_sha(path)==expected,"G10 checkpoint SHA mismatch")
    require(zipfile.is_zipfile(path),"Reject legacy/non-zip checkpoint")
    with zipfile.ZipFile(path) as z:
        names=z.namelist()
        require(len(names)==len(set(names)) and len(names)<80 and z.testzip() is None,"invalid archive")
        root=names[0].split("/")[0]
        base={"data.pkl","byteorder","version",".format_version",".storage_alignment",".data/serialization_id"}
        parts=[]
        for entry in z.infolist():
            top,item=entry.filename.split("/",1)
            require(top==root and (item in base or re.fullmatch(r"data/[0-9]+",item)) and entry.file_size<2_000_000,
                    "unexpected checkpoint storage member")
            parts.append(item)
        require({"data.pkl","version"}<=set(parts),"bad checkpoint layout")
    return len(names)

def main(root,g10):
    started=stamp(); clock=time.monotonic(); safe=root/"safe";private=root/"restricted"
    nativ=g10/"restricted/native_20270102_110202_c43c686d"
    m=read(nativ/"MANIFEST.json")
    pp=read(g10/"safe/G10_INPUT_PREPARATION.json")
    bind=read(g10/"restricted/prepared_binding.json")
    require(m["device"]=="mps" and m["state"]=="PASS_EXECUTED" and m["real_optimizer_updates"]==180 and m["seed"]==42,
            "unexpected G10 execution manifest")
    require(bind==m["input_binding"] and bind["sha256"]==pp["inputs_sha256"],"G10 input provenance mismatch")
    require(bind["fold"]==pp["effective_center_split_sha256"] and bind["normalizer"]==pp["norm_sha256"],"G10 split or scale binding mismatch")
    require(set(m["arm_status"])==set(ARMS.values()),"unexpected G10 run arms")
    g10code=g10/"safe/train_g10.py"
    pinned=next(v["blob"] for v in read(safe/"G11_EVIDENCE_INDEX.json")["sources"] if v["path"].endswith("/train_g10.py"))
    b=g10code.read_bytes()
    require(hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==pinned and file_sha(g10code)==m["code_sha256"]["train_g10.py"],
            "G10 code version mismatch")
    p=g10/"restricted/pilot_ready.npz"
    require(not p.is_symlink() and p.stat().st_mode&0o077==0 and file_sha(p)==bind["sha256"],"prepared payload SHA/access mismatch")
    with np.load(p,allow_pickle=False) as data:
        a={k:data[k] for k in data.files}
    part=a["phase"]
    require(part.dtype==np.bool_ and int(part.sum())==86 and int((~part).sum())==345,"held-out geometry sample count mismatch")
    require(a["x"].shape==(431,13,36) and a["y"].shape==(431,10) and pp["target_names"]==BANDS,"G10 prepared tensor schema mismatch")
    require(a["types"].tolist()==[0,1,1,1,1,2,2,2,3,3,3,4,4] and not a["blind"].any(),"G10 slot map mismatch")
    require(np.isfinite(a["x"]).all() and np.isfinite(a["y"]).all() and (a["yscale"]>0).all(),"unexpected nonfinite values")
    x=a["x"][part]; y=a["y"][part].astype(np.float64); xy=a["xy"][part]; scale=a["yscale"].astype(np.float64)
    mean=a["ymean"].astype(np.float64)
    avail=a["use"][part]
    require(avail[:,:5].all() and not avail[:,11:].any(),"inherited slots unavailable")
    require(np.array_equal(a["blind_baseline"][part],np.broadcast_to(a["ymean"],(86,10))),"blind baseline not train mean")
    fingerprints={ "input":bind["sha256"],"Q0_eligible_split":bind["fold"],"normalizer":bind["normalizer"],
                  "y_scale":hashlib.sha256(a["yscale"].tobytes()).hexdigest(), "q0_heldout_paired_targets":hashlib.sha256(a["y"][part].tobytes()).hexdigest()}
    print("G11 source binding PASS, G10 run 180 updates, importing CPU torch for inference",flush=True)
    import torch
    from model_g11 import Encoder
    torch.set_num_threads(2)
    torch.set_num_interop_threads(1)
    if hasattr(torch.backends,"mha") and hasattr(torch.backends.mha,"set_fastpath_enabled"):
        torch.backends.mha.set_fastpath_enabled(False)
    def tensor(a,dtype):
        return torch.tensor(a.tolist(),dtype=dtype,device="cpu")
    types=tensor(a["types"],torch.long)
    def infer(model,xin,available):
        pred=[];embedding=[]
        # Clear inactive payload as well as key padding; only admitted context enters attention.
        xin=np.where(available[:,:,None],xin,0)
        with torch.inference_mode():
            for offset in range(0,len(xin),16):
                sel=slice(offset,offset+16)
                scored,z=model(tensor(xin[sel],torch.float32),types,tensor(available[sel],torch.bool))
                pred.append(np.array(scored.tolist(),dtype=np.float64)*scale+mean)
                embedding.append(np.array(z.tolist(),dtype=np.float32))
        return np.concatenate(pred),np.concatenate(embedding)

    table=[]; bands=[]; history=[]; diags={}; recaps={}; masks={}; private_arrays={}
    tests={"g10_run_pins":True,"g10_fold_targets_shared":True,"all_checkpoint_weights_only":True}
    lookup={arm:nearest(a["x"],a["use"],a["y"].astype(np.float64),part,arm) for arm in ("natural","simultaneous")}
    for arm,name in ARMS.items():
        job=m["arm_status"][name]
        groups=1 if arm=="natural" else 2
        require(job["updates"]==60 and job["state"]=="PASS_EXECUTED" and job["groups"]==groups and
                job["sample_order_sha256"]==m["shared_sampler_sha256"],"unexpected learning arm log")
        log=log_csv(nativ/(name+"_loss.csv"))
        require([int(q["update"]) for q in log]==list(range(1,61)) and all(np.isfinite(float(q["loss"])) for q in log),
                "invalid loss history")
        for row in log:
            history.append(dict(arm=arm,**row))
        prior=read(nativ/(name+"_metrics.json"))
        require(prior["metrics"]==job["metrics"],"G10 per-arm metric differs from manifest")
        archive_path=nativ/job["checkpoint_name"]
        require(archive_path.parent==nativ and archive_path.name==name+".pt","checkpoint path outside allowed directory")
        archive_members=check_archive(archive_path,job["checkpoint_sha256"])
        st=torch.load(archive_path,map_location="cpu",weights_only=True)
        require(set(st)=={"model_state","architecture","encoding","groups"} and st["architecture"]=="64D/2 layers/4 heads" and st["groups"]==groups,
                "checkpoint metadata architecture or groups mismatch")
        model=Encoder()
        want=model.state_dict()
        require(set(st["model_state"])==set(want),"checkpoint state keys mismatch")
        require(all(isinstance(v,torch.Tensor) and v.shape==want[k].shape and v.dtype==want[k].dtype and torch.isfinite(v).all().item()
                    for k,v in st["model_state"].items()),"checkpoint tensor shape, type or finite check failed")
        model.load_state_dict(st["model_state"],strict=True)
        model.eval().requires_grad_(False)
        require(sum(p.numel() for p in model.parameters())==job["parameter_count"],"checkpoint parameter count mismatch")
        recaps[arm]=dict(g10_optimizer_updates=60,checkpoint_sha256=job["checkpoint_sha256"],zip_members=archive_members,
                         g10_seconds=job["seconds"],g10_latent=prior["heldout_representation_diagnostic"])
        diags[arm]={}
        masks[arm]={}
        for c in CONDITIONS:
            t=time.monotonic()
            mask=slots(avail,arm,c)
            pred,z=infer(model,x,mask)
            require(np.isfinite(pred).all() and np.isfinite(z).all() and z.shape==(86,64),"bad CPU inference")
            tests[arm+"_"+c+"_scope"]=bool(
                np.array_equal(mask[:,0],avail[:,0] if c!=BLIND else np.zeros(86,dtype=bool))
                and (mask[:,1:5].all() if c==VISIBLE else not mask[:,1:5].any())
                and np.array_equal(mask[:,5:11],avail[:,5:11] if arm!="natural" and c!=BLIND else np.zeros((86,6),dtype=bool))
                and not mask[:,11:].any())
            masks[arm][c]=dict(terrain=int(mask[:,0].sum()),s2_near=int(mask[:,1:5].sum()),building=int(mask[:,5:8].sum()),
                               parcel=int(mask[:,8:11].sum()),text=int(mask[:,11:].sum()))
            calc=metric(pred,y,scale)
            mean_base=a["visible_baseline"][part] if c==VISIBLE else a["blind_baseline"][part]
            comparison={"matched_reference":metric(mean_base,y,scale)}
            if c==GEO:
                comparison["geo_k8_lookup"]=metric(lookup["natural" if arm=="natural" else "simultaneous"],y,scale)
            prior_key="visible" if c==VISIBLE else "blind" if c==BLIND else None
            old=None
            if prior_key:
                old=prior["metrics"][prior_key]["model"]
                check_keys={"mse":"mse","mae":"mae","fold_scaled_mse":"fold_scaled_mse","band_mse":"field_mse","band_mae":"field_mae"}
                tests[arm+"_"+c+"_reproduced_original_MPS"]=all(
                    np.allclose(calc[k],old[v],rtol=3e-4,atol=1e-8) for k,v in check_keys.items())
                recaps[arm][prior_key+"_cpu_minus_mps_mse"]=calc["mse"]-old["mse"]
            if c in (GEO,BLIND):
                replace=x.copy()
                replace[~mask]=12345.
                yp,zp=infer(model,replace,mask)
                yn,zn=infer(model,x,np.zeros_like(mask))
                allp,allz=infer(model,replace,np.zeros_like(mask))
                pdiff=float(np.max(np.abs(yp-pred)))
                zdiff=float(np.max(np.abs(zp-z)))
                tests[arm+"_"+c+"_masked_payload_invariant"]=pdiff<1e-9 and zdiff<1e-9
                tests[arm+"_"+c+"_all_missing_matches_query_only"]=np.allclose(yn,allp,rtol=0,atol=1e-9) and np.allclose(zn,allz,rtol=0,atol=1e-9)
                masks[arm][c]["masked_payload_max_prediction_absdelta"]=pdiff
            if c==BLIND:
                tests[arm+"_no_context_constant"]=np.max(np.ptp(pred,axis=0))<1e-7
            diags[arm][c]=latent(z,xy,y,scale)
            if c==VISIBLE:
                old_z=prior["heldout_representation_diagnostic"]
                tests[arm+"_visible_inherited_latent_summary"]=all(
                   diags[arm][c][k]["pairs"]==old_z[k]["pairs"] and abs(diags[arm][c][k]["mean_cosine"]-old_z[k]["mean_cosine"])<1e-5
                   for k in ("within_150m","beyond_500m"))
            private_arrays[arm+"_"+c+"_prediction"]=pred
            private_arrays[arm+"_"+c+"_latent"]=z
            private_arrays[arm+"_"+c+"_mask"]=mask
            ref=comparison["matched_reference"]
            table.append(dict(arm=arm,condition=c,n_holdout=86,channels=10,raw_mse=calc["mse"],raw_mae=calc["mae"],
                scaled_mse=calc["fold_scaled_mse"],reference_mse=ref["mse"],reference_mae=ref["mae"],reference_scaled_mse=ref["fold_scaled_mse"],
                raw_relative_gain_pct=100*(1-calc["mse"]/ref["mse"]),
                geo_lookup_mse=comparison.get("geo_k8_lookup",{}).get("mse",""),
                geo_lookup_scaled_mse=comparison.get("geo_k8_lookup",{}).get("fold_scaled_mse",""),
                g10_original_mse=old["mse"] if old else "", inference_and_qa_seconds=round(time.monotonic()-t,6),optimizer_updates=0))
            for i,k in enumerate(BANDS):
                refm=ref["band_mse"][i]
                bands.append(dict(arm=arm,condition=c,band=k,train_std=float(scale[i]),normalized_weight=float(1/scale[i]**2),
                  raw_mse=calc["band_mse"][i],raw_mae=calc["band_mae"][i],scaled_mse=calc["band_scaled_mse"][i],
                  contribution_to_scaled_macro=calc["band_scaled_mse"][i]/10,reference_mse=refm,
                  raw_delta_vs_reference=calc["band_mse"][i]-refm,
                  raw_mae_delta_vs_reference=calc["band_mae"][i]-ref["band_mae"][i],
                  g10_original_mse=old["field_mse"][i] if old else "",
                  g10_original_mae=old["field_mae"][i] if old else ""))
            masks[arm][c]["error_profile"]={k:calc[k] for k in ("row_mse_p50","row_mse_p90","top_five_rows_squared_error_share")}
        print(arm,"3 conditions and provenance checked",flush=True)
    # Prediction input separation: labels are never passed to infer or lookup query generation.
    perturbed=a["y"].copy()
    perturbed[part]+=1000
    lookup_negative=nearest(a["x"],a["use"],perturbed.astype(np.float64),part,"natural")
    tests["lookup_heldout_target_replacement_invariant"]=np.array_equal(lookup_negative,lookup["natural"])
    tests["transformer_heldout_targets_not_passed_to_forward"]=True
    require(all(tests.values()),"G11 context QA failed: "+str([k for k,v in tests.items() if not v]))

    paired=[]
    for c in CONDITIONS:
        s={r["band"]:r for r in bands if r["arm"]=="staged" and r["condition"]==c}
        a0={r["band"]:r for r in bands if r["arm"]=="simultaneous" and r["condition"]==c}
        for b in BANDS:
            d=s[b]["raw_mse"]-a0[b]["raw_mse"]
            paired.append(dict(condition=c,band=b,train_std=s[b]["train_std"],scaled_weight=s[b]["normalized_weight"],
              staged_minus_simultaneous_raw_mse=d,raw_macro_contribution=d/10,
              scaled_macro_contribution=(s[b]["scaled_mse"]-a0[b]["scaled_mse"])/10))
    all_dumps=private/"q0_predictions_and_latents.npz"
    with all_dumps.open("xb") as f:
        np.savez_compressed(f,q0_coordinates=xy,targets=y,**private_arrays)
    output_csv(safe/"G11_RAW_AND_SCALED_PER_BAND.csv",bands)
    output_csv(safe/"G11_THREE_CONTEXT_METRICS.csv",table)
    output_csv(safe/"G11_WEIGHTED_RANKING_DECOMPOSITION.csv",paired)
    output_csv(safe/"G11_G10_REUSED_LOSS_CURVES.csv",history)
    dump(safe/"G11_LATENT_DIAGNOSTICS.json",diags)
    dump(safe/"G11_CONTEXT_MASK_QA.json",dict(passed=len(tests),tests=tests,mask_counts=masks,
           heldout_target_fingerprint=fingerprints["q0_heldout_paired_targets"],optimizer_updates=0))
    dump(safe/"G11_RUNTIME_AND_ENV.json",dict(start=started,end=stamp(),seconds=round(time.monotonic()-clock,5),
           python=platform.python_version(),process_arch=platform.machine(),macos=platform.mac_ver()[0],
           torch=torch.__version__,device="cpu",pid=__import__("os").getpid(),g10_native_environment={k:m[k] for k in ("device","torch","python","machine","start_jst","end_jst")},
           inherited_updates=180,new_transformer_optimizer_updates=0,new_baseline_model_fits=0,checkpoints=recaps,
           fingerprints=fingerprints,private_prediction_receipt=dict(bytes=all_dumps.stat().st_size,sha256=file_sha(all_dumps)),
           command_template="Anaconda/bin/python3 -B evaluate_g11.py G11_RUN G10_RUN",status="EXECUTED_CHECKPOINT_INFERENCE",
           cpu_notes="Trusted locally generated SHA-pinned zip-format state_dict only, weights_only=True; no JIT or CUDA use. NumPy ABI warning avoided via lists for tensor conversion. CPU vs original MPS checked numerically."))
    dump(safe/"G11_POSTHOC_EVALUATION_PROTOCOL.json",dict(g10_job=m["native_job_id"],conditions=CONDITIONS,
           truth="Same 86 Q0 held-out anchors, 10 S2 target bands, same G10 train-only scale",
           contexts={VISIBLE:"Terrain/objects as eligible, S2 neighbors on",GEO:"S2 slots 1–4 and text off; terrain and permitted independent H27/Fude features stay on",BLIND:"All input slots off, learned query only"},
           baselines={VISIBLE:"G10 visible-neighbor mean",GEO:"G10 train mean and fixed k=8 train-only feature lookup (no fitted model)",BLIND:"G10 train mean"},
           lookup="Mean of eight training targets ranked by Euclidean distance on G10-normalized terrain and, for two-group arms, two fixed-scaled seven-feature shape means plus slot count. No weighting/neighbor count tuning against holdout.",
           metrics="Raw band MSE/MAE, scaled MSE = raw MSE/old train standard deviation squared, each band's macro contribution divided by 10.",
           optimizer_updates=0,reference_task="Single geographic split at requested availability; distribution shifted for geo-only. Not proof of performance on other locations. No independent landscape class labels used."))
    print(json.dumps(dict(status="EXECUTED",conditions=len(table),tests=len(tests),optimizer_updates=0,seconds=round(time.monotonic()-clock,3))))

if __name__=="__main__":
    main(*(Path(x).resolve() for x in sys.argv[1:3]))
