"""Read-only archive binding. No model execution or transitive data import."""
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
WS=HERE.parents[2]
CHAIN=WS/"LIT_Phase5_G21_G24_Runs/G21_G24_20270102_173745_9b443951"
G23=CHAIN/"G23_20270102_173745_9b443951"
G26=WS/"LIT_Phase5_G26_G27_Runs/G26_G27_20270102_190219_08c710d3/G26_20270102_190219_08c710d3"
G27=G26.parent/"G27_20270102_190219_08c710d3"
G19=WS/"LIT_Phase5_G19_Runs/G19_20270102_165400_82fe9361/safe"
G12="G12_20270102_113825_748f0c01"
G17="G17_20270102_152356_3ee3fb50"
G18="G18_2_20270102_161212_9f01fa38"
ROOT="https://github.com/wyan60/LIT/"
def read(p):return json.loads(p.read_text())
def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def ledger(p):
    return next(x.split()[0] for x in (p.parent/"SHA256SUMS").read_text().splitlines() if x.split()[-1]==p.name)
def require(ok,why):
    if not ok:raise ValueError(why)
def owner_only(p):
    return p.is_file() and not p.is_symlink() and (p.parent.stat().st_mode&0o077)==0 and p.stat().st_uid==p.parent.stat().st_uid

def select_pins():
    lock=read(G19/"G19_PRE_ANALYSIS_LOCK.json")
    code=G19/"analyze_g19.py"
    pins={code:lock["code_sha256"]}
    for path,digest in lock["source_sha256"].items():
        if any(k in path for k in ("G16C_","G17_ANALYSIS_PROTOCOL","G18_2_","G12_PREREGISTRATION","TWO_GROUP_SIMULTANEOUS.pt")):
            p=WS/path
            if "restricted" in p.parts:require(owner_only(p),"private provenance path invalid: "+p.name)
            pins[p]=digest
    q23=G23/"safe/G23_RUN_MANIFEST.json"
    for p in (q23,G26/"safe/G26_ADAPTER.json",G26/"safe/G26_GRAPH.json",G27/"safe/INTEGRATION.json",
              G27/"safe/G27_VIEWER.html",G27/"safe/G27_RUN_MANIFEST.json"):
        pins[p]=ledger(p)
    labels=G23/"restricted/G23_LOCAL_LABELS.npz"
    require(owner_only(labels),"G23 labels require owner-only directory")
    pins[labels]=read(q23)["archive_labels_sha256"]
    for p,v in pins.items():require(sha(p)==v,"upstream SHA mismatch: "+p.name)
    return pins

def load(pins):
    for p,v in pins.items(): require(sha(p)==v,"changed frozen input: "+p.name)
    loader=G19/"analyze_g19.py"
    spec=importlib.util.spec_from_file_location("verified_g19",loader)
    g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
    r1,x1,m1,z1=g.read_q1()
    r3,x3,m3,z3=g.read_q3()
    q1=read(WS/g.G17/"G17_ANALYSIS_PROTOCOL.json")["upstream"]["g16c"]
    sel=read(WS/"LIT_Phase5_G16_Runs"/q1/"restricted/TILE_SELECTION.json")
    i16=read(WS/"LIT_Phase5_G16_Runs"/q1/"restricted/G16D_derived_product_tile_v01/MODEL_INPUT_QA.json")
    n18=read(WS/g.G18/"restricted/native_q3/NATIVE_INFERENCE_RESULT.json")
    require(i16["fold"]=="Q1" and n18["fold"]=="Q3" and i16["arm"]==n18["arm"]=="TWO_GROUP_SIMULTANEOUS",
            "fold/arm mismatch")
    require(n18["context"]==g.GEO and n18["status"]=="MPS_GEO_PASS" and n18["centers"]==256,
            "Q3 inference binding")
    require(i16["union_centers"]==96 and i16["overlap_centers"]==32,"Q1 inference binding")
    adapter=read(G26/"safe/G26_ADAPTER.json")
    g23=read(G23/"safe/G23_RUN_MANIFEST.json")
    require(adapter["source_run_id"]==g23["run_id"] and adapter["science"]["landscape_accuracy"]=="NOT_TESTED","G23/G26 binding")
    collections=[]
    with np.load(G23/"restricted/G23_LOCAL_LABELS.npz",allow_pickle=False) as gp:
        def add(w,fold,context,rc,zz,m,namespace,ix,public,manifest):
            ids=rc-rc.min(0);shape=tuple((ids.max(0)+1).tolist())
            require(zz.shape==(len(rc),64) and np.isfinite(zz).all() and len(rc)==shape[0]*shape[1],"invalid complete rectangular collection")
            kept=m.copy()
            if context==g.GEO:kept[:,1:5]=False
            if context==g.BLIND:kept[:]=False
            labels=gp[namespace+"_labels"][ix]
            require(np.array_equal(rc,gp[namespace+"_rc"][ix]) and set(labels)<={0,1,2},"cell label alignment")
            run=G17 if fold=="Q1" else G18
            collections.append(dict(descriptor=dict(dataset_id=fold+"_"+context,fold=fold,window_id=w,context_mode=context,
                checkpoint_id=manifest["checkpoint_sha256"],source_run_id=run,n_centers=len(rc),dimensions=64,grid_id="G7_NATIVE_DERIVED_10M",
                support_type="LOCAL_ONLY; terrain halo 56 centers; 30m objects; Q3 windows share support",
                epoch={"building":"2015 H27","spectral":"2017 S2","parcels":"2021 Fude","terrain":None},
                source_ids=[G12,run,g23["run_id"]],pca_fit_scope="WINDOW_AND_CONTEXT_SEPARATE",
                partition_label_namespace=namespace,public_summary_available=public,shape=list(shape)),
                z=zz,local_rc=ids,labels=labels,observed=m,kept=kept))
        ii=np.arange(96); keys={tuple(v):j for j,v in enumerate(r1)}
        for mode in (g.VISIBLE,g.GEO,g.BLIND):
            add("Q1_UNION","Q1",mode,r1,z1[mode],m1,"Q1_UNION",ii,True,i16)
            for tag in ("a","b"):
                ii2=np.array([keys[tuple(v)] for v in g.coords(sel["window_"+tag+"_rc"])])
                add("Q1_"+tag.upper(),"Q1",mode,r1[ii2],z1[mode][ii2],m1[ii2],"Q1_UNION",ii2,False,i16)
        for j,(rc,m,zz) in enumerate(zip(r3,m3,z3),1):
            n=f"Q3_B{j}"
            add(n,"Q3",g.GEO,rc,zz,m,n,np.arange(64),True,n18)
    require(len(collections)==13 and len({v["descriptor"]["checkpoint_id"] for v in collections})==2,"collection count and model isolation")
    return collections,adapter
