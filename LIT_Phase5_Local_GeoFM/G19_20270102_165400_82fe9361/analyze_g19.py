"""Read pinned archives and write aggregate diagnostic tables, with no model runtime."""
import csv
import hashlib
import itertools
import json
import platform
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import scipy
from scipy.spatial.distance import pdist, squareform
from scipy.stats import rankdata

SAFE = Path(__file__).resolve().parent
WS = SAFE.parents[2]
G17 = "LIT_Phase5_G17_Runs/G17_20270102_152356_3ee3fb50/safe"
G18 = "LIT_Phase5_G18_Runs/G18_2_20270102_161212_9f01fa38"
G12 = "LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01"
G13 = "LIT_Phase5_G13_Runs/G13_20270102_121353_65eabc20/safe"
G15 = "LIT_Phase5_G15_Runs/G15_20270102_131539_a7292554/safe"
ARM = "TWO_GROUP_SIMULTANEOUS"
VISIBLE, GEO, BLIND = "VISIBLE_NEIGHBOR", "TARGET_HIDDEN_GEO_CONTEXT", "NO_CONTEXT_BLIND_CONTROL"
CONTEXTS = (VISIBLE, GEO, BLIND)
EPS = 1e-14


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def read(path):
    return json.loads(path.read_text())


def now():
    return datetime.now().astimezone().isoformat()


def write(name, value):
    with (SAFE / name).open("x") as f:
        json.dump(value, f, indent=2, allow_nan=False)
        f.write("\n")


def pin():
    q1 = read(WS / G17 / "G17_ANALYSIS_PROTOCOL.json")
    q1lock = read(WS / G17 / "G17A_LOCK.json")
    q3 = read(WS / G18 / "final_v1/G18_2_FINAL_RUN_MANIFEST.json")
    g16 = Path("LIT_Phase5_G16_Runs") / q1["upstream"]["g16c"] / "restricted"
    native = g16 / "G16D_derived_product_tile_v01"
    expected = {
        str(native/"PRIVATE_INPUT_TILES.npz"):q1lock["g16d_sha"]["PRIVATE_INPUT_TILES.npz"],
        str(native/"PRIVATE_TILE_EMBEDDINGS.npz"):q1lock["g16d_sha"]["PRIVATE_TILE_EMBEDDINGS.npz"],
        str(native/"MODEL_INPUT_QA.json"):q1lock["g16d_sha"]["MODEL_INPUT_QA.json"],
        str(g16/"TILE_SELECTION.json"):read(WS/native/"MODEL_INPUT_QA.json")["selection_sha256"],
        G17+"/G17_ANALYSIS_PROTOCOL.json":q1lock["protocol_sha256"],
        G17+"/G17A_CONDITIONS.csv":q1lock["measured_sha256"]["G17A_CONDITIONS.csv"],
        G18+"/restricted/G18_2_PRIVATE_GEO_INPUT.npz":q3["native_inference"]["input_sha256"],
        G18+"/restricted/native_q3/GEO_PRIVATE_EMBEDDINGS.npz":q3["native_inference"]["output_sha256"],
        G18+"/restricted/TILE_SELECTION.json":q3["native_inference"]["selection_sha256"],
        G18+"/restricted/native_q3/NATIVE_INFERENCE_RESULT.json":q3["frozen_analysis"]["native_receipt_sha"],
        G18+"/qa/native_analysis/FROZEN_NUMBERS.json":q3["frozen_numbers_sha256"],
        G12+"/safe/G12_PREREGISTRATION.json":"4793660b80dfaf2c10e790530b444ff2035f2ea0ac1940d345864ba1e17c755f"
    }
    for fold in ("Q1","Q3"):
        model = G12+f"/restricted/{fold}/native_v1/{ARM}.pt"
        rec = read((WS/model).parent/"MANIFEST.json")
        upstream = read(WS/native/"MODEL_INPUT_QA.json") if fold=="Q1" else q3["native_inference"]
        assert upstream["arm"]==ARM and upstream["fold"]==fold
        assert upstream["checkpoint_sha256"]==rec["arms"][ARM]["checkpoint_sha256"]
        expected[model] = upstream["checkpoint_sha256"]
    for tag, folder, table in (
        ("G13", G13, "G13_LATENT_RANK_CROSS_FOLD.csv"),
        ("G15", G15, "G15_PCA_PRESERVATION.csv")
    ):
        line = next(s.split()[0] for s in (WS/folder/"SHA256SUMS").read_text().splitlines() if s.split()[-1]==table)
        expected[folder+"/"+table] = line
    for rel in (G18+"/final_v1/G18_2_FINAL_RUN_MANIFEST.json", G18+"/safe/G18_2_BLOCK_SEPARATION.csv"):
        expected[rel] = sha(WS/rel)
    for rel, digest in expected.items():
        assert sha(WS/rel)==digest, rel
    write("G19_PRE_ANALYSIS_LOCK.json", {"run_id":SAFE.parent.name,"fixed_at":now(),
        "no_array_opened":True,"no_knowledge_core_read":True,
        "plan_sha256":sha(SAFE/"PRE_REGISTRATION.json"),"code_sha256":sha(Path(__file__)),
        "source_sha256":expected})


