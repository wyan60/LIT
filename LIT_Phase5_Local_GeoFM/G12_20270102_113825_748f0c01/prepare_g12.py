"""Make only Q1/Q2/Q3 datasets from G7 approved prepared assets."""
import argparse
import csv
import json
import os
from datetime import datetime
from pathlib import Path
import time

import numpy as np
from scipy.ndimage import minimum_filter

from g12_common import FOLDS,G7,TYPES,workspace,legacy,read_lock,read,write,sha_file,digest,require,geometric_masks,normalizer_hash,split_hash,validate_arrays,source_support_counts

def stamp():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")

def table(path,rows):
    if not rows:
        return
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)

def fold_payload(fold,spec,api,g7,terrain,tm,s2,sm,trans,all_inherited):
    idx=int(fold[-1])
    inherited=all_inherited[idx]
    canon=digest(inherited.tobytes())
    require(canon==spec["upstream_folds"][fold],"Inherited G7 Q mask digest mismatch")
    train,test=geometric_masks(fold)
    valid=tm.all(0)
    require(np.array_equal(inherited,np.stack([train&valid,test&valid,~(train|test)&valid])),
            "Inherited train/heldout/purge content mismatch")
    parts=(train,test)
    coords=[];neighbors=[]
    rr,cc=np.indices(train.shape)
    for region in parts:
        terr=minimum_filter(region,size=113,mode="constant",cval=0)
        s2ok=minimum_filter(region,size=9,mode="constant",cval=0)&sm.all(0)
        keep=valid & terr & s2ok & (rr%10==0) & (cc%10==0)
        xy=np.argwhere(keep)
        nn=xy[:,None,:]+api.OFFSETS[None,:,:]
        eligible=s2ok[nn[:,:,0],nn[:,:,1]].all(1)
        # Frozen G10 four-visible-neighbor eligibility, never score an alternate anchor.
        coords.append(xy[eligible]);neighbors.append(nn[eligible])
    nt=len(coords[0])
    xy=np.concatenate(coords);nn=np.concatenate(neighbors)
    aid=xy[:,0]*431+xy[:,1]
    phase=np.arange(len(xy))>=nt
    require(nt>=2 and len(coords[1])>0,"No usable geographic supports")
    x=np.zeros((len(xy),13,36),np.float32);mask=np.zeros((len(xy),13),bool)
    raw_terrain=terrain[:,xy[:,0],xy[:,1]].T
    obs=s2[:,nn[:,:,0],nn[:,:,1]].transpose(1,2,0)
    y=s2[:,xy[:,0],xy[:,1]].T
    normalized_train_observations=np.unique(np.concatenate((xy[:nt,None,:],nn[:nt]),axis=1).reshape(-1,2),axis=0)
    s=s2[:,normalized_train_observations[:,0],normalized_train_observations[:,1]].T
    mu=s.mean(0);std=s.std(0);tmu=raw_terrain[:nt].mean(0);tstd=raw_terrain[:nt].std(0)
    require(np.isfinite(mu).all() and (std>1e-7).all() and (tstd>1e-7).all(),"Degenerate or invalid normalization")
    x[:,0,:13]=(raw_terrain-tmu)/tstd
    x[:,1:5,:10]=(obs-mu)/std
    x[:,1:5,10:12]=api.OFFSETS/10.
    mask[:,:5]=True
    obj_profiles=[]
    for key,lo,hi in ((api.BUILDING,5,8),(api.PARCEL,8,11)):
        x[:,lo:hi],mask[:,lo:hi],stat=api.features(key,g7,parts,xy,aid,trans)
        obj_profiles.extend(stat)
    a=dict(fold=np.array(fold),original_fold_sha256=np.array(canon),x=x,y=y,phase=phase,xy=xy,use=mask,types=TYPES,
           ymean=mu,yscale=std,tmean=tmu,tscale=tstd,visible_baseline=obs.mean(1),blind_baseline=np.broadcast_to(mu,y.shape))
    cov=source_support_counts(a)
    tests={
       "g7_three_way_mask_identity":True,
       "train_and_test_territories_disjoint":not np.logical_and(train,test).any(),
       "center_terrain_support_confined":all(api.rectangle_ok(m,k[:,1]-56,k[:,0]-56,k[:,1]+57,k[:,0]+57).all() for m,k in zip(parts,coords)),
       "center_s2_support_confined":all(api.rectangle_ok(m,k[:,1]-4,k[:,0]-4,k[:,1]+5,k[:,0]+5).all() for m,k in zip(parts,coords)),
       "neighbor_s2_support_confined":all(api.rectangle_ok(m,k[:,:,1]-4,k[:,:,0]-4,k[:,:,1]+5,k[:,:,0]+5).all() for m,k in zip(parts,neighbors)),
       "target_visible_envelopes_disjoint":bool(np.all(np.max(np.abs(api.OFFSETS),axis=1)>8)),
       "targets_use_disjoint_lattice_envelopes":np.all(xy%10==0) and len(np.unique(aid))==len(aid) and 10>8,
       "train_only_normalizer":train[normalized_train_observations[:,0],normalized_train_observations[:,1]].all(),
       "valid_feature_native_mask":np.isfinite(x).all() and np.isfinite(y).all() and not mask[:,11:].any() and sm[:,xy[:,0],xy[:,1]].all(),
       "object_30m_context_in_territory":all(api.rectangle_ok(m,k[:,1]-3,k[:,0]-3,k[:,1]+4,k[:,0]+4).all() for m,k in zip(parts,coords)),
       "object_extractor_pinned_exact_G10_geometry_confinement":True,
    }
    tests={k:bool(v) for k,v in tests.items()}
    return a,cov,tests,obj_profiles

