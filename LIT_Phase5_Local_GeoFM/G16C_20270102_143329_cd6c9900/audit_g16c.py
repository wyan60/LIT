"""Acceptance audit for one G16B candidate. No torch, no predictor, no downloads."""
import csv
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import sys
import time

import numpy as np
import pyarrow.parquet as pq
import shapely as shp


def read(p):
    return json.loads(p.read_text())


def digest(p):
    with p.open("rb") as fh:
        return hashlib.file_digest(fh, "sha256").hexdigest()


def check(test, msg):
    if not test:
        raise ValueError(msg)


def write(p, doc):
    with p.open("x") as f:
        json.dump(doc,f,allow_nan=False,ensure_ascii=False,indent=2)
        f.write("\n")


def csv_rows(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def tile_cells(row,col):
    return {(r,c) for r in range(row,row+8) for c in range(col,col+8)}


def qabox(mask,row,col,radius):
    return (radius<=row<mask.shape[0]-radius and radius<=col<mask.shape[1]-radius
            and mask[row-radius:row+radius+1,col-radius:col+radius+1].all())


def table_columns(path, columns):
    tab=pq.read_table(path,columns=columns)
    result={c:tab[c].to_numpy() for c in columns}
    return result


def axis_maps(grid, cells, geoms, geom_ids):
    x=grid[0]+10*cells[:,1]
    y=grid[3]-10*cells[:,0]
    center=shp.points(x+5,y-5)
    boxes=shp.box(x,y-10,x+10,y)
    tree=shp.STRtree(geoms)
    pc,pg=tree.query(center,predicate="dwithin",distance=30)
    ac,ag=tree.query(boxes,predicate="intersects")
    areas=shp.area(shp.intersection(boxes[ac],geoms[ag]))
    distances=shp.distance(center[pc],geoms[pg])
    ctx={(int(i),int(geom_ids[j])):float(d) for i,j,d in zip(pc,pg,distances)}
    area={(int(i),int(geom_ids[j])):float(w) for i,j,w in zip(ac,ag,areas) if w>0}
    return ctx,area,boxes


def table_links(path, grid_count, anchors, value, geom_count):
    tab=table_columns(path,["anchor_id","object_index",value])
    aid,o,a=tab["anchor_id"],tab["object_index"],tab[value]
    check(np.issubdtype(aid.dtype,np.integer) and np.issubdtype(o.dtype,np.integer),"Object link index type")
    check(np.all((aid>=0)&(aid<grid_count)) and np.all((o>=0)&(o<geom_count)),"Object link outside valid domain")
    dense=np.unique(aid)
    rr,cc=np.divmod(dense,431)
    sample={int(i):j for j,i in enumerate(anchors)}
    take=np.isin(aid,anchors)
    keys=[(sample[int(i)],int(j)) for i,j in zip(aid[take],o[take])]
    vals=a[take]
    check(np.isfinite(vals).all(),"Nonfinite object link metric")
    return dict(zip(keys,map(float,vals))),len(keys)-len(set(keys)),dict(
         distinct_anchor_ids=len(dense),all_link_rows=len(aid),
         ids_outside_g12_stride_lattice=int(((rr%10!=0)|(cc%10!=0)).sum()),
         ids_inside_g12_stride_lattice=int(((rr%10==0)&(cc%10==0)).sum()))


def whole_within(bounds,grid,mask):
    west,north=grid[[0,3]]
    l,b,r,t=bounds
    x0=int(np.floor((l-west)/10)); x1=int(np.floor((r-west)/10))+1
    y0=int(np.floor((north-t)/10)); y1=int(np.floor((north-b)/10))+1
    return 0<=y0<y1<=mask.shape[0] and 0<=x0<x1<=mask.shape[1] and bool(mask[y0:y1,x0:x1].all())


def compare_maps(expected, stored, tolerance):
    common=expected.keys() & stored.keys()
    return dict(missing_pairs=len(expected.keys()-stored.keys()),unexpected_pairs=len(stored.keys()-expected.keys()),
                max_abs_common=max((abs(expected[k]-stored[k]) for k in common),default=0.0),
                value_mismatches=sum(abs(expected[k]-stored[k])>tolerance for k in common))


def object_group(source,g7,grid,cells,anchors,held,private,cutoff=1e-8):
    cand=pq.read_table(g7/(source+"_candidate.parquet"),
                       columns=["feature_uid","original_id","valid","polygon_wkb"])
    wkb=cand["polygon_wkb"].to_pylist()
    geoms=shp.from_wkb(wkb,on_invalid="ignore")
    good=cand["valid"].to_numpy()
    gids=np.flatnonzero(good)
    expected_context,expected_area,boxes=axis_maps(grid,cells,geoms[gids],gids)
    stored_ctx,dupc,countc=table_links(g7/(source+"_anchor_context.parquet"),held.size,anchors,
                                      "center_distance_m",len(cand))
    stored_a,dupa,counta=table_links(g7/(source+"_anchor_area.parquet"),held.size,anchors,
                                    "intersection_m2",len(cand))
    weights,dupw,_=table_links(g7/(source+"_anchor_area.parquet"),held.size,anchors,
                               "weight_of_anchor",len(cand))
    cv=compare_maps(expected_context,stored_ctx,cutoff)
    av=compare_maps(expected_area,stored_a,cutoff)
    wv=compare_maps({k:v/100 for k,v in expected_area.items()},weights,cutoff)
    observed_indices=sorted({j for i,j in expected_context}|{j for i,j in expected_area}|
                            {j for i,j in stored_ctx}|{j for i,j in stored_a})
    uids=cand["feature_uid"].to_pylist()
    originals=cand["original_id"].to_pylist()
    bound={j:whole_within(shp.bounds(geoms[j]),grid,held) for j in observed_indices if good[j]}
    missing_uid=sum(uids[j] is None or not str(uids[j]).strip() for j in observed_indices)
    used_uid=[uids[j] for j in observed_indices if uids[j] is not None]
    token_pool=[sum(i==k and bound.get(j,False) and d<=30 for (i,j),d in stored_ctx.items())
                for k in range(len(cells))]
    context_presence={i for i,j in expected_context}
    area_presence={i for i,j in expected_area}
    selected_valid=set(i for i,k in enumerate(token_pool) if k>0)
    any_overlap=0
    max_union=0.
    for i in area_presence:
        parts=[shp.intersection(boxes[i],geoms[j]) for k,j in expected_area if k==i]
        union=float(shp.area(shp.union_all(parts)))
        max_union=max(max_union,union)
        if sum(float(shp.area(a)) for a in parts)>union+cutoff:
            any_overlap+=1
    state=[]
    for i,rc in enumerate(cells):
        phase=("LINKED_WITHIN_HELDOUT" if i in selected_valid else
               "ONLY_FOLD_WITHHELD_LINKS" if i in context_presence else "NO_GEOMETRY_IN_SNAPSHOT_OBSERVATION_UNKNOWN")
        state.append({"row_col":[int(v) for v in rc],"anchor_id":int(anchors[i]),"context_status":phase,
                      "linked_slots_before_cap":token_pool[i]})
    write(private/(source+"_TILE_OBJECT_STATES.json"),state)
    shapely_valid=int(sum(bool(shp.is_valid(geoms[j]) and shp.area(geoms[j])>0) for j in observed_indices))
    ids_miss=sum(originals[j] is None or not str(originals[j]).strip() for j in observed_indices)
    exact_duplicates=len(observed_indices)-len({wkb[j] for j in observed_indices})
    invariant_pass=not (dupc+dupa+dupw+missing_uid+len(used_uid)-len(set(used_uid))+ids_miss
                        +len(observed_indices)-shapely_valid)
    maps_pass=all(d["missing_pairs"]==d["unexpected_pairs"]==d["value_mismatches"]==0 for d in [cv,av,wv])
    status="DENSE_LINKS_MATCH_OBJECT_OBSERVATION_COVERAGE_NOT_VERIFIED" if maps_pass and invariant_pass else "OBJECT_LINK_SUPPORT_HOLD"
    return dict(source=source,candidate_count=len(cand),source_valid_candidates=int(good.sum()),
                context_domain=countc,area_domain=counta,context_compare=cv,area_compare=av,area_weight_compare=wv,
                tile_centers=len(cells),tile_context_linked=len(context_presence),tile_area_linked=len(area_presence),
                tile_within_fold_context_linked=len(selected_valid),tile_no_context_geometry_rows=len(cells)-len(context_presence),
                tile_only_withheld_context=len(context_presence-selected_valid),
                selected_positive_polygon_records=len(observed_indices),selected_valid_geometry_records=shapely_valid,
                selected_source_id_missing=ids_miss,selected_feature_uid_missing=missing_uid,
                selected_feature_uid_duplicates=len(used_uid)-len(set(used_uid)),
                selected_duplicate_wkb_records=exact_duplicates,selected_duplicate_context_link_rows=dupc,
                selected_duplicate_area_link_rows=dupa,selected_overlapping_area_cells=any_overlap,
                max_union_intersection_area_m2=max_union,objects_crossing_fold_support=sum(not v for v in bound.values()),
                three_slot_cap_centers=sum(n>3 for n in token_pool),maps_pass=maps_pass,
                geometry_id_invariants_pass=invariant_pass,observation_coverage_status="NOT_VERIFIED",
                inferred_absences=0,status=status)


def main(root):
    started=time.perf_counter()
    config=read(root/"safe/G16C_CONFIG.json")
    top=root.parent.parent
    prev=root.parent/config["prior_run"]
    private=root/"restricted"
    a_path=prev/"restricted/native_parity/NATIVE_PARITY_RESULT.json"
    b_path=prev/"restricted/g16b_support_preflight/RESULT.json"
    a,b=read(a_path),read(b_path)
    g7=top/"LIT_Phase5_G7_Runs"/config["g7_run"]/"restricted"
    g12=top/"LIT_Phase5_G12_Runs"/config["g12_run"]
    fold=g12/"restricted"/config["fold"]
    source_receipt=read(prev/"qa/G16_SOURCE_INTEGRITY.json")
    ref=read(fold/"G12_FOLD_BINDING.json")
    n=read(fold/"native_v1/MANIFEST.json")
    check(a["state"]=="PARITY_PASS" and a["fold"]==config["fold"] and a["arm"]==config["arm"]
          and a["runtime"]["device"]=="mps" and a["new_optimizer_updates"]==0
          and a["checkpoint_sha256"]==n["arms"][config["arm"]]["checkpoint_sha256"]
          and a["normalizer_sha256"]==ref["normalizer_sha256"]
          and a["protocol_sha256"]==source_receipt["protocol_sha256"]==digest(prev/"safe/G16_PROTOCOL.json"),
          "G16A authoritative result not bound")
    parity_csv_path=a_path.with_name("PARITY_QA.csv")
    parity=csv_rows(parity_csv_path)
    check(len(parity)==6 and all(r["pass_tolerance"]=="True" and int(r["n"])==90
                                 and int(r["failing_elements"])==0 for r in parity),"G16A numeric receipt mismatch")
    check(b["state"]=="SUPPORT_HOLD_NATIVE_20M_PROVENANCE_AND_OBJECT_COVERAGE" and b["run_id"]==config["prior_run"]
          and b["parity_state"]=="PARITY_PASS" and b["optimizer_updates"]==0 and b["tile_inference"]=="NOT_RUN"
          and b["eligible_10m_centers"]==6360 and b["candidate_pairs"]==306,"G16B authoritative result not bound")
    b7=read(g7/"G7_RESTRICTED_OUTPUT_MANIFEST.json")["artifacts"]
    dependencies={r["asset"]:r for r in b["source_integrity"]}
    expected={"C11_Terrain_Physical13_Final10m.npz","C11_Spectral2017_Final10m.npz","terrain_folds.npz"}
    expected.update(source+suffix+".parquet" for source in config["source_kinds"]
                    for suffix in ("_candidate","_anchor_area","_anchor_context"))
    check(set(dependencies)==expected,"Unexpected G16B dependencies")
    for k,v in dependencies.items():
        p=g7/k
        check(p.is_file() and not p.is_symlink() and p.stat().st_mode&0o077==0
              and p.stat().st_size==b7[k]["bytes"] and v["state"]=="PASS"
              and v["sha256"]==b7[k]["sha256"]==ref["prior_prepared_source_sha256"][k],
              "Historical source fingerprint references disagree: "+k)
    # Reuse the serialized first candidate, or the bounded G16C mixed-context choice.
    pick=private/"G16C_MIXED_CHOICE.json"
    first=read(pick) if pick.is_file() else b["first_candidate"]
    ra,ca=first["row"],first["col"]
    candidate_a=tile_cells(ra,ca)
    candidate_b=tile_cells(ra,ca+config["stride_col"])
    union=np.asarray(sorted(candidate_a|candidate_b),dtype=np.int64)
    overlap=len(candidate_a&candidate_b)
    check(len(union)==first["union_cells"]==config["union_cells"] and overlap==first["shared_cells"]==config["overlap_cells"],
          "Candidate tile geometry mismatch")
    with np.load(g7/"terrain_folds.npz",allow_pickle=False) as f:
        train,held,purge=f["splits"][1]
    with np.load(g7/"C11_Terrain_Physical13_Final10m.npz",allow_pickle=False) as f:
        gv=f["transform"]
        tv=f["valid"].all(0)
    with np.load(g7/"C11_Spectral2017_Final10m.npz",allow_pickle=False) as f:
        gv2=f["transform"]
        sv=f["valid"]
    check(np.array_equal(gv,gv2) and np.array_equal(gv,b["transform"])
          and np.array_equal(gv[[1,2,4,5]],[10,0,0,-10]),"Derived grid transform mismatch")
    check(not (train&held).any() and not (purge&held).any(),"Fold/purge mask inconsistent")
    offsets=[(0,0),(-9,0),(9,0),(0,-9),(0,9)]
    sv_common=sv.all(0)
    check(all(qabox(held&tv,r,c,56) for r,c in union),"Selected tile terrain/holdout footprint unsupported")
    check(all(qabox(held&sv_common,r+di,c+dj,4) for r,c in union for di,dj in offsets),
          "Selected tile derived S2 support unsupported")
    anchors=union[:,0]*431+union[:,1]
    obj=[object_group(k,g7,gv,union,anchors,held,private) for k in config["source_kinds"]]
    mixed=sum(x["tile_within_fold_context_linked"]>0 for x in obj)==2
    selection=dict(status="AUDIT_ONLY_NOT_ELIGIBLE_FOR_INFERENCE",q1_masks_verified_for_centers=True,
                   deterministic_rule=first.get("rule",config["selection"]),mixed_two_source_context=mixed,
                   crs=config["grid_epsg"],affine_gdal=gv.tolist(),cell_center_offset_from_nw=[5,-5],
                   shape_a=[8,8],shape_b=[8,8],overlap_shape=[8,4],terrain_halo_cells=56,s2_halo_cells=4,
                   s2_cardinal_offset_cells=9,fold="Q1",window_a_rc=[ra,ca],window_b_rc=[ra,ca+4],
                   overlap_cells=overlap,union_cells=len(union),union_shape=[8,12],
                   source_fingerprints={k:v["sha256"] for k,v in dependencies.items()})
    write(private/"TILE_SELECTION.json",selection)
    write(private/"BOUNDED_QA.json",dict(inherited_g16a_sha=digest(a_path),inherited_g16b_sha=digest(b_path),
        g16a_qa_sha=digest(parity_csv_path),g16a_max_latent_abs=max(float(r["max_abs"]) for r in parity if r["artifact"]=="latent"),
        g16a_exact_fp32_bits=sum(int(r["exact_fp32_bits"]) for r in parity if r["artifact"]=="latent"),
        g16a_runtime=a["runtime"],g16a_calls=a["calls"],inherited_checkpoint_sha=a["checkpoint_sha256"],
        inherited_normalizer_sha=ref["normalizer_sha256"],dependencies={k:v["sha256"] for k,v in dependencies.items()},
        counts=dict(eligible_from_g16b=b["eligible_10m_centers"],candidate_pairs_from_g16b=b["candidate_pairs"],
                    selected_union_cells=len(union),selected_overlap_cells=overlap,
                    per_band_derived_valid=[int(sv[i,union[:,0],union[:,1]].sum()) for i in range(10)]),
        objects=obj,comparison_recomputed_only_for_selected_centers=True,selection_mixed=mixed,
        model_loaded=False,optimizer_updates=0,inference_calls=0,finished=datetime.now().astimezone().isoformat(),
        seconds=round(time.perf_counter()-started,6)))
    print("PASS: inherited G16A/G16B readback and exact derived-support QA for the selected 96 centers.")
    for o in obj:
        print(o["source"],o["status"],"linked",o["tile_within_fold_context_linked"],"unknown",o["tile_no_context_geometry_rows"])


if __name__=="__main__":
    os.umask(0o077)
    main(Path(sys.argv[1]).resolve())
