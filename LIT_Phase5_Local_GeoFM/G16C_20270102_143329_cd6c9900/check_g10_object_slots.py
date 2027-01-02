"""Check exactly the existing G10 object slots on the selected 8x8 windows and union."""
import importlib
import json
import os
from pathlib import Path
import sys
import time

import numpy as np

from audit_g16c import check, digest, tile_cells, write


def main(root):
    started=time.perf_counter()
    base=root.parent.parent
    g12=base/"LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01"
    g7=base/"LIT_Phase5_G7_Runs/G7_20270101_233230_51608616/restricted"
    private=root/"restricted"
    run=json.loads((private/"TILE_SELECTION.json").read_text())
    qa=json.loads((private/"BOUNDED_QA.json").read_text())
    check(run["mixed_two_source_context"] and all(o["maps_pass"] and o["geometry_id_invariants_pass"]
          and o["tile_within_fold_context_linked"]==96 for o in qa["objects"]),
          "Exact G10 object function requires positive, independently checked support on every center")
    sys.path.insert(0,str(g12/"safe"))
    common=importlib.import_module("g12_common")
    api=common.legacy(g12,"prepare_g10")
    universe=[tile_cells(*run[k]) for k in ("window_a_rc","window_b_rc")]
    union=universe[0]|universe[1]
    shared=sorted(universe[0]&universe[1])
    windows=[sorted(w) for w in [*universe,union]]
    indexes=[{rc:i for i,rc in enumerate(w)} for w in windows]
    parts=common.geometric_masks("Q1")
    with np.load(g7/"terrain_folds.npz",allow_pickle=False) as f:
        inherited=f["splits"][1]
    # The archived G7 masks are terrain-valid subsets of the frozen G12 geography.
    train,test=parts
    with np.load(g7/"C11_Terrain_Physical13_Final10m.npz",allow_pickle=False) as f:
        valid=f["valid"].all(0)
    check(np.array_equal(inherited,np.stack((train&valid,test&valid,~(train|test)&valid))),
          "Frozen Q1 geographic mask intersected with terrain validity does not match G7")
    result=[]
    for o in qa["objects"]:
        outputs=[]
        for w in windows:
            xy=np.asarray(w,dtype=np.int64)
            x,m,_=api.features(o["source"],g7,parts,xy,xy[:,0]*431+xy[:,1],np.asarray(run["affine_gdal"]))
            check(x.shape==(len(w),3,36) and m.shape==(len(w),3) and m.any(1).all(),
                  "Object tokens missing on checked positive context")
            check(np.isfinite(x).all() and not x[~m].any(),"Unexpected padded token contents")
            outputs.append((x,m))
        pairs=[[index[rc] for rc in shared] for index in indexes]
        overlap=all(np.array_equal(outputs[0][k][pairs[0]],outputs[j][k][pairs[j]])
                    for k in (0,1) for j in (1,2))
        u=outputs[2][1]
        result.append({"source":o["source"],"state":"PASS_OBJECT_SLOT_REPLAY" if overlap else "HOLD_OBJECT_SLOT_MISMATCH",
                       "union_centers":len(union),"raw_object_tokens":int(u.sum()),
                       "overlap_centers":len(shared),"identical_payload_and_masks":overlap})
    write(private/"G10_OBJECT_SLOT_QA.json",dict(state="G10_OBJECT_ONLY_CHECK",
        pinned_prepare_git_blob=common.git_blob(Path(api.__file__)),
        pinned_prepare_sha256=digest(Path(api.__file__)),sources=result,seconds=round(time.perf_counter()-started,6),
        fits_normalizers=False,slotted_full_model_input=False,inference_calls=0))
    for r in result:
        print(r["source"],r["state"],r["raw_object_tokens"],r["overlap_centers"])


if __name__=="__main__":
    os.umask(0o077)
    main(Path(sys.argv[1]).resolve())