def coords(origin, width=8):
    a,b=origin
    return np.asarray([(r,c) for r in range(a,a+8) for c in range(b,b+width)], dtype=int)


def read_q1():
    u = read(WS/G17/"G17_ANALYSIS_PROTOCOL.json")["upstream"]
    g = WS/"LIT_Phase5_G16_Runs"/u["g16c"]/"restricted"
    p = g/"G16D_derived_product_tile_v01"
    sel = read(g/"TILE_SELECTION.json")
    a, b = coords(sel["window_a_rc"]), coords(sel["window_b_rc"])
    rc = np.unique(np.vstack([a,b]),axis=0)
    assert rc.shape==(96,2) and tuple(np.ptp(rc,axis=0))==(7,11)
    ids = {tuple(v):i for i,v in enumerate(rc)}
    ma,mb=([ids[tuple(v)] for v in arr] for arr in (a,b))
    with np.load(p/"PRIVATE_INPUT_TILES.npz",allow_pickle=False) as f:
        x,use=f["union_x"],f["union_mask"]
        assert x.shape==(96,13,36) and use.shape==(96,13) and use.dtype==bool
        assert use[:,:5].all() and not use[:,11:].any() and np.isfinite(x).all() and not x[~use].any()
        for key,ix in zip(("a","b"),(ma,mb)):
            assert np.array_equal(f[key+"_x"],x[ix]) and np.array_equal(f[key+"_mask"],use[ix])
    with np.load(p/"PRIVATE_TILE_EMBEDDINGS.npz",allow_pickle=False) as f:
        z={k:f["union_"+k] for k in CONTEXTS}
        for k,v in z.items():
            assert v.shape==(96,64) and np.isfinite(v).all()
            assert all(np.array_equal(f[t+"_"+k],v[ix]) for t,ix in zip(("a","b"),(ma,mb)))
    return rc,x,use,z


def read_q3():
    p=WS/G18/"restricted"
    sel=read(p/"TILE_SELECTION.json")
    rc=np.stack([coords(o) for o in sel["tile_upper_left_rc"]])
    assert rc.shape==(4,64,2) and len(np.unique(rc.reshape(-1,2),axis=0))==256
    with np.load(p/"G18_2_PRIVATE_GEO_INPUT.npz",allow_pickle=False) as f, np.load(p/"native_q3/GEO_PRIVATE_EMBEDDINGS.npz",allow_pickle=False) as h:
        x,use,mask=f["x"],f["source_mask"],f["geo_mask"]
        z=h["geo"]
        assert np.array_equal(f["blocks"],h["blocks"]) and list(f["blocks"])==["B1","B2","B3","B4"]
        assert x.shape==(4,64,13,36) and z.shape==(4,64,64) and np.isfinite(x).all() and np.isfinite(z).all()
        assert use.shape==mask.shape==(4,64,13) and mask.dtype==use.dtype==bool and not mask[:,:,1:5].any()
        assert mask[:,:,0].all() and not mask[:,:,11:].any() and np.array_equal(mask[:,:,5:11],use[:,:,5:11])
    return rc,x,use,z


