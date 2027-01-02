"""Form exploratory local partitions of archived GeoFM outputs, without model inference."""
import csv
from datetime import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import time

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import cdist
import sklearn
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score

safe=Path(__file__).resolve().parent
ws=safe.parents[3]
g19=ws/"LIT_Phase5_G19_Runs/G19_20270102_165400_82fe9361/safe"
g15=ws/"LIT_Phase5_G15_Runs/G15_20270102_131539_a7292554/safe"
def now(): return datetime.now().astimezone().isoformat()
def sha(p):
    with p.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
def jsonwrite(n,x):
    with (safe/n).open("x") as f: json.dump(x,f,indent=2,allow_nan=False);f.write("\n")
def csvwrite(n,x):
    with (safe/n).open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in x for k in r)));w.writeheader();w.writerows(x)
def verify_sums(p):
    row=next(x for x in (p.parent/"SHA256SUMS").read_text().splitlines() if x.split()[-1]==p.name)
    assert sha(p)==row.split()[0],p.name

start=now(); ticking=time.perf_counter()
glock=json.loads((g19/"G19_PRE_ANALYSIS_LOCK.json").read_text())
loader=g19/"analyze_g19.py"
assert sha(loader)==glock["code_sha256"]
g15ref=g15/"G15_FULL_GRID_FEASIBILITY.json"
verify_sums(g15ref)
# Verify only the pinned dense inputs, bindings, and checkpoint bytes this stage inherits.
pins={p:v for p,v in glock["source_sha256"].items() if
      p.endswith((".npz",".pt","TILE_SELECTION.json","G17_ANALYSIS_PROTOCOL.json",
                  "MODEL_INPUT_QA.json","G20_FINAL_RUN_MANIFEST.json","NATIVE_INFERENCE_RESULT.json"))}
for p,v in pins.items(): assert sha(ws/p)==v,p
assert len([p for p in pins if p.endswith(".npz")])==4
jsonwrite("PREREGISTRATION_LOCK.json",dict(fixed_at=now(),protocol_sha256=sha(safe/"PREREGISTRATION.json"),
    code_sha256=sha(Path(__file__)),g19_loader_sha256=sha(loader),pinned_dense_source_sha256=pins,
    g15_feasibility_sha256=sha(g15ref),locked_before_dense_array_open=True))
