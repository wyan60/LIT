"""G18-2 locked descriptive comparison; reads new native values only after receipt PASS."""
import csv
import os
from pathlib import Path
import sys

import numpy as np
from scipy.spatial.distance import pdist
from scipy.stats import rankdata, spearmanr

from g18_2_design import coords, descriptor, groups, need, now, read, sha, write


def rho(a,b):
    if len(a)<12 or not np.ptp(a) or not np.ptp(b):
        return None
    return float(spearmanr(a,b).statistic)


def residual_rho(ld,fd,strata):
    if len(ld)<12 or len(np.unique(strata))<2:
        return None
    a,b=rankdata(ld),rankdata(fd)
    for k in np.unique(strata):
        mask=strata==k
        a[mask]-=a[mask].mean();b[mask]-=b[mask].mean()
    if not np.ptp(a) or not np.ptp(b):
        return None
    return float(np.corrcoef(a,b)[0,1])


def distances(fields):
    centered=fields.astype(float)-fields.mean(axis=0,dtype=float)
    scale=centered.std(axis=0)
    use=scale>1e-12
    if not use.any():
        return np.zeros(len(fields)*(len(fields)-1)//2)
    return pdist(centered[:,use]/scale[use])/np.sqrt(use.sum())


def output_csv(path,rows):
    cols=list(dict.fromkeys(k for r in rows for k in r))
    with path.open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)


def primary(block, coords_xy, z, x, use, expected_comparable):
    on=use[:,8:11].any(1)
    fude=descriptor(x[:,8:11],use[:,8:11])[on]
    t=x[on,0,:13]
    # Use the same Fude-positive rows in all main and terrain/S2 control contrasts.
    dd=pdist(coords_xy[on])*10
    bd=groups(dd)
    ld=pdist(z[on])
    fd=distances(fude)
    td=distances(t)
    out=[];mask_accepted=np.zeros(len(ld),bool);g=np.full(len(ld),-1,int)
    for band in range(5):
        mask=bd==band
        if mask.sum()<12:continue
        pivot=float(np.median(td[mask]))
        for high in (False,True):
            chosen=mask&((td>pivot) if high else (td<=pivot))
            if chosen.sum()<12:continue
            g[chosen]=2*band+int(high)
            mask_accepted|=chosen
            pivot_f=float(np.median(fd[chosen]))
            hi=chosen&(fd>pivot_f);lo=chosen&(fd<=pivot_f)
            balance=(float(td[hi].mean()-td[lo].mean()) if min(hi.sum(),lo.sum())>=12 else None)
            out.append(dict(block=block,geo_distance_bin=band,terrain_split="HIGH" if high else "LOW",
                pairs=int(chosen.sum()),terrain_min=float(td[chosen].min()),terrain_max=float(td[chosen].max()),
                pair_spearman=rho(ld[chosen],fd[chosen]),high_parcel_pairs=int(hi.sum()),low_parcel_pairs=int(lo.sum()),
                terrain_mean_high_minus_low_parcel=balance,
                high_minus_low_parcel_latent_median=float(np.median(ld[hi])-np.median(ld[lo])) if balance is not None else None))
    need(expected_comparable and on.sum()>=16 and len(np.unique(fude,axis=0))>=2,"Fixed analysis support check")
    by_band=np.bincount(bd,minlength=5)
    keep=np.isin(bd,np.flatnonzero(by_band>=12))
    primary=dict(block=block,fude_centers=int(on.sum()),fude_positive_pairs=len(ld),
        primary_pairs=int(keep.sum()),primary_distance_bins=int((by_band>=12).sum()),
        primary_rank_r=residual_rho(ld[keep],fd[keep],bd[keep]),
        terrain_adjusted_pairs=int(mask_accepted.sum()),terrain_adjusted_strata=len(out),
        terrain_adjusted_rank_r=residual_rho(ld[mask_accepted],fd[mask_accepted],g[mask_accepted]))
    return primary,out