def spectrum(matrix, scale=False):
    x=matrix.astype(np.float64)
    x=x-x.mean(axis=0)
    if scale:
        sd=x.std(axis=0)
        x=np.divide(x,sd,out=np.zeros_like(x),where=sd>1e-8)
    _,s,v=np.linalg.svd(x,full_matrices=False)
    lam=s*s/(len(x)-1)
    total=lam.sum()
    p=lam/total if total>EPS else np.zeros_like(lam)
    positive=p[p>0]
    def nr(limit):
        return int((s>limit*s[0]).sum()) if total>EPS else 0
    result=dict(n=len(x),variance=float(total),collapse=bool(total<=EPS),
                effective_rank=float(np.exp(-np.sum(positive*np.log(positive)))) if len(positive) else 0.,
                pc1=float(p[0]),pc3=float(p[:3].sum()),
                participation=float(1/np.sum(p*p)) if len(positive) else 0.,
                rank_rel_1e5=nr(1e-5),rank_rel_1e4=nr(1e-4))
    return result,p,v,x


def bins(d):
    return np.select([d==10,d<=20,d<=40,d<=60],[0,1,2,3],default=4)


def nearest(d):
    v=squareform(d)
    np.fill_diagonal(v,np.inf)
    return np.argsort(v,axis=1,kind="stable")[:,:4]


def moran(score, graph):
    v=score-score.mean()
    ss=v@v
    return float(len(v)*(v@graph@v)/(graph.sum()*ss)) if ss>EPS else None


def geo_metrics(rc,x,v,raw,rem):
    geo=pdist(rc)*10
    d={k:pdist(a) for k,a in (("RAW",raw),("PC1_REMOVED",rem))}
    graph=squareform(geo==10)
    nns={}
    results=[]
    for j,(kind,dist) in enumerate(d.items()):
        collapse=float(np.square((raw,rem)[j]).sum()/(len(x)-1))<=EPS
        nn=nearest(dist) if not collapse else None
        if nn is not None:
            nns[kind]=nn
        row=dict(space=kind,collapse=collapse,pairs=len(dist),nearest_null_4_over_n_minus_1=4/(len(x)-1),
                 directed_10m_edges=int(graph.sum()),hit_10m=None,
                 distance_p10=float(np.quantile(dist,.1)),distance_median=float(np.median(dist)),
                 distance_p90=float(np.quantile(dist,.9)),moran_i=moran(x@v[j],graph) if not collapse else None,
                 full_residual_knn_jaccard=None)
        if nn is not None:
            row["hit_10m"]=float(graph[np.arange(len(x))[:,None],nn].sum()/graph.sum())
        if j==1 and len(nns)==2:
            sets=[len(set(a)&set(b))/len(set(a)|set(b)) for a,b in zip(nns["RAW"],nn)]
            row["full_residual_knn_jaccard"]=float(np.mean(sets))
        results.append(row)
    dist_rows=[]
    b=bins(geo)
    for kind,dist in d.items():
        for j in range(5):
            w=dist[b==j]
            dist_rows.append(dict(space=kind,band=j,pairs=len(w),median=float(np.median(w)) if len(w) else None))
    return results,dist_rows


def descriptor(x,m):
    count=m.sum(axis=1)
    return np.column_stack((count,np.where(m[...,None],x[...,:7],0).sum(axis=1)/np.maximum(count[:,None],1)))


