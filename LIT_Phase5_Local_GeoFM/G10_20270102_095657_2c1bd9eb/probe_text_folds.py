"""Choose a single pilot fold by support eligibility alone, before model training."""
from pathlib import Path
import sys,time
import numpy as np
from scipy.ndimage import minimum_filter
from prepare_g10 import TERRAIN,S2,TERRAIN_RADIUS,S2_RADIUS,STEP,OFFSETS,rectangle_ok,hashed_text,csv_out,write
from text_g10 import prepare

run,g7=map(Path,sys.argv[1:3]); clock=time.monotonic()
with np.load(g7/(TERRAIN+".npz"),allow_pickle=False) as f:
    tm=f["valid"].all(0);grid=f["transform"]
with np.load(g7/(S2+".npz"),allow_pickle=False) as f:
    sm=f["valid"].all(0)
h,w=tm.shape
rr,cc=np.indices((h,w))
rows=[]
for fold in range(4):
    r0=0 if fold<2 else h//2
    r1=h//2 if fold<2 else h
    c0=0 if fold%2==0 else w//2
    c1=w//2 if fold%2==0 else w
    held=(rr>=r0)&(rr<r1)&(cc>=c0)&(cc<c1)
    train=~((rr>=r0-32)&(rr<r1+32)&(cc>=c0-32)&(cc<c1+32))
    regions=[train,held]
    centers=[]
    for region in regions:
        terr=minimum_filter(region,size=2*TERRAIN_RADIUS+1,mode="constant",cval=0)
        s2=minimum_filter(region,size=2*S2_RADIUS+1,mode="constant",cval=0)&sm
        xy=np.argwhere(terr&tm&s2&(rr%STEP==0)&(cc%STEP==0))
        local=xy[:,None,:]+OFFSETS[None]
        xy=xy[s2[local[:,:,0],local[:,:,1]].all(1)]
        centers.append(xy)
    _,_,out=prepare(run/"restricted",regions,np.concatenate(centers),grid,36,rectangle_ok,hashed_text)
    a,b=out.get("anchors_train_heldout",[0,0])
    rows.append(dict(fold=f"Q{fold}",train_centers=len(centers[0]),heldout_centers=len(centers[1]),train_text_anchors=a,heldout_text_anchors=b))
eligible=[x for x in rows if min(x["train_text_anchors"],x["heldout_text_anchors"])>=4]
chosen=max(eligible,key=lambda x:(min(x["train_text_anchors"],x["heldout_text_anchors"]),-int(x["fold"][1]))) if eligible else rows[0]
csv_out(run/"safe/G10_FOLD_COVERAGE.csv",rows)
write(run/"safe/G10_FOLD_SELECTION.json",dict(chosen=chosen["fold"],seconds=round(time.monotonic()-clock,4),
    criterion="At least four aggregate text anchors per side; maximize smaller side; fixed Q index tie breaker. If none qualify, Q0 natural/object pilot.",
    limitation="Coverage-driven selection; no model predictions, no target values and no claim of representative all-fold performance.",
    full_three_group_candidate=bool(eligible)))
print(chosen)