spec=importlib.util.spec_from_file_location("archive_g19",loader)
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
r1,x1,m1,z1=g.read_q1()
r3,x3,m3,z3=g.read_q3()
assert (len(r1),r3.shape)==(96,(4,64,2))
rng=np.random.default_rng(232024)
def fit(a,k,seed): return KMeans(n_clusters=k,random_state=seed,n_init=10).fit(a)
def mean(v): return float(np.mean(v)) if len(v) else None
metrics=[]; sens=[]; areas=[]; scheme=[]; edges=[]; private={}
views=[("Q1_UNION",r1,x1,m1,z1[g.GEO],z1[g.VISIBLE])]
views.extend((f"Q3_B{i+1}",rc,x,m,z,None) for i,(rc,x,m,z) in enumerate(zip(r3,x3,m3,z3)))
for name,rc,x,use,z,visible in views:
    arr=z.astype(float)-z.mean(0,dtype=float)
    assert len(np.unique(arr,axis=0))>=4 and arr.shape==(len(rc),64)
    graph=np.abs(rc[:,None,:]-rc[None,:,:]).sum(2)==1
    a,b=np.where(np.triu(graph,1))
    assert len(a)==(172 if name=="Q1_UNION" else 112)
    kg=fit(arr,3,42); y=kg.labels_
    assert len(np.unique(y))==3
    private[name+"_rc"]=rc
    private[name+"_labels"]=y
    border=y[a]!=y[b]
    placebos=[float(np.mean(v[a]==v[b])) for v in (rng.permutation(y) for _ in range(199))]
    cont=np.sum(graph,axis=1)
    assert (cont>=2).all()
    metrics.append(dict(window=name,n=len(rc),k=3,components=connected_components(csr_matrix(graph&(y[:,None]==y[None,:])),directed=False)[0],
                        rook_edges=len(a),crossing_edges=int(border.sum()),same_edge_fraction=float((~border).mean()),
                        fixed_count_permutation_median=float(np.median(placebos)),
                        fixed_count_permutation_p05=float(np.quantile(placebos,.05)),
                        fixed_count_permutation_p95=float(np.quantile(placebos,.95)),
                        centered_silhouette=float(silhouette_score(arr,y))))
    for k in (2,4):
        alt=fit(arr,k,42).labels_
        sens.append(dict(window=name,method=f"K{k}",replicate=42,n_fit=len(arr),n_compared=len(arr),ari_full=float(adjusted_rand_score(y,alt))))
    for seed in (43,44,45,46):
        alt=fit(arr,3,seed).labels_
        sens.append(dict(window=name,method="seed",replicate=seed,n_fit=len(arr),n_compared=len(arr),ari_full=float(adjusted_rand_score(y,alt))))
    _,_,v=np.linalg.svd(arr,full_matrices=False)
    pca=fit(arr@v[:3].T,3,42).labels_
    ward=AgglomerativeClustering(n_clusters=3,linkage="ward",connectivity=csr_matrix(graph)).fit_predict(arr)
    cases={"PCA3":pca,"ROOK_WARD":ward}
    if visible is not None:
        cases["VISIBLE"]=fit(visible.astype(float)-visible.mean(0,dtype=float),3,42).labels_
    for label,z_alt in cases.items():
        sens.append(dict(window=name,method=label,replicate=42,n_fit=len(arr),n_compared=len(arr),ari_full=float(adjusted_rand_score(y,z_alt))))
    rc0=rc-rc.min(0)
    groups=rc0//4
    chunks=np.unique(groups,axis=0)
    assert set(np.unique(groups,axis=0,return_counts=True)[1])=={16}
    for j in range(10):
        exclude=chunks[rng.choice(len(chunks),size=2,replace=False)]
        omitted=np.any((groups[:,None,:]==exclude[None,:,:]).all(axis=2),axis=1)
        model=fit(arr[~omitted],3,42)
        guess=np.argmin(cdist(arr,model.cluster_centers_),axis=1)
        sens.append(dict(window=name,method="DROP_TWO_BLOCKS",replicate=j+1,n_fit=int((~omitted).sum()),
                         n_compared=len(arr),n_omitted=int(omitted.sum()),
                         ari_full=float(adjusted_rand_score(y,guess)),
                         ari_omitted=float(adjusted_rand_score(y[omitted],guess[omitted]))))
    for label in range(3):
        m=y==label
        sub=graph[np.ix_(m,m)]
        areas.append(dict(window=name,local_id=label,n_centers=int(m.sum()),nominal_sample_area_m2=int(m.sum())*100,
                          n_components=connected_components(csr_matrix(sub),directed=False)[0],
                          fude_supported=int(use[m,8:11].any(axis=1).sum()),
                          h27_supported=int(use[m,5:8].any(axis=1).sum())))
    for i,j in chunks:
        m=(groups==[i,j]).all(axis=1)
        count=np.bincount(y[m],minlength=3)
        scheme.append(dict(window=name,relative_macro_row=int(i),relative_macro_col=int(j),dominant_id=int(count.argmax()),
                           purity=float(count.max()/len(y[m])),ties=int((count==count.max()).sum())))
    f=use[:,8:11].any(1);h=use[:,5:8].any(1)
    dist=np.linalg.norm(x[a,0,:13]-x[b,0,:13],axis=1)/np.sqrt(13)
    for lbl,u in (("interior",~border),("crossing",border)):
        edges.append(dict(window=name,edge_type=lbl,edges=int(u.sum()),mean_terrain_distance=mean(dist[u]),
                          fude_both_positive=int((u&f[a]&f[b]).sum()),h27_both_positive=int((u&h[a]&h[b]).sum())))
with (safe.parent/"restricted/G23_LOCAL_LABELS.npz").open("xb") as f:
    np.savez_compressed(f,**private)
for suffix,rows in (("INTERNAL_STRUCTURE",metrics),("SENSITIVITY",sens),("LOCAL_AREA",areas),
                    ("COARSE_SCHEMATICS",scheme),("EDGE_SUPPORT",edges)):
    csvwrite("G23_"+suffix+".csv",rows)
prior=json.loads(g15ref.read_text())
total=sum(r["n"] for r in metrics)
jsonwrite("G23_RUN_MANIFEST.json",dict(run_id=safe.parent.name,stage=23,start=start,end=now(),runtime_seconds=time.perf_counter()-ticking,
    numpy=np.__version__,sklearn=sklearn.__version__,stage_status="LOCAL_PARTITIONS_FORMED_EXPLORATORY",
    centers=total,n_windows=len(metrics),nominal_roi=prior["scope"]["nominal_cells"],full_region="NOT_RUN",
    raw_single_layer_fp32_bytes=prior["planning_cost"]["raw_fp32_bytes_one_full_layer"],
    archive_labels_sha256=sha(safe.parent/"restricted/G23_LOCAL_LABELS.npz"),
    prereg_lock_sha256=sha(safe/"PREREGISTRATION_LOCK.json"),new_model_training_updates=0,new_model_inferences=0,
    model_or_taxonomy_adoption="HOLD",class_names="NONE_LOCAL_IDS_ONLY"))