def field_dist(x):
    x=x.astype(float)
    s=x.std(axis=0)
    k=s>1e-12
    return pdist((x[:,k]-x[:,k].mean(axis=0))/s[k])/np.sqrt(k.sum()) if k.any() else np.zeros(len(x)*(len(x)-1)//2)


def assoc(a,b,g):
    keys,c=np.unique(g,return_counts=True)
    good=keys[c>=12]
    keep=np.isin(g,good)
    if len(good)<2:
        return None,int(keep.sum()),len(good)
    a,b=rankdata(a[keep]),rankdata(b[keep])
    for k in good:
        w=g[keep]==k
        a[w]-=a[w].mean()
        b[w]-=b[w].mean()
    return (float(np.corrcoef(a,b)[0,1]) if np.ptp(a)>0 and np.ptp(b)>0 else None),int(keep.sum()),len(good)


def factors(rc,x,use,raw,rem):
    fude=use[:,8:11].any(axis=1)
    h27=use[:,5:8].any(axis=1)
    objf=descriptor(x[:,8:11],use[:,8:11])
    objb=descriptor(x[:,5:8],use[:,5:8])
    terrain=x[:,0,:13]
    out=[]
    for k,f,m in (("TERRAIN13",terrain,fude),("FUDE2021",objf,fude),("H27",objb,fude&h27)):
        b=bins(pdist(rc[m])*10)
        fd=field_dist(f[m])
        td=field_dist(terrain[m])
        strata=b.copy()
        for j in range(5):
            w=b==j
            if w.any():
                strata[w]=2*j+(td[w]>np.median(td[w]))
        for label,z in (("RAW",raw),("PC1_REMOVED",rem)):
            d=pdist(z[m])
            for method,g in ([("DISTANCE",b),("DISTANCE_AND_TERRAIN",strata)] if k=="FUDE2021" else [("DISTANCE",b)]):
                val,npairs,ng=assoc(d,fd,g)
                degenerate=float(np.square(z-z.mean(axis=0)).sum()/(len(z)-1))<=EPS
                if degenerate:
                    val=None
                out.append(dict(factor=k,space=label,conditioning=method,centers=int(m.sum()),
                                pairs_candidate=len(d),pairs_used=npairs,strata=ng,rank_r=val,
                                status="COLLAPSE" if degenerate else ("MEASURED" if val is not None else "INSUFFICIENT_OR_CONSTANT")))
    return out


def outcsv(name,rows):
    header=list(dict.fromkeys(k for r in rows for k in r))
    with (SAFE/name).open("x",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)


def analyze():
    start=now()
    t=time.perf_counter()
    lock=read(SAFE/"G19_PRE_ANALYSIS_LOCK.json")
    assert lock["plan_sha256"]==sha(SAFE/"PRE_REGISTRATION.json") and lock["code_sha256"]==sha(Path(__file__))
    for rel,d in lock["source_sha256"].items():
        assert sha(WS/rel)==d,rel
    r1,x1,m1,z1=read_q1()
    r3,x3,m3,z3=read_q3()
    rank=[];scree=[];geometry=[];dist=[];relations=[];axes={}; rawq3=[]
    def ranking(scope,z):
        for name,scale in (("CENTER",False),("ZSCORE",True)):
            row,p,v,x=spectrum(z,scale)
            rank.append(dict(scope=scope,scaling=name,**row))
            scree.extend(dict(scope=scope,scaling=name,pc=i,share=float(val)) for i,val in enumerate(p,1))
        return spectrum(z)
    def block(scope,rc,x,use,z):
        rawspec,_,v,raw=ranking(scope,z)
        rem=raw-np.outer(raw@v[0],v[0])
        summary,di=geo_metrics(rc,raw,v,raw,rem)
        geometry.extend(dict(scope=scope,**r) for r in summary)
        dist.extend(dict(scope=scope,**r) for r in di)
        relations.extend(dict(scope=scope,**r) for r in factors(rc,x,use,raw,rem))
        return v,raw
    for k,z in z1.items():
        block("Q1_"+k,r1,x1,m1,z)
    for i,(rc,xx,use,z) in enumerate(zip(r3,x3,m3,z3),1):
        scope=f"Q3_B{i}"
        axes[scope],raw=block(scope,rc,xx,use,z)
        rawq3.append(raw)
    pooled=z3.reshape(-1,64)
    _,_,axes["Q3_POOLED"],pc=ranking("Q3_POOLED",pooled)
    _,_,_,within=ranking("Q3_WITHIN_CONCAT",np.vstack(rawq3))
    total=float(np.square(pc).sum())
    inside=float(np.square(within).sum())
    between=total-inside
    centroid=pdist(z3.mean(axis=1,dtype=float))
    assert np.isclose(between,float(64*np.square(z3.mean(axis=1,dtype=float)-pooled.mean(axis=0,dtype=float)).sum()))
    axis=[]
    for (a,v),(b,w) in itertools.combinations(axes.items(),2):
        s=np.linalg.svd(v[:3]@w[:3].T,compute_uv=False)
        axis.append(dict(a=a,b=b,pc1_abs_cos=float(abs(v[0]@w[0])),pc3_min_cos=float(s[-1])))
    omit=[]
    local=r1-r1.min(axis=0)
    groups=(local[:,0]//4)*3+local[:,1]//4
    for j in range(6):
        keep=groups!=j
        a=spectrum(z1[VISIBLE][keep])[0]
        b=spectrum(z1[GEO][keep])[0]
        omit.append(dict(group="Q1_SAME_SITE",omit=j+1,n=int(keep.sum()),visible_rank=a["effective_rank"],geo_rank=b["effective_rank"],difference_geo_minus_visible=b["effective_rank"]-a["effective_rank"]))
    for j in range(4):
        keep=np.arange(4)!=j
        a=spectrum(z3[keep].reshape(-1,64))[0]
        rel=[r for r in relations if r["scope"].startswith("Q3_B") and r["scope"]!=f"Q3_B{j+1}" and r["factor"]=="FUDE2021" and r["space"]=="RAW" and r["conditioning"]=="DISTANCE"]
        base=[r for r in rank if r["scope"].startswith("Q3_B") and r["scope"]!=f"Q3_B{j+1}" and r["scaling"]=="CENTER"]
        omit.append(dict(group="Q3",omit=j+1,n=a["n"],pooled_rank=a["effective_rank"],
                         block_median_rank=float(np.median([r["effective_rank"] for r in base])),
                         block_median_fude_r=float(np.median([r["rank_r"] for r in rel]))))
    references=[]
    for a,fn,k in ((G13,"G13_LATENT_RANK_CROSS_FOLD.csv","effective_rank"),
                   (G15,"G15_PCA_PRESERVATION.csv","g13_effective_rank")):
        with (WS/a/fn).open(newline="") as f:
            for row in csv.DictReader(f):
                if row["fold"] in ("Q1","Q3") and row["arm"]==ARM:
                    references.append(dict(source=fn,fold=row["fold"],context=row["context"],n=row["n"],effective_rank=row[k]))
    support=[]
    for name,m in [("Q1",m1),*((f"Q3_B{i+1}",x) for i,x in enumerate(m3))]:
        f=m[:,8:11].any(axis=1);b=m[:,5:8].any(axis=1)
        support.append(dict(scope=name,centers=len(m),fude=int(f.sum()),h27=int(b.sum()),both=int((f&b).sum()),
                            common_polygon_identity="NOT_MEASURED_NOT_IN_ARRAYS"))
    tables={"RANK":rank,"SCREE":scree,"GEOMETRY":geometry,"DISTANCE_BINS":dist,
            "FACTOR_ASSOCIATIONS":relations,"AXIS_STABILITY":axis,"LEAVE_BLOCK_OUT":omit,
            "SPARSE_REFERENCE":references,"OBJECT_SUPPORT":support}
    for name,rows in tables.items():
        outcsv("G19_"+name+".csv",rows)
    outcsv("G19_Q3_DECOMPOSITION.csv",[dict(total_ss=total,within_ss=inside,between_ss=between,
        between_share=between/total,centroid_distance_min=float(centroid.min()),
        centroid_distance_max=float(centroid.max()))])
    files={p.name:sha(p) for p in sorted(SAFE.glob("G19_*.csv"))}
    write("G19_FROZEN_NUMBERS.json",{"run_id":SAFE.parent.name,"state":"EXPLORATORY_DESCRIPTIVE","start":start,"frozen_at":now(),
        "wall_seconds":time.perf_counter()-t,"arch":platform.machine(),"python":platform.python_version(),
        "numpy":np.__version__,"scipy":scipy.__version__,"n_q1":96,"n_q3":256,
        "new_training":0,"new_inference":0,"knowledge_core_read":False,
        "independent_boundary":"INDEPENDENT_REFERENCE_UNAVAILABLE","landscape_accuracy":"NOT_TESTED",
        "prereg_lock_sha256":sha(SAFE/"G19_PRE_ANALYSIS_LOCK.json"),"csv_sha256":files})


if __name__=="__main__":
    {"freeze":pin,"analyze":analyze}[sys.argv[1]]()
