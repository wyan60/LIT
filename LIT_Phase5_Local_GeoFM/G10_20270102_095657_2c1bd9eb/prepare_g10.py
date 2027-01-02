"""Prepare private G10 input from verified G7 derivatives. Never imports PyTorch."""
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import sys
import time

import numpy as np
import pyarrow.parquet as pq
import shapely
from scipy.ndimage import minimum_filter
from text_g10 import prepare as prepare_historic_text

TERRAIN="C11_Terrain_Physical13_Final10m"
S2="C11_Spectral2017_Final10m"
BUILDING="C11_H27_HOUSE2015_4cities_ROI"
PARCEL="C11_Fude2021_4cities_ROI"
BANDS="B2 B3 B4 B5 B6 B7 B8 B8A B11 B12".split()
NATIVE=[10,10,10,20,20,20,10,20,20,20]
OFFSETS=np.array([[-9,0],[9,0],[0,-9],[0,9]],dtype=int)
TERRAIN_RADIUS=56
S2_RADIUS=4
STEP=10
SLOTS=13
WIDTH=36
TYPE=np.array([0]+[1]*4+[2]*3+[3]*3+[4]*2,dtype=np.int64)
AUTH="P5-G10-DIRECTOR-RESEARCH-GO-20270102"

def guard(condition,message):
    if not condition:
        raise ValueError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def file_sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def write(p,data):
    p.write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")