def describe_block(block,rc,z,x,use):
    d=pdist(rc)*10; dz=pdist(z); b=groups(d)
    centered=z.astype(float)-z.mean(0,dtype=float)
    spectrum=np.linalg.svd(centered,compute_uv=False)**2
    total=spectrum.sum()
    share=spectrum/total if total>1e-14 else np.zeros(len(spectrum))
    rank=float(np.exp(-np.sum(share[share>0]*np.log(share[share>0])))) if total>1e-14 else 0.0
    controls=[]
    active=use[:,8:11].any(1)
    for name,v in [("TERRAIN13",x[:,0,:13]),("MASKED_S2_NEIGHBOR",x[:,1:5,:10].reshape(len(x),-1)),
                   ("H27_BUILDING",descriptor(x[:,5:8],use[:,5:8]))]:
        keep=(active&use[:,5:8].any(1)) if name=="H27_BUILDING" else active
        rc0=rc[keep]; bb=groups(pdist(rc0)*10)
        l=pdist(z[keep]); fd=distances(v[keep])
        groups_ok=np.flatnonzero(np.bincount(bb,minlength=5)>=12)
        k=np.isin(bb,groups_ok)
        controls.append(dict(block=block,factor=name,n_centers=int(keep.sum()),pairs=int(k.sum()),
                             within_distance_rank_r=residual_rho(l[k],fd[k],bb[k])))
    bands=[dict(block=block,geo_distance_bin=i,pairs=int((b==i).sum()),median=float(np.median(dz[b==i])))
           for i in range(5) if (b==i).any()]
    return dict(block=block,effective_rank=rank,pc1_share=float(share[0]) if rank else None,
                pc3_cumulative=float(share[:3].sum()) if rank else None,
                n_centers=len(rc),collapse=not bool(rank)),controls,bands


def main(root):
    p=root/"restricted"; safe=root/"safe"
    lock=read(safe/"G18_2_EXECUTION_LOCK.json")
    for n,fp in lock["sha256"].items():
        need(sha(safe/n)==fp,"Frozen execution changed")
    a=read(p/"native_q3/NATIVE_INFERENCE_RESULT.json")
    selection=read(p/"TILE_SELECTION.json")
    support=read(p/"G18_2_READY_FOR_INPUT.json")
    inp=p/"G18_2_PRIVATE_GEO_INPUT.npz"
    zfile=p/"native_q3/GEO_PRIVATE_EMBEDDINGS.npz"
    need(a["status"]=="MPS_GEO_PASS" and a["optimizer_updates"]==0 and a["fold"]=="Q3"
         and a["selection_sha256"]==sha(p/"TILE_SELECTION.json") and sha(inp)==a["input_sha256"]
         and sha(zfile)==a["output_sha256"],"Missing or unbound actual native output")
    with np.load(inp,allow_pickle=False) as d,np.load(zfile,allow_pickle=False) as u:
        keys=d["blocks"]; xv=d["x"];use=d["source_mask"];z=u["geo"]
        need(np.array_equal(keys,u["blocks"]) and z.shape==(len(keys),64,64)
             and np.isfinite(z).all(),"Native values or block order mismatch")
    rows=[];terrain=[];controls=[];shape=[];bins=[]
    for name,zz,xx,mask in zip(keys,z,xv,use):
        j=int(name[1:])-1
        rc=coords(selection["tile_upper_left_rc"][j])
        r,s=primary(str(name),rc,zz,xx,mask,support["comparable_blocks"][j])
        desc,fc,ds=describe_block(str(name),rc,zz,xx,mask)
        rows.append(r);terrain.extend(s);controls.extend(fc);shape.append(desc);bins.extend(ds)
    dest=root/"qa/native_analysis"
    dest.mkdir(mode=0o700,exist_ok=False)
    write_tables={"PRIMARY.csv":rows,"TERRAIN_STRATA.csv":terrain,"CONTROLS.csv":controls,"DIAGNOSTICS.csv":shape,
                  "DISTANCE_BINS.csv":bins}
    for name,content in write_tables.items():
        if content:output_csv(dest/name,content)
    values=[r["primary_rank_r"] for r in rows if r["primary_rank_r"] is not None]
    loo=[float(np.median(values[:j]+values[j+1:])) for j in range(len(values))] if len(values)>1 else []
    direction=("CONSISTENT_POSITIVE_DESCRIPTIVE" if len(values)==len(rows) and loo and min(loo)>0 else
               "MIXED_OPPOSITE_OR_UNDEFINED")
    write(dest/"FROZEN_NUMBERS.json",dict(state="EXPLORATORY_DESCRIPTIVE_NOT_TESTED",frozen_at=now(),
          native_receipt_sha=sha(p/"native_q3/NATIVE_INFERENCE_RESULT.json"),n_blocks=len(rows),
          pooled_block_median=float(np.median(values)) if values else None,
          block_range=[min(values),max(values)] if values else None,
          leave_one_block_out_median_range=[min(loo),max(loo)] if loo else None,
          direction=direction,knowledge_core_read=False,num_csv_sha256={f.name:sha(f) for f in dest.glob("*.csv")}))
    print("G18-2 descriptive numerical results frozen; independent reference NOT_TESTED")


if __name__=="__main__":
    os.umask(0o077)
    main(Path(sys.argv[1]).resolve())
