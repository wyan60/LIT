"""G18-2 site freeze and object/input QA. CPU only, never opens a latent array."""
import csv
from datetime import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import time

import numpy as np
import pyarrow.parquet as pq
from numpy.lib.stride_tricks import sliding_window_view
from scipy.spatial.distance import pdist


def need(ok,msg):
    if not bool(ok):raise ValueError(msg)


def sha(path):
    with path.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path,doc):
    with path.open("x") as f:
        json.dump(doc,f,ensure_ascii=False,allow_nan=False,indent=2);f.write("\n")


def csvout(path,rows):
    with path.open("x",newline="") as f:
        a=csv.DictWriter(f,fieldnames=list(rows[0]));a.writeheader();a.writerows(rows)


def now():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def mode(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    x=importlib.util.module_from_spec(spec);spec.loader.exec_module(x)
    return x


def select_windows(available):
    center=available.mean(0)
    first=int(np.argmin(np.sum((available-center)**2,axis=1)))
    chosen=[available[first]]
    for _ in range(3):
        differences=np.abs(available[:,None,:]-np.array(chosen)[None,:,:])
        reject=(differences<8).all(axis=2).any(axis=1)
        distance=differences.max(axis=2).min(axis=1).astype(float)
        distance[reject]=-1
        if distance.max()<0:break
        chosen.append(available[int(np.argmax(distance))])
    return np.array(chosen)


def descriptor(x,m):
    count=m.sum(1)
    q=np.where(m[...,None],x[...,:7],0).sum(1)/np.maximum(count[:,None],1)
    return np.column_stack((count,q))


def groups(d):
    return np.select([d==10,d<=20,d<=40,d<=60],[0,1,2,3],default=4)


def coords(origin):
    r,c=origin
    return np.asarray([(i,j) for i in range(r,r+8) for j in range(c,c+8)],dtype=np.int64)


def main(root):
    t=time.perf_counter();start=now()
    safe,private=root/"safe",root/"restricted"
    plan=read(safe/"PRE_REGISTRATION.json"); receipt=read(safe/"PRE_REGISTRATION_RECEIPT.json")
    need(sha(safe/"PRE_REGISTRATION.json")==receipt["sha256"],"G18-2 plan changed")
    ws=root.parent.parent
    prior=root.parent/plan["sites"]["candidate_preflight"]
    proof=read(prior/"safe/G18_1_PROTOCOL_RECEIPT.json")
    oldmanifest=read(prior/"safe/G18_1_RUN_MANIFEST.json")
    old=read(prior/"restricted/preflight/G18_1_PREFLIGHT.json")
    need(oldmanifest["status"]==old["status"]=="SUPPORT_POSSIBLE_PREREG_REQUIRED","G18-1 status mismatch")
    count=old["folds"]["Q3"]
    need([count["source_valid_outside_G17_halo_centers"],count["source_valid_outside_G17_halo_complete_8x8"]]
         ==plan["sites"]["recovered_candidates"],"G18-1 Q3 counts changed")
    code=prior/"safe/g18_1_site_preflight.py"
    need(sha(code)==proof["source_code_sha256"]["executed_copy"],"G18-1 support code changed")
    masks=mode(code,"g181_verified_source")
    g7=ws/"LIT_Phase5_G7_Runs"/masks.RUN_G7/"restricted"
    g12=ws/"LIT_Phase5_G12_Runs"/plan["model"]["g12_run"]
    sel_path=ws/"LIT_Phase5_G16_Runs"/masks.RUN_G16C/"restricted/TILE_SELECTION.json"
    sel=read(sel_path)
    need(sha(sel_path)==old["reference"]["g17_g16c_selection_sha256"] and sel["union_cells"]==96
         and sel["fold"]=="Q1" and sel["crs"]==32654,"G17 window receipt changed")
    p=g12/"restricted/Q3"
    bind=read(p/"G12_FOLD_BINDING.json")
    native=read(p/"native_v1/MANIFEST.json")
    need(bind["fold"]==native["fold"]=="Q3" and bind["processed_sha256"]==native["input_sha256"]
         and bind["normalizer_sha256"]==native["normalizer_sha256"] and
         native["device"]=="mps" and native["status"]=="PASS_EXECUTED","Q3 input/checkpoint binding failure")
    g7_manifest=read(g7/"G7_RESTRICTED_OUTPUT_MANIFEST.json")["artifacts"]
    source_pins=bind["prior_prepared_source_sha256"]
    for name,digest in source_pins.items():
        v=g7/name
        need(v.is_file() and not v.is_symlink() and v.stat().st_mode&0o077==0
             and v.stat().st_size==g7_manifest[name]["bytes"] and digest==g7_manifest[name]["sha256"],
             "Source/reuse pin mismatch: "+name)
    for n,digest in plan["references"]["g12_archive_code_sha256"].items():
        need(sha(g12/"safe"/n)==digest,"Frozen G12 code changed: "+n)
    sys.path.insert(0,str(g12/"safe"))
    import g12_common as common
    import train_g12 as training
    need(Path(training.__file__).resolve()==(g12/"safe/train_g12.py").resolve(),"Original G12 path mismatch")
    geo=common.geometric_masks("Q3")
    with np.load(g7/"terrain_folds.npz",allow_pickle=False) as f:splits=f["splits"][3]
    train,held,purge=splits
    need(hashlib.sha256(splits.tobytes()).hexdigest()==bind["original_fold_sha256"],"Q3 mask digest")
    with np.load(g7/"C11_Terrain_Physical13_Final10m.npz",allow_pickle=False) as f:
        terrain_ok=f["valid"].all(0)
        grid=f["transform"]
    with np.load(g7/"C11_Spectral2017_Final10m.npz",allow_pickle=False) as f:
        spec_ok=f["valid"].all(0)
        spec_grid=f["transform"]
    need(np.array_equal(grid,spec_grid) and np.array_equal(grid,sel["affine_gdal"])
         and np.array_equal(np.stack((geo[0]&terrain_ok,geo[1]&terrain_ok,~(geo[0]|geo[1])&terrain_ok)),splits),
         "Grid or Q3 valid footprint mismatch")
    r,c=sel["window_a_rc"]; y,x=np.indices(held.shape)
    dr=np.maximum(np.maximum(r-y,y-(r+7)),0);dc=np.maximum(np.maximum(c-x,x-(c+11)),0)
    prior_dist=np.maximum(dr,dc)
    admissible=masks.whole(held&terrain_ok,56)&(prior_dist>56)
    sm=masks.whole(held&spec_ok,4)
    for dr,dc in masks.OFFSETS:admissible&=masks.shift(sm,dr,dc)
    all_windows=np.argwhere(sliding_window_view(admissible,(8,8)).all(axis=(-2,-1)))
    need(int(admissible.sum())==6078 and len(all_windows)==4904,"G18-1 Q3 eligibility reconstruction differs")
    chosen=select_windows(all_windows)
    tiles=np.stack([coords(w) for w in chosen])
    need(len(np.unique(tiles.reshape(-1,2),axis=0))==len(chosen)*64,"Frozen windows share center cells")
    selection=dict(run_id=plan["run_id"],protocol_sha256=receipt["sha256"],frozen_at=now(),
                   source_window_sha256=sha(sel_path),crs_epsg=32654,affine_gdal=grid.tolist(),
                   tile_upper_left_rc=chosen.tolist(),tile_shape=[8,8],source_candidates=[6078,4904],
                   reused_q3_mask_sha256=bind["original_fold_sha256"],chosen_by="GEOMETRY_AND_DERIVED_VALIDITY_ONLY",
                   object_tables_read_before_freeze=False,latent_values_read=False)
    write(private/"TILE_SELECTION.json",selection)
    selection_sha=sha(private/"TILE_SELECTION.json")
    write(safe/"G18_2_SELECTION_LOCK.json",dict(run_id=plan["run_id"],selection_sha256=selection_sha,
         protocol_sha256=receipt["sha256"],frozen_at=selection["frozen_at"],script_sha256=sha(Path(__file__)),
         tiles=len(chosen),centers=len(chosen)*64,state="FROZEN_BEFORE_OBJECT_QA_AND_LATENT_ACCESS"))
    # Historical optimizer schedule reproduction: NumPy index draw only, no optimizer or torch.
    path=p/"prepared.npz"
    need(sha(path)==bind["processed_sha256"],"Q3 prepared SHA mismatch")
    with np.load(path,allow_pickle=False) as data:
        a={k:data[k] for k in ("xy","phase","types","ymean","yscale","tmean","tscale")}
    need(common.normalizer_hash(a)==bind["normalizer_sha256"],"Q3 train-only normalization mismatch")
    sample,schedule=training.draws(a)
    am=native["arms"][plan["model"]["arm"]]
    need(common.digest(sample.tobytes())==native["sample_order_sha256"]==am["sampler_sha256"]
         and common.digest(schedule.tobytes())==native["mask_schedule_sha256"]==am["mask_schedule_sha256"],
         "Q3 optimizer draw receipts do not match training code")
    prior_keys={tuple(v) for v in np.argwhere(prior_dist==0)}
    prepared_hits=sum(tuple(v) in prior_keys for v in a["xy"][~a["phase"]])
    used=a["xy"][sample.ravel()]
    prepared_sample_unique=len({tuple(v) for v in used if tuple(v) in prior_keys})
    visits=sum(tuple(v) in prior_keys for v in used)
    checkpoint=p/"native_v1"/(plan["model"]["arm"]+".pt")
    checkpoint_sha=sha(checkpoint)
    need(checkpoint_sha==am["checkpoint_sha256"],"Q3 fixed checkpoint bytes differ")
    g17_count=int((train&(prior_dist==0)).sum())
    api=common.legacy(g12,"prepare_g10")
    sources=[api.BUILDING,api.PARCEL]
    rawlinks={}
    union=tiles.reshape(-1,2)
    keys=union[:,0]*431+union[:,1]
    for name in sources:
        tab=pq.read_table(g7/(name+"_anchor_context.parquet"),columns=["anchor_id","center_distance_m"])
        av=tab["anchor_id"].to_numpy(); dv=tab["center_distance_m"].to_numpy()
        matched=np.isin(av,keys)&(dv<=30)
        rawlinks[name]=set(map(int,av[matched]))
    qa=[]; activeqa=[]; comparable=[]
    for i,w in enumerate(tiles,1):
        aid=w[:,0]*431+w[:,1]
        need(held[w[:,0],w[:,1]].all() and not train[w[:,0],w[:,1]].any()
             and not purge[w[:,0],w[:,1]].any(),"Selected Q3 block leaked")
        segments={}
        for name in sources:
            v,m,_=api.features(name,g7,geo,w,aid,grid)
            need(v.shape==(64,3,36) and m.shape==(64,3) and np.isfinite(v).all()
                 and not v[~m].any(),"Object slots/missingness invalid")
            raw=np.asarray([int(k) in rawlinks[name] for k in aid])
            need(not (m.any(1) & ~raw).any(),"Source context mask contradicts pinned rows")
            activeqa.append(dict(block=f"B{i}",source=name,centers=64,positive_valid=int(m.any(1).sum()),
                no_inventory_link=int((~raw).sum()),links_all_withheld_fold_or_geometry=int((raw&~m.any(1)).sum()),
                unlinked_interpreted_as_observed_absence=False,token_count=int(m.sum())))
            segments[name]=(v,m)
        f,fm=segments[api.PARCEL]
        active=fm.any(1)
        dv=descriptor(f,fm)[active]
        bins=np.bincount(groups(pdist(w[active])*10),minlength=5)
        distinct=len(np.unique(dv,axis=0))
        ok=bool(active.sum()>=16 and distinct>=2 and (bins>=12).sum()>=2)
        comparable.append(ok)
        qa.append(dict(block=f"B{i}",center_cells=64,fude_positive_centers=int(active.sum()),
             distinct_fude_descriptors=distinct,pairs_with_positive_fude=int(bins.sum()),
             distance_10=int(bins[0]),distance_10_20=int(bins[1]),distance_20_40=int(bins[2]),
             distance_40_60=int(bins[3]),distance_over_60=int(bins[4]),comparable=ok))
    csvout(safe/"G18_2_BLOCK_SUPPORT.csv",qa)
    csvout(safe/"G18_2_OBJECT_QA.csv",activeqa)
    geom=[]
    for i in range(len(chosen)):
        for j in range(i+1,len(chosen)):
            delta=np.abs(chosen[i]-chosen[j])
            overlap=int(np.maximum(0,8+112-delta).prod()) # shared cells in conservative expanded rectangles
            geom.append(dict(block_a=f"B{i+1}",block_b=f"B{j+1}",chebyshev_center_distance_m=int(delta.max())*10,
              terrain_halo_overlap_cells=overlap,shared_center_cells=0))
    csvout(safe/"G18_2_BLOCK_SEPARATION.csv",geom)
    ready=len(chosen)==4 and sum(comparable)>=3
    final="PASS_DESIGN_READY_FOR_NATIVE" if ready else "DESIGN_INELIGIBLE"
    manifest=dict(run_id=plan["run_id"],start=start,end=now(),seconds=round(time.perf_counter()-t,6),
        design_status=final,checkpoint_sha256=checkpoint_sha,q3_prepared_sha256=bind["processed_sha256"],
        q3_normalizer_sha256=bind["normalizer_sha256"],q3_fold_sha256=bind["original_fold_sha256"],
        optimizer_schedule_hash_confirmed=native["sample_order_sha256"],
        protocol_sha256=receipt["sha256"],selection_sha256=selection_sha,candidate_centers=6078,candidate_windows=4904,
        selected_blocks=len(chosen),selected_centers=int(len(chosen)*64),comparable_blocks=sum(comparable),
        min_pairwise_block_chebyshev_m=min(d["chebyshev_center_distance_m"] for d in geom),
        all_selected_pairs_share_terrain_halo=all(d["terrain_halo_overlap_cells"]>0 for d in geom),
        min_selected_center_chebyshev_from_g17_m=int(prior_dist[union[:,0],union[:,1]].min())*10,
        actual_membership=dict(original_g17_centers=96,q3_train_geographic_valid_mask=g17_count,
             q3_prepared_train_anchor_exact_matches=prepared_hits,
             q3_optimizer_schedule_unique_exact_matches=prepared_sample_unique,
             q3_optimizer_schedule_matching_visits=visits,
             inference_scope="Exact center matching does not rule out overlapping training input supports."),
        inherited_q2_q3_train_overlap_cells=old["q2_q3_train_overlap_cells"],
        checkpoint_deserialized=False,new_model_inferences=0,new_optimizer_updates=0,latents_opened=0,
        independent_boundary="INDEPENDENT_REFERENCE_UNAVAILABLE",landscape_accuracy="NOT_TESTED")
    write(private/"G18_2_READY_FOR_INPUT.json",dict(manifest=manifest,comparable_blocks=comparable,
          source_pins=source_pins,previous_g17_selection_sha256=sha(sel_path)))
    write(safe/"G18_2_DESIGN_QA.json",manifest)
    print(final,"selected",len(chosen),"comparable",sum(comparable),"prior exact optimizer matches",prepared_sample_unique)


if __name__=="__main__":
    os.umask(0o077)
    main(Path(sys.argv[1]).resolve())
