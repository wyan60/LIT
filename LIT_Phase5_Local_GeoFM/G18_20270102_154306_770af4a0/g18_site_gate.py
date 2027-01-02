"""G18: read-only disjoint-site geometry and validity gate. Never imports PyTorch."""
import csv
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import sys
import time

import numpy as np
from scipy.ndimage import minimum_filter
from numpy.lib.stride_tricks import sliding_window_view


def check(test,msg):
    if not bool(test):raise ValueError(msg)


def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def read(p):
    return json.loads(p.read_text())


def stamp():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def write(p,data):
    with p.open("x") as f:
        json.dump(data,f,ensure_ascii=False,indent=2,allow_nan=False);f.write("\n")


def entire(mask,radius):
    return minimum_filter(mask,size=2*radius+1,mode="constant",cval=False)


def shift(mask,dr,dc):
    h,w=mask.shape
    out=np.zeros_like(mask)
    r0,r1=max(0,-dr),min(h,h-dr)
    c0,c1=max(0,-dc),min(w,w-dc)
    out[r0:r1,c0:c1]=mask[r0+dr:r1+dr,c0+dc:c1+dc]
    return out


def windows(mask):
    return int(sliding_window_view(mask,(8,8)).all(axis=(-2,-1)).sum())


def source_rows(links):
    return [dict(asset=k,state="REUSE_PINNED_SOURCE",sha256=v,
                 note="Historical G7/G12/G16 evidence linked. Validity masks read only for terrain, S2 and fold.") for k,v in links.items()]


