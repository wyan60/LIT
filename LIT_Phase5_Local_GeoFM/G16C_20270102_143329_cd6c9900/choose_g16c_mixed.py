"""Bounded G16C candidate choice, using only the registered first candidate's vicinity."""
import json
import os
from pathlib import Path
import sys

import numpy as np
import pyarrow.parquet as pq

from audit_g16c import check, qabox, tile_cells


def main(root):
    cfg=json.loads((root/"safe/G16C_CONFIG.json").read_text())
    g7=root.parent.parent/"LIT_Phase5_G7_Runs"/cfg["g7_run"]/"restricted"
    prior=root.parent/cfg["prior_run"]/"restricted/g16b_support_preflight/RESULT.json"
    a=json.loads(prior.read_text())["first_candidate"]
    origin=(a["row"],a["col"])
    catalog=root/"restricted/FIRST_SERIALIZED_CANDIDATE"
    old=json.loads((catalog/"BOUNDED_QA.json").read_text())
    check(old["selection_mixed"] is False,"Fallback only allowed after first candidate lacks a source group")
    pools=[]
    for source in cfg["source_kinds"]:
        array=pq.read_table(g7/(source+"_anchor_context.parquet"),columns=["anchor_id"])["anchor_id"].to_numpy()
        pools.append(set(map(int,np.unique(array))))
    with np.load(g7/"terrain_folds.npz",allow_pickle=False) as f:
        held=f["splits"][1,1]
    with np.load(g7/"C11_Terrain_Physical13_Final10m.npz",allow_pickle=False) as f:
        tv=held&f["valid"].all(0)
    with np.load(g7/"C11_Spectral2017_Final10m.npz",allow_pickle=False) as f:
        sv=held&f["valid"].all(0)
    habitat=np.argwhere(held)
    y0,x0=habitat.min(0)
    y1,x1=habitat.max(0)
    choices=[]
    for r in range(origin[0]-32,origin[0]+33,4):
        for c in range(origin[1]-32,origin[1]+33,4):
            if not(56<=r<=402-56-8 and 56<=c<=431-56-8):
                continue
            a=tile_cells(r,c);b=tile_cells(r,c+4)
            unique=a|b
            common=a&b
            union_ids={i*431+j for i,j in unique}
            common_ids={i*431+j for i,j in common}
            pos=[len(union_ids&pool) for pool in pools]
            both_common=len(common_ids&pools[0]&pools[1])
            both=len(union_ids&pools[0]&pools[1])
            if min(pos)==0 or both_common==0:
                continue
            slack=int(min(r-y0,y1-(r+7),c-x0,x1-(c+11))-56)
            if slack<0:
                continue
            distance=abs(r-origin[0])+abs(c-origin[1])
            choices.append(((-both_common,-both,-slack,distance,r,c),unique))
    choice=None
    inspected=0
    offsets=[(0,0),(-9,0),(9,0),(0,-9),(0,9)]
    for score,union in sorted(choices):
        inspected+=1
        if all(qabox(tv,r,c,56) for r,c in union) and all(qabox(sv,r+dr,c+dc,4) for r,c in union for dr,dc in offsets):
            choice=score
            break
    check(choice is not None,"No mixed candidate with archived G16B lattice/support rule in bounded neighborhood")
    overlap,union,slack,dist,r,c=choice
    record={"row":r,"col":c,"shape_a":[8,8],"shape_b":[8,8],"shared_cells":32,"union_cells":96,
            "rule":"Within ±32 cells of the first serialized candidate on the G16B stride-4 candidate lattice. "
                   "Rank mixed-link candidates by descending both-source common cells, then both-source union cells "
                   "and clearance beyond the 56-cell fold halo; tie by distance then row/column. "
                   "Verify the G16B eligibility predicate only for candidates tried before recording this one.",
            "candidate_pairs_globally_enumerated":False,"positive_ranked_candidates_in_local_neighborhood":len(choices),
            "candidate_pairs_checked_for_bounded_support":inspected,"clearance_beyond_halo_cells":-slack,
            "both_source_preliminary_common_links":-overlap,"both_source_preliminary_union_links":-union}
    with (root/"restricted/G16C_MIXED_CHOICE.json").open("x") as f:
        json.dump(record,f,indent=2)
        f.write("\n")
    print("MIXED_CANDIDATE_PASS",record["candidate_pairs_checked_for_bounded_support"],
          record["both_source_preliminary_common_links"],record["both_source_preliminary_union_links"],
          record["clearance_beyond_halo_cells"])


if __name__=="__main__":
    os.umask(0o077)
    main(Path(sys.argv[1]).resolve())
