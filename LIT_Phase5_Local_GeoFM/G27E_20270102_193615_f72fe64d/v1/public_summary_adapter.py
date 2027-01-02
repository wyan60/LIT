"""Project private data into explicit aggregate-only rows."""
from collections import Counter
import numpy as np

def summary(collection,analysis):
    d=collection["descriptor"]
    assert d["public_summary_available"]
    groups=collection["local_rc"]//4
    out=[]
    for i,j in sorted(set(map(tuple,groups))):
        m=(groups==[i,j]).all(axis=1)
        assert int(m.sum())==16
        c=Counter(int(x) for x in collection["labels"][m])
        label=min(c,key=lambda k:(-c[k],k))
        r=dict(macro_id=f"M{i+1}-{j+1}",schematic=[int(i),int(j)],n=16,
               dominant_local_id=label,dominant_fraction=round(c[label]/16,2),
               supports={"building":int(collection["observed"][m,5:8].any(1).sum()),
                         "parcels":int(collection["observed"][m,8:11].any(1).sum())},
               band_means={k:np.round(v[m].reshape(16,8,8).mean(axis=(0,2)),2).tolist() for k,v in analysis["display"].items()},
               pc_macro_mean={k:None if v["scores"] is None else np.round(v["scores"][m].mean(axis=0),2).tolist()
                              for k,v in analysis["fits"].items()})
        out.append(r)
    return out

def validate_public(doc):
    if doc["access"]!="PUBLIC_AGGREGATE" or len(doc["collections"])!=7:
        raise ValueError("wrong public collection scope")
    for c in doc["collections"]:
        if set(c)!={"descriptor","fits","macros"} or c["descriptor"]["window_id"] in ("Q1_A","Q1_B"):
            raise ValueError("point or overlapping subset in release")
        for f in c["fits"].values():
            if set(f)!={"state","variance","cumulative","eigenvalues","effective_rank"}:
                raise ValueError("individual PCA scores in release")
        for m in c["macros"]:
            if set(m)!={"macro_id","schematic","n","dominant_local_id","dominant_fraction","supports","band_means","pc_macro_mean"} or m["n"]!=16:
                raise ValueError("nonaggregate record")
            if any(len(x)!=8 for x in m["band_means"].values()):
                raise ValueError("nonaggregate component export")
    forbidden={"components","raw_embedding","cell_id","centers","coordinates","checkpoint_bytes","origin","longitude","latitude"}
    def check(v):
        if isinstance(v,dict):
            if set(v)&forbidden:raise ValueError("private field in release")
            for x in v.values():check(x)
        elif isinstance(v,list):
            for x in v:check(x)
    check(doc)
    return doc