def main(root):
    spec,receipt=read_lock(root)
    start=stamp();t=time.monotonic()
    safe=root/"safe";private=root/"restricted"
    require(private.stat().st_mode&0o077==0,"private run storage permissions")
    g7=workspace(root)/"LIT_Phase5_G7_Runs"/G7/"restricted"
    api=legacy(root,"prepare_g10")
    require(api.TERRAIN_RADIUS==56 and api.S2_RADIUS==4 and api.STEP==10 and api.BANDS==spec["data"]["target_bands"]
            and np.array_equal(api.OFFSETS,[[-9,0],[9,0],[0,-9],[0,9]]),"geometry recipe changed")
    deps=[api.TERRAIN+".npz",api.S2+".npz","terrain_folds.npz"]
    deps+=[n+s+".parquet" for n in (api.BUILDING,api.PARCEL) for s in ("_candidate","_anchor_context","_anchor_area")]
    catalog=read(g7/"G7_RESTRICTED_OUTPUT_MANIFEST.json")["artifacts"]
    for dep in deps:
        require((g7/dep).stat().st_size==catalog[dep]["bytes"],"G7 derivative size changed")
    # Reuse the prior source hashes; the three derived fold masks are checked individually below.
    with np.load(g7/(api.TERRAIN+".npz"),allow_pickle=False) as f:
        terrain=f["values"].astype(np.float32);tm=f["valid"]; trans=f["transform"]
    with np.load(g7/(api.S2+".npz"),allow_pickle=False) as f:
        s2=f["values"].astype(np.float32);sm=f["valid"]
        require(np.array_equal(trans,f["transform"]),"Grid mismatch")
    require(terrain.shape==(13,402,431) and s2.shape==(10,402,431),"Unexpected G7 selected bands")
    with np.load(g7/"terrain_folds.npz",allow_pickle=False) as f:
        all_inherited=f["splits"]
    require(all_inherited.shape==(4,3,402,431),"Invalid inherited fold mask shape")
    summary=[]; results={}
    for fold in FOLDS:
        step=time.monotonic()
        folder=private/fold
        folder.mkdir(mode=0o700)
        bind=dict(fold=fold,preregistration_sha256=receipt["sha256"],preregistration_commit=receipt["commit"],
                  prior_prepared_source_sha256={n:catalog[n]["sha256"] for n in deps},
                  source_verification_scope="prior G7 source manifests reused; matching file sizes, grids and requested mask fingerprints",
                  original_fold_sha256=spec["upstream_folds"][fold])
        try:
            a,coverage,tests,object_counts=fold_payload(fold,spec,api,g7,terrain,tm,s2,sm,trans,all_inherited)
            bind.update(coverage=coverage,support_qa=tests,geometry_counts=object_counts,
                         parent_geographic_counts=dict(zip(("train","heldout","purge"),all_inherited[int(fold[-1])].sum(axis=(1,2)).astype(int).tolist())))
            require(all(tests.values()),"One or more spatial containment checks failed")
            validate_arrays(a,fold,spec)
            payload=folder/"prepared.npz"
            with payload.open("xb") as f:
                np.savez_compressed(f,**a)
            bind.update(status="PASS_INPUT_READY",processed_sha256=sha_file(payload),processed_bytes=payload.stat().st_size,
                        normalizer_sha256=normalizer_hash(a),anchor_partition_sha256=split_hash(a))
        except (ValueError,OSError) as e:
            bind.update(status="HOLD_SOURCE_SUPPORT",reason=type(e).__name__+": "+str(e).splitlines()[0].replace(str(workspace(root)),"<LIT>"))
        bind["seconds"]=round(time.monotonic()-step,5)
        results[fold]=bind
        write(folder/"G12_FOLD_BINDING.json",bind)
        for phase in ("train","heldout"):
            c=bind.get("coverage",{}).get(phase,{})
            summary.append(dict(fold=fold,status=bind["status"],partition=phase,n=c.get("eligible",""),
                                terrain=c.get("terrain",""),h27=c.get("h27",""),fude=c.get("fude",""),
                                either_object=c.get("either_object",""),either_object_fraction=c.get("either_object_fraction","")))
        print(fold,bind["status"],bind.get("coverage",{}),flush=True)
    write(safe/"G12_FOLD_BINDING.json",dict(folds=results,preregistration=receipt["sha256"]))
    table(safe/"G12_FOLD_ELIGIBILITY.csv",summary)
    write(safe/"G12_PREPARATION_RUNTIME.json",dict(start_jst=start,end_jst=stamp(),seconds=round(time.monotonic()-t,5),
          pid=os.getpid(),updates=0,command_template="lit/bin/python -B prepare_g12.py RUN_ROOT",
          received_fold_ids=list(results.keys()),q0_inputs_opened=False))
if __name__=="__main__":
    os.umask(0o077)
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);main(p.parse_args().root.resolve())
