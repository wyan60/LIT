"""Build private and aggregate views from verified archived data."""
import copy
import csv
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import sys

import numpy as np
import analysis_engine as ae
import data_adapter as da
import public_summary_adapter as pub

os.umask(0o077)
safe=Path(__file__).resolve().parent
run=safe.parent
private=run/"restricted"
def dump(p,value):
    with p.open("x") as f:json.dump(value,f,ensure_ascii=False,allow_nan=False,separators=(",",":"));f.write("\n")
def table(p,rows):
    with p.open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
pins=da.select_pins()
protected={str(p.relative_to(da.WS)):s for p,s in pins.items()}
protocol=da.read(safe/"IMPLEMENTATION_PROTOCOL.json")
lock=dict(locked_at=datetime.now().astimezone().isoformat(),upstream_sha256=protected,
    implementation_sha256={n:da.sha(safe/n) for n in
      ("IMPLEMENTATION_PROTOCOL.json","lit_module_contract.json","analysis_engine.py","data_adapter.py",
       "public_summary_adapter.py","integration_bridge.js","build_numeric.py")})
dump(safe/"G27E_BUILD_LOCK.json",lock)
sets,evidence=da.load(pins)
cross_fail=False
try:ae.fit(np.ones((3,63)),"CENTER")
except ValueError:cross_fail=True
assert cross_fail
assert ae.fit(np.ones((64,64)),"CENTER")["state"]=="COLLAPSE"
a=np.zeros((64,64));a[:,0]=np.arange(64)
assert np.isclose(ae.fit(a,"CENTER")["effective_rank"],1.)
shared={"scientific_status":evidence["science"],"evidence":evidence["relations"],
        "sources":evidence["sources"],
        "navigation":{"g27":"https://github.com/wyan60/LIT/tree/a85d0490eda44a6044cda266310435f4579f6270/LIT_Phase5_Local_GeoFM/G27_20270102_190219_08c710d3/v1",
                      "g26":"https://github.com/wyan60/LIT/tree/31a822ea3a010a88dafe1fa8528f5e6a1b804b64/LIT_Phase5_Local_GeoFM/G26_20270102_190219_08c710d3/v1"}}
prd={**shared,"access":"LOCAL_TRUSTED_PRIVATE","collections":[]}
pud={**shared,"access":"PUBLIC_AGGREGATE","collections":[]}
summaries=[];variance=[];pc_cohorts=[]
for c in sets:
    d=c["descriptor"]
    results=ae.analyze(c["z"])
    assert all((f["state"]=="COLLAPSE")==("BLIND" in d["context_mode"]) for f in results["fits"].values())
    fits={k:{n:v for n,v in r.items() if n!="scores"} for k,r in results["fits"].items()}
    d["derived_sha"]=hashlib.sha256(json.dumps(fits,sort_keys=True).encode()).hexdigest()
    privrows=[]
    for j,(r,col) in enumerate(c["local_rc"]):
        m=c["observed"][j];u=c["kept"][j]
        privrows.append(dict(cell_id=f"{d['window_id']}-C{j+1:03}",local_rc=[int(r),int(col)],
          local_cluster_id=int(c["labels"][j]),supports={k:{"observed":bool(np.any(m[s])),"used":bool(np.any(u[s]))}
               for k,s in (("terrain",slice(0,1)),("spectral",slice(1,5)),("building",slice(5,8)),("parcels",slice(8,11)))},
          components={k:v[j].tolist() for k,v in results["display"].items()},
          pc_score={k:None if v["scores"] is None else v["scores"][j].tolist() for k,v in results["fits"].items()}))
    prd["collections"].append({"descriptor":{**d,"permitted_access":"LOCAL_TRUSTED_PRIVATE"},"fits":fits,"rows":privrows})
    for k,f in fits.items():
        row=dict(dataset_id=d["dataset_id"],window=d["window_id"],fold=d["fold"],context=d["context_mode"],
                 preprocessing=k,n=d["n_centers"],state=f["state"],effective_rank=f["effective_rank"],source_run=d["source_run_id"],
                 checkpoint_sha=d["checkpoint_id"])
        if not d["public_summary_available"]:
            continue
        summaries.append(row)
        for j in range(10):
            variance.append({**row,"pc":j+1,**{q:(f[q][j] if f[q] is not None else None) for q in ("variance","cumulative","eigenvalues")}})
    if d["public_summary_available"]:
        macros=pub.summary(c,results)
        pud["collections"].append({"descriptor":{**d,"permitted_access":"PUBLIC_AGGREGATE"},"fits":fits,"macros":macros})
        for j in sorted(set(c["labels"])):
            m=c["labels"]==j
            pc_cohorts.append(dict(window=d["window_id"],dataset=d["dataset_id"],local_cluster=int(j),n=int(m.sum()),
                fude=int(c["observed"][m,8:11].any(axis=1).sum()),h27=int(c["observed"][m,5:8].any(axis=1).sum()),
                pc_score_ranges="MAC_PRIVATE_ONLY"))
pub.validate_public(pud)
negative_checks={}
for label,inject in {
    "point_id":lambda d:d["collections"][0]["macros"][0].update(cell_id="x"),
    "full_row":lambda d:d["collections"][0]["macros"][0]["band_means"].update(RAW=[0]*64),
    "subset":lambda d:d["collections"][0]["descriptor"].update(window_id="Q1_A"),
    "point_scores":lambda d:d["collections"][0]["fits"]["CENTER"].update(scores=[[0,0,0]])
}.items():
    clone=copy.deepcopy(pud);inject(clone)
    try:pub.validate_public(clone)
    except ValueError:negative_checks[label]="REJECTED"
    else:raise RuntimeError(label+" privacy regression")
assert all(da.sha(p)==s for p,s in pins.items())
dump(private/"G27E_PRIVATE_DATA.json",prd)
dump(safe/"G27E_PUBLIC_DATA.json",pud)
table(safe/"PCA_SUMMARY.csv",summaries)
table(safe/"EXPLAINED_VARIANCE.csv",variance)
table(safe/"CLASS_SUPPORT.csv",pc_cohorts)
table(safe/"DATASET_DESCRIPTORS.csv",[
    dict(dataset=v["descriptor"]["dataset_id"],window=v["descriptor"]["window_id"],n=v["descriptor"]["n_centers"],
         context=v["descriptor"]["context_mode"],fold=v["descriptor"]["fold"],dimensions=64,scope="PUBLIC_AGGREGATE",
         epoch="H27 2015 / S2 2017 / Fude 2021 / terrain unknown",
         checkpoint=v["descriptor"]["checkpoint_id"],derived_sha=v["descriptor"]["derived_sha"]) for v in pud["collections"]])
dump(safe/"G27E_NUMERIC_QA.json",dict(sets_private=len(prd["collections"]),sets_public=len(pud["collections"]),
        pca_fits=2*len(sets),numeric_tests=["covariance_eigenvalue_parity","SVD_orthogonality","explained_variance_sum",
        "cumulative_monotonic","rank_bounds","score_variance_parity","collapse_undefined","bad_shape_rejected",
        "same_fold_window_only","two_separate_checkpoints"],privacy_negatives=negative_checks,
        protected_sources_verified=len(pins),source_changes=0,training_calls=0,inference_calls=0))