def csv_out(path,rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def rectangle_ok(region,x0,y0,x1,y1):
    h,w=region.shape
    inside=(x0>=0)&(y0>=0)&(x1<=w)&(y1<=h)&(x0<x1)&(y0<y1)
    integral=np.pad(region.astype(np.int32),((1,0),(1,0))).cumsum(0).cumsum(1)
    a,b,c,d=np.clip(x0,0,w),np.clip(y0,0,h),np.clip(x1,0,w),np.clip(y1,0,h)
    area=integral[d,c]-integral[b,c]-integral[d,a]+integral[b,a]
    return inside&(area==(x1-x0)*(y1-y0))

def features(source,g7,splits,xy,anchors,grid):
    p=g7/(source+"_candidate.parquet")
    c=pq.read_table(p,columns=["valid","polygon_wkb"])
    valid=c["valid"].to_numpy()
    gs=shapely.from_wkb(c["polygon_wkb"].to_pylist(),on_invalid="ignore")
    bounds=np.nan_to_num(shapely.bounds(gs),nan=-1e9)
    x0=np.floor((bounds[:,0]-grid[0])/10).astype(np.int64)
    x1=np.floor((bounds[:,2]-grid[0])/10).astype(np.int64)+1
    y0=np.floor((grid[3]-bounds[:,3])/10).astype(np.int64)
    y1=np.floor((grid[3]-bounds[:,1])/10).astype(np.int64)+1
    keep=[valid & rectangle_ok(mask,x0,y0,x1,y1) for mask in splits]
    perimeter=np.nan_to_num(shapely.length(gs))
    area=np.nan_to_num(shapely.area(gs))
    centers=shapely.centroid(gs)
    cx=np.nan_to_num(shapely.get_x(centers));cy=np.nan_to_num(shapely.get_y(centers))
    context=pq.read_table(g7/(source+"_anchor_context.parquet"))
    aid=context["anchor_id"].to_numpy();oid=context["object_index"].to_numpy()
    distance=context["center_distance_m"].to_numpy()
    area_links=pq.read_table(g7/(source+"_anchor_area.parquet"))
    a_anchor=area_links["anchor_id"].to_numpy();a_object=area_links["object_index"].to_numpy()
    support_weight=area_links["weight_of_anchor"].to_numpy()
    mixed=a_anchor.astype(np.int64)*len(gs)+a_object
    ordered=np.argsort(mixed); mixed=mixed[ordered]
    fractions=support_weight[ordered]
    h,w=splits[0].shape
    map_a=np.full(h*w,-1,dtype=np.int32)
    map_a[anchors]=np.arange(len(anchors))
    selected=map_a[aid]
    stats=[]
    payload=np.zeros((len(anchors),3,WIDTH),dtype=np.float32)
    active=np.zeros((len(anchors),3),dtype=bool)
    acoord_y=grid[3]-(xy[:,0]+.5)*10
    acoord_x=grid[0]+(xy[:,1]+.5)*10
    phase=np.array([1 if splits[1][r,c] else 0 for r,c in xy])
    both=np.stack(keep)
    candidates=np.flatnonzero((selected>=0)&(distance<=30))
    src=candidates[both[phase[selected[candidates]],oid[candidates]]]
    ordered=src[np.lexsort((oid[src],distance[src],selected[src]))]
    used=np.zeros(len(anchors),dtype=np.int8)
    for j in ordered:
        a=selected[j];o=oid[j];k=used[a]
        if k>=3:
            continue
        key=aid[j]*len(gs)+o
        index=np.searchsorted(mixed,key)
        overlap=float(fractions[index]) if index<len(mixed) and mixed[index]==key else 0.
        payload[a,k,:7]=[np.log1p(area[o])/10,np.log1p(perimeter[o])/10,
                          4*np.pi*area[o]/max(perimeter[o]**2,1),overlap,
                          distance[j]/30,(cx[o]-acoord_x[a])/100,(cy[o]-acoord_y[a])/100]
        active[a,k]=True
        used[a]+=1
    for i in (0,1):
        stats.append(dict(source=source,partition=("train","heldout")[i],geometry_within_support=int(keep[i].sum()),
                          samples_with_context=int(active[phase==i].any(1).sum()),tokens=int(active[phase==i].sum())))
    return payload,active,stats

def hashed_text(s,variant):
    # This is an internal non-pretrained encoding, not an anonymization guarantee.
    s=" ".join(s.split())[:1500]
    out=np.zeros(WIDTH,dtype=np.float32)
    if variant=="length":
        out[:3]=[np.log1p(len(s))/8,np.log1p(len(s.split()))/8, float(bool(s))]
        return out
    for n in (2,3):
        for i in range(len(s)-n+1):
            g=hashlib.blake2b(s[i:i+n].encode(),digest_size=8,person=b"LIT-G10").digest()
            out[int.from_bytes(g,"little")%WIDTH]+=1 if g[-1]&1 else -1
    return out/max(float(np.linalg.norm(out)),1.)

def main(root,g7):
    t=time.monotonic()
    start=datetime.now().astimezone().isoformat(timespec="milliseconds")
    safe=root/"safe";private=root/"restricted"
    guard(private.stat().st_mode & 0o077==0,"restricted directory accessible to other users")
    reference=json.loads((safe/"G10_EVIDENCE_INDEX.json").read_text())
    pinned=g7/"G7_RESTRICTED_OUTPUT_MANIFEST.json"
    guard(file_sha(pinned)==reference["g7_restricted_manifest_sha"],"unexpected G7 manifest")
    entries=json.loads(pinned.read_text())["artifacts"]
    used=[TERRAIN+".npz",S2+".npz","terrain_folds.npz"]
    used += [s+suffix+".parquet" for s in (BUILDING,PARCEL) for suffix in ("_candidate","_anchor_context","_anchor_area")]
    for f in used:
        guard((g7/f).stat().st_size==entries[f]["bytes"] and file_sha(g7/f)==entries[f]["sha256"],"selected G7 dependency changed")
    with np.load(g7/(TERRAIN+".npz"),allow_pickle=False) as n:
        terr=n["values"].astype(np.float32);tm=n["valid"];grid=n["transform"]
    with np.load(g7/(S2+".npz"),allow_pickle=False) as n:
        spec=n["values"].astype(np.float32);sm=n["valid"]
        guard(np.array_equal(grid,n["transform"]),"G7 grids differ")
    h,w=tm.shape[1:]
    guard(terr.shape==(13,402,431) and spec.shape==(10,402,431),"unexpected G7 selected channels")
    with np.load(g7/"terrain_folds.npz",allow_pickle=False) as n:
        inherited=n["splits"][0]
    rr,cc=np.indices((h,w));hold=(rr<h//2)&(cc<w//2);train=~((rr<h//2+32)&(cc<w//2+32))
    valid=tm.all(axis=0)
    guard(np.array_equal(inherited[0],train&valid) and np.array_equal(inherited[1],hold&valid),"Q0 geometry does not match inherited masks")
    regions=[train,hold]
    fits=[]; xys=[]; neighbors=[]
    for region in regions:
        terra=minimum_filter(region,size=2*TERRAIN_RADIUS+1,mode="constant",cval=0)
        s2ok=minimum_filter(region,size=2*S2_RADIUS+1,mode="constant",cval=0)&sm.all(0)
        keep=valid & terra & s2ok & (rr%STEP==0) & (cc%STEP==0)
        ij=np.argwhere(keep)
        local=ij[:,None,:]+OFFSETS[None,:,:]
        avail=s2ok[local[:,:,0],local[:,:,1]]
        guard(ij.shape[0]>=16 and avail.all(),"insufficient matched visible support")
        fits.append(dict(geography_cells=int(region.sum()),terrain_interior_cells=int((terra&valid).sum()),
                         eligible_centers=len(ij),visible_observations=int(avail.sum())))
        xys.append(ij);neighbors.append(local)
    xy=np.concatenate(xys);nn=np.concatenate(neighbors)
    nt=len(xys[0]);phase=np.arange(len(xy))>=nt
    anchors=xy[:,0]*w+xy[:,1]
    x=np.zeros((len(xy),SLOTS,WIDTH),dtype=np.float32);use=np.zeros((len(xy),SLOTS),dtype=bool)
    tv=terr[:,xy[:,0],xy[:,1]].T
    sv=spec[:,nn[:,:,0],nn[:,:,1]].transpose(1,2,0)
    y=spec[:,xy[:,0],xy[:,1]].T
    train_support_ids=np.unique(np.concatenate((xy[:nt,None,:],nn[:nt]),axis=1).reshape(-1,2),axis=0)
    ystats=spec[:,train_support_ids[:,0],train_support_ids[:,1]].T
    mean=ystats.mean(0);scale=ystats.std(0)
    trmean=tv[:nt].mean(0);trscale=tv[:nt].std(0)
    guard((scale>1e-7).all() and (trscale>1e-7).all(),"degenerate training normalization")
    x[:,0,:13]=(tv-trmean)/trscale
    x[:,1:5,:10]=(sv-mean)/scale
    x[:,1:5,10:12]=OFFSETS/10.
    use[:,:5]=True
    stats=[]
    for source,lo,hi in ((BUILDING,5,8),(PARCEL,8,11)):
        x[:,lo:hi],use[:,lo:hi],part=features(source,g7,regions,xy,anchors,grid)
        stats.extend(part)
    try:
        x[:,11:13],use[:,11:13],text=prepare_historic_text(private,regions,xy,grid,WIDTH,rectangle_ok,hashed_text)
    except (ValueError,OSError,KeyError):
        text={"status":"HOLD_TEXT_ADAPTER_QA","usable_records":0}
    blind=np.zeros_like(use)  # The strict blind task has no held-out observations or geographic proxies.
    # Entire contributor boxes are in their split, and a visible token cannot share the center's 20m candidate contributors.
    tests={
        "no_train_heldout_overlap":not (train&hold).any(),
        "all_terrain_footprints_contained":all(rectangle_ok(region,coords[:,1]-56,coords[:,0]-56,coords[:,1]+57,coords[:,0]+57).all()
                                               for region,coords in zip(regions,xys)),
        "all_s2_footprints_contained":all(rectangle_ok(region,coords[:,:,1]-4,coords[:,:,0]-4,coords[:,:,1]+5,coords[:,:,0]+5).all()
                                         for region,coords in zip(regions,neighbors)),
        "target_contributor_separation":bool(np.all(np.max(np.abs(OFFSETS),axis=1)>2*S2_RADIUS)),
        "distinct_target_support":STEP>2*S2_RADIUS,
        "train_normalizer_excludes_heldout":bool(train[train_support_ids[:,0],train_support_ids[:,1]].all()),
        "blind_removes_all_visible_s2":not blind.any(),
        "matched_order_and_target_shapes":len(np.unique(anchors))==len(y)==len(x),
        "unavailable_text_has_no_slots":text["status"]=="READY_PRIVATE_AGGREGATE_TEXT" or not use[:,11:13].any(),
        "finite_payload_and_target":np.isfinite(x).all() and np.isfinite(y).all(),
        "composite_present_both_partitions":all(use[phase==p,5:11].any() for p in (False,True)),
    }
    tests={k:bool(v) for k,v in tests.items()}
    guard(all(tests.values()),"new G10 leakage or availability check failed")
    inputs=private/"pilot_ready.npz"
    guard(not inputs.exists(),"do not overwrite prepared data")
    with inputs.open("xb") as f:
        np.savez_compressed(f,x=x,use=use,blind=blind,y=y,phase=phase,xy=xy,types=TYPE,
                            ymean=mean,yscale=scale,visible_baseline=sv.mean(1),blind_baseline=np.broadcast_to(mean,y.shape))
    prep=dict(status="DATA_READY",started_jst=start,finished_jst=datetime.now().astimezone().isoformat(timespec="milliseconds"),
              seconds=round(time.monotonic()-t,4),fold="Q0",inherited_fold_sha256=digest(inherited.tobytes()),
              effective_center_split_sha256=digest(anchors.tobytes()+phase.tobytes()),
              norm_sha256=digest(mean.tobytes()+scale.tobytes()+trmean.tobytes()+trscale.tobytes()),
              inputs_sha256=file_sha(inputs),inputs_bytes=inputs.stat().st_size,dependency_hashes={f:entries[f]["sha256"] for f in used},
              fit_counts={k:v for k,v in zip(("train","heldout"),fits)},object_counts=stats,text=text,tests=tests,
              method="23 natural input channels, only 10 S2 target fields; Q0; additional support containment (56 terrain and 4 S2 cells); nine-cell S2 visible offsets; 10-cell target stride",
              source_support_assumption="56-cell terrain envelope for C11 windows up to 500m plus DEM/resampling derivative margin. Four-cell spectral envelope is conservative for documented S2 10/20m gridding and bilinear lineage, not recovered contributor maps.",
              target_names=BANDS,native_m=NATIVE)
    write(safe/"G10_INPUT_PREPARATION.json",prep)
    write(private/"prepared_binding.json",{"sha256":prep["inputs_sha256"],"text":text["status"],"source_sha256":prep["dependency_hashes"],
                                          "fold":prep["effective_center_split_sha256"],"normalizer":prep["norm_sha256"]})
    csv_out(safe/"G10_SUPPORT_COUNTS.csv",stats)
    print(json.dumps({"support_ready":prep["fit_counts"],"text":text["status"],"checks":len(tests),"seconds":prep["seconds"]}))

if __name__=="__main__":
    main(*(Path(x).resolve() for x in sys.argv[1:3]))