def audit(root):
    t=time.perf_counter(); start=stamp()
    safe=root/"safe";private=root/"restricted"
    cfg=read(safe/"PRE_REGISTRATION.json"); rec=read(safe/"PRE_REGISTRATION_RECEIPT.json")
    check(sha(safe/"PRE_REGISTRATION.json")==rec["sha256"],"Pre-registration lock mismatch")
    src=cfg["source"];w=root.parent.parent
    g12=w/"LIT_Phase5_G12_Runs"/src["model_run"]
    g7=w/"LIT_Phase5_G7_Runs"/src["g7"]/"restricted"
    g17=w/"LIT_Phase5_G17_Runs"/src["g17"]/"safe"
    g16c=w/"LIT_Phase5_G16_Runs"/src["g16c"]
    g16d=w/"LIT_Phase5_G16_Runs"/src["g16d"]
    d=read(g16d/"qa/G16D_REMOTE_READBACK.json")
    lock=read(g17/"G17A_LOCK.json")
    science=read(g17/"G17_RUN_MANIFEST.json")
    check(d["archive_status"]=="ARCHIVE_PASS" and science["input_centers"]==lock["n"]==96
          and science["science"]=="NOT_TESTED" and science["a_sha"]==sha(g17/"G17A_LOCK.json"),
          "Inherited archive and G17 readback mismatch")
    checks=read(g16d/"safe/G16D_ARCHIVE_MANIFEST.json")
    check(lock["g16d_sha"]==checks["source_private_hashes"],"G17 and G16D source fingerprints differ")
    model_input=g16c/"restricted/G16D_derived_product_tile_v01/MODEL_INPUT_QA.json"
    i=read(model_input)
    check(sha(model_input)==checks["source_private_hashes"]["MODEL_INPUT_QA.json"] and i["fold"]==src["fold"]
          and i["arm"]==src["arm"] and i["union_centers"]==96,"G16D input context changed")
    selection_path=g16c/"restricted/TILE_SELECTION.json"
    sel=read(selection_path)
    check(sha(selection_path)==i["selection_sha256"]==read(g16c/"safe/G16C_RUN_MANIFEST.json")["private_selection_sha256"]
          and sel["fold"]=="Q1" and sel["crs"]==32654 and sel["terrain_halo_cells"]==56,"Prior window/halo changed")
    ap,bp=sel["window_a_rc"],sel["window_b_rc"]
    check(bp==[ap[0],ap[1]+4] and sel["union_cells"]==96 and sel["overlap_cells"]==32,"G17 window alignment failed")
    r0,c0=ap
    r1,c1=r0+8,c0+12
    p=g12/"restricted/Q1"
    bind=read(p/"G12_FOLD_BINDING.json");native=read(p/"native_v1/MANIFEST.json")
    ck=p/"native_v1"/(src["arm"]+".pt")
    check(ck.is_file() and not ck.is_symlink() and ck.stat().st_mode&0o077==0,"Checkpoint file or permissions")
    cksha=sha(ck)
    check(cksha==i["checkpoint_sha256"]==native["arms"][src["arm"]]["checkpoint_sha256"]
          and native["device"]=="mps" and native["status"]=="PASS_EXECUTED","Checkpoint and archive binding mismatch")
    in_path=p/"prepared.npz"
    inputsha=sha(in_path)
    check(inputsha==native["input_sha256"]==bind["processed_sha256"],"Preset Q1 source input mismatch")
    with np.load(in_path,allow_pickle=False) as f:
        normsha=hashlib.sha256(b"".join(f[k].tobytes() for k in ("ymean","yscale","tmean","tscale"))).hexdigest()
    check(normsha==bind["normalizer_sha256"]==native["normalizer_sha256"],"Train-only normalization binding")
    g7_receipt=read(g7/"G7_RESTRICTED_OUTPUT_MANIFEST.json")["artifacts"]
    links=bind["prior_prepared_source_sha256"]
    for name,v in links.items():
        path=g7/name
        check(path.exists() and not path.is_symlink() and path.stat().st_size==g7_receipt[name]["bytes"]
              and v==g7_receipt[name]["sha256"]==i["source_hashes"][name],"G7 reuse fingerprint mismatch: "+name)
    # Read only support flags. No raster values or object geometry/attributes are loaded by this gate.
    with np.load(g7/"terrain_folds.npz",allow_pickle=False) as v:
        all_fold=v["splits"][1]
    train,held,purge=all_fold
    check(hashlib.sha256(all_fold.tobytes()).hexdigest()==native["original_fold_sha256"],"Inherited Q1 folds changed")
    with np.load(g7/"C11_Terrain_Physical13_Final10m.npz",allow_pickle=False) as v:
        grid=v["transform"];terrain=v["valid"].all(0)
    with np.load(g7/"C11_Spectral2017_Final10m.npz",allow_pickle=False) as v:
        grid2=v["transform"];s2=v["valid"].all(0)
    check(held.shape==terrain.shape==s2.shape==(402,431) and np.array_equal(grid,grid2)
          and np.array_equal(grid,sel["affine_gdal"]) and np.array_equal(grid[[1,2,4,5]],[10,0,0,-10])
          and not (held&train).any() and not (held&purge).any(),"CRS, grid, or train/purge mask failed")
    rr,cc=np.indices(held.shape)
    # Geographic upper bound: G12 Q1 is the pinned upper-right quadrant.
    yy,xx=np.indices(held.shape)
    geo=(yy<201)&(xx>=215)
    geo_train=~((yy>=-32)&(yy<233)&(xx>=183)&(xx<463))
    check(np.array_equal(np.stack((geo_train&terrain,geo&terrain,~(geo_train|geo)&terrain)),all_fold),
          "Frozen geographic Q1 + valid terrain does not reproduce inherited masks")
    centers=(rr>=r0)&(rr<r1)&(cc>=c0)&(cc<c1)
    check(centers.sum()==96 and held[centers].all(),"G17 prior centers do not match Q1 heldout")
    dr=np.maximum(np.maximum(r0-rr,rr-(r1-1)),0)
    dc=np.maximum(np.maximum(c0-cc,cc-(c1-1)),0)
    cheb=np.maximum(dr,dc)
    prior_halo=cheb<=56
    ideal=entire(geo,56)
    terrain_support=entire(held&terrain,56)
    spectral_support=entire(held&s2,4)
    common=terrain_support.copy()
    for drx,dcx in [(0,0),(-9,0),(9,0),(0,-9),(0,9)]:
        common&=shift(spectral_support,drx,dcx)
    check(common[centers].all(),"Prior selected geometry fails its inherited support")
    check(not (common&~held).any(),"Candidate train/purge leak")
    ordered=[
      ("Q1_HELDOUT_TERRAIN_VALID",held,"Inherited Q1 valid heldout; complete halo below"),
      ("Q1_GEOGRAPHIC_56_HALO_UPPER_BOUND",ideal,"Geography-only upper bound, no raster or object filtering"),
      ("Q1_GEOGRAPHIC_56_OUTSIDE_PRIOR_HALO",ideal&~prior_halo,"Geography-only separated upper bound"),
      ("TERRAIN_56_VALID",terrain_support,"Complete 56-cell terrain validity within heldout"),
      ("TERRAIN_S2_COMPLETE_BEFORE_G17_EXCLUSION",common,"Derived S2 validity at center and all ±9 offsets with radius four"),
      ("REMOVE_G17_CENTERS_ONLY_DIAGNOSTIC",common&~centers,"Counterfactual count only; would still include the prior source halo"),
      ("REQUIRED_EXCLUDE_G17_56_CELL_HALO",common&~prior_halo,"Required separation; sampling eligibility before any object lookup"),
      ("NONOVERLAP_BOTH_TERRAIN_HALOS_DIAGNOSTIC",common&(cheb>112),"Stricter shared-support diagnostic only")
    ]
    rows=[dict(gate=k,centers=int(mask.sum()),complete_sliding_8x8=windows(mask),criterion=why) for k,mask,why in ordered]
    out=rows[-2]
    selected_status=("HOLD_NO_SEPARATED_TILE" if not out["complete_sliding_8x8"] else "SPATIAL_SUPPORT_AVAILABLE_OBJECT_GATE_REQUIRED")
    check(not out["complete_sliding_8x8"],"Candidate windows exist; implement and run object gate before reporting HOLD")
    result=dict(run_id=cfg["run_id"],start=start,end=stamp(),audit_seconds=round(time.perf_counter()-t,6),
                selection_state=selected_status,selected_tiles=0,selected_centers=0,required_tiles=4,
                original_g17_centers=96,original_g17_halo_cells=56,pixel_m=10,crs_epsg=32654,
                measured_max_center_chebyshev_distance_from_prior_centers_m=int(cheb[common].max())*10,
                geometric_max_center_chebyshev_distance_from_prior_centers_m=int(cheb[ideal].max())*10,
                source_coverage_checks=rows,runbook_stage={"G18-0":"HOLD_NO_SEPARATED_TILE",
                    "G18-A":"NOT_RUN_PREREGISTRATION_SITE_GATE","G18-B":"NOT_RUN_NO_NEW_EMBEDDINGS"},
                checkpoint_sha256=cksha,g12_input_sha256=inputsha,normalizer_sha256=normsha,
                g17_location_sha256=sha(selection_path),g18_protocol_sha256=rec["sha256"],
                checkpoint_loaded=False,new_optimizer_updates=0,new_inference_calls=0,
                new_coordinate_arrays_exported=False,native_mps="NOT_ATTEMPTED_AFTER_SITE_GATE",
                excluded_eligible_centers_due_to_prior_halo=int((common&prior_halo).sum()),
                g14_science_status="INDEPENDENT_REFERENCE_UNAVAILABLE",landscape_accuracy="NOT_TESTED",
                knowledge_core_lookups_for_analysis="NOT_RUN_NO_RESULT_TO_INTERPRET")
    with (safe/"G18_CANDIDATE_SUPPORT.csv").open("x",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    lineage=source_rows(links)+[
        dict(asset="Q1 original checkpoint",state="REUSE_BYTE_SHA_MATCH",sha256=cksha,note="Read bytes only; no deserialization"),
        dict(asset="Q1 prepared archive",state="REUSE_BYTE_SHA_MATCH",sha256=inputsha,note="Read train normalizer members only"),
        dict(asset="Q1 train-only normalization",state="REUSE_EMBEDDED_BYTE_SHA_MATCH",sha256=normsha,note="No normalization fitted or applied"),
        dict(asset="Inherited G17/G16C selection",state="REUSE_PRIVATE_SELECTION_SHA_MATCH",sha256=sha(selection_path),note="No coordinate export"),
        dict(asset="G18 object validity gate",state="NOT_RUN",sha256="",note="No spatial window remains after the exclusion; no geometry searched for weaker inclusion"),
        dict(asset="MPS and GEO statistics",state="NOT_RUN",sha256="",note="No approved site for an inference call")
    ]
    with (safe/"G18_SOURCE_LINEAGE.csv").open("x",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(lineage[0]));writer.writeheader();writer.writerows(lineage)
    write(private/"G18_SELECTION.json",dict(status=selected_status,selected_sites=[],
          original_g17_window_rc_half_open=[r0,r1,c0,c1],original_g17_halo_cells=56,
          model_grid_affine_gdal=grid.tolist(),sha256=rec["sha256"]))
    write(safe/"G18_RUN_MANIFEST.json",result)
    for r in rows:print(r["gate"],r["centers"],r["complete_sliding_8x8"])
    print(selected_status)


if __name__=="__main__":
    os.umask(0o077)
    audit(Path(sys.argv[1]).resolve())
