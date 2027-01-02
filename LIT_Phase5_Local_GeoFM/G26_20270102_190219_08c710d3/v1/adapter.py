"""Read-only bridge between local research cohorts and documentary evidence."""
import argparse
from collections import Counter
import copy
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re

HERE=Path(__file__).resolve().parent
G23="G23_20270102_173745_9b443951"
G24="G24_20270102_173745_9b443951"
G23_DIR="LIT_Phase5_G21_G24_Runs/G21_G24_20270102_173745_9b443951"
WINDOWS={"Q1_UNION":96,"Q3_B1":64,"Q3_B2":64,"Q3_B3":64,"Q3_B4":64}
KINDS={"SHARED_INPUT_CONTEXT","POSTHOC_INTERPRETATION_CANDIDATE","INDEPENDENT_EVIDENCE",
       "TEMPORAL_MISMATCH","EVIDENCE_INSUFFICIENT","CONTRADICTED"}
EDGE_FIELDS={"local_cluster_id","source_run_id","location_support_type","time_support","source_asset_id",
             "knowledge_assertion_id","relation_kind","evidence_independence","relation_basis","validation_state",
             "limitations","lineage_uri","evidence_scope"}

def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def read(p):return json.loads(p.read_text())
def rows(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))
def write(p,x):
    with p.open("x",encoding="utf-8") as f:json.dump(x,f,indent=2,ensure_ascii=False,allow_nan=False);f.write("\n")
def now():return datetime.now().astimezone().isoformat()
def need(ok,msg):
    if not ok: raise ValueError(msg)
def verify(p):
    i=next(a.split()[0] for a in (p.parent/"SHA256SUMS").read_text().splitlines() if a.split()[-1]==p.name)
    need(sha(p)==i,"Archive SHA mismatch: "+p.name)
    return i

def validate(doc):
    need(set(doc)=={"schema_version","run_id","source_run_id","science","sources","windows","clusters","relations"},"public field whitelist")
    need(doc["schema_version"]=="1.0" and doc["source_run_id"]==G23,"schema or source run")
    need(doc["science"]=={"partition":"PROVISIONAL","landscape_accuracy":"NOT_TESTED","formal_adoption":"HOLD",
        "independent_reference":"INDEPENDENT_REFERENCE_UNAVAILABLE","graph_direction":"POSTHOC_READ_ONLY"},"science state")
    src={s["id"]:s for s in doc["sources"]}
    need(len(src)==8==len(doc["sources"]),"known unique documentary records")
    for s in src.values():
        need(set(s)=={"id","record","uri","git_blob","epoch","support","access"} and
             re.fullmatch("[0-9a-f]{40}",s["git_blob"]) and s["epoch"] and s["support"] and
             s["uri"].startswith("https://github.com/wyan60/LIT/blob/") and s["access"].startswith("PUBLIC_SAFE_"),"source metadata")
    need({w["id"]:w["n_centers"] for w in doc["windows"]}==WINDOWS and len(doc["windows"])==5,"five window totals")
    for w in doc["windows"]:
        need(set(w)=={"id","n_centers","same_edge_fraction","omitted_ari_min","omitted_ari_max","schematic"},"window fields")
        need(len(w["schematic"])==(6 if w["id"]=="Q1_UNION" else 4),"coarse schema count")
        need(all(len(v)==4 and 0<=v[0]<2 and 0<=v[1]<(3 if w["id"]=="Q1_UNION" else 2)
                 and v[2] in (0,1,2) and 0<v[3]<=1 for v in w["schematic"]),"coarse-only diagram contract")
    byid={r["id"]:r for r in doc["clusters"]}
    need(len(byid)==len(doc["clusters"])==15,"15 distinct local classes")
    n=Counter()
    for row in byid.values():
        need(set(row)=={"id","window","local_id","n_centers","fude_supported","h27_supported","semantic_label","status"},"class field whitelist")
        need(row["id"]==f'{row["window"]}:{row["local_id"]}' and row["window"] in WINDOWS and
             row["local_id"] in (0,1,2) and row["semantic_label"] is None and row["status"]=="PROVISIONAL","local IDs only")
        need(0<row["n_centers"] and all(0<=row[k]<=row["n_centers"] for k in ("fude_supported","h27_supported")),"support bounds")
        n[row["window"]]+=row["n_centers"]
    need(n==Counter(WINDOWS),"352 center counts")
    for e in doc["relations"]:
        need(set(e)==EDGE_FIELDS,"edge fields")
        need(e["source_run_id"]==G23 and e["relation_kind"] in KINDS and e["source_asset_id"] in src and
             e["lineage_uri"]==src[e["source_asset_id"]]["uri"] and e["time_support"] and e["location_support_type"] and
             e["limitations"] and e["relation_basis"],"edge source support")
        need(e["knowledge_assertion_id"] is None,"no authoritative assertion ID available")
        need(e["relation_kind"]!="INDEPENDENT_EVIDENCE" and e["evidence_independence"]!="VERIFIED_INDEPENDENT",
             "G24 independent support gate")
        if e["local_cluster_id"] is not None:
            need(e["local_cluster_id"] in byid and e["evidence_scope"]=="LOCAL_COHORT_PROVENANCE" and
                 e["relation_kind"]=="SHARED_INPUT_CONTEXT","no cluster-to-concept join")
        else:
            need(e["evidence_scope"]=="SNAPSHOT_DOCUMENTARY","documentary null scope")
    need(len(doc["relations"])==21,"versioned edge count")
    return doc

def negative(doc):
    def edge(key,v): return lambda x:x["relations"][0].__setitem__(key,v)
    def last(key,v): return lambda x:x["relations"][-1].__setitem__(key,v)
    invalid={"fake_ref":edge("source_asset_id","absent"),"unlicensed_uri":edge("lineage_uri","file:///private/item"),
      "invented_assertion_id":edge("knowledge_assertion_id","made_up"),"false_independence":edge("relation_kind","INDEPENDENT_EVIDENCE"),
      "false_geometry_link":last("local_cluster_id","Q1_UNION:0"),
      "lost_epoch":edge("time_support",""),"reverse_learning":lambda x:x["science"].__setitem__("graph_direction","TEACHER_FEEDBACK"),
      "canonical_label":lambda x:x["clusters"][0].__setitem__("semantic_label","AE15-3"),
      "coordinates":lambda x:x["clusters"][0].__setitem__("coordinates",[0,0]),
      "tampered_count":lambda x:x["clusters"][0].__setitem__("n_centers",999),
      "class_across_windows":lambda x:x["clusters"][0].__setitem__("id","Q3_B3:0")}
    for name,fn in invalid.items():
        x=copy.deepcopy(doc);fn(x)
        try:validate(x)
        except ValueError:continue
        raise ValueError("Negative QA accepted "+name)
    return {k:"REJECTED_AS_EXPECTED" for k in invalid}

def build(ws,out):
    import numpy as np
    start=now()
    base=ws/G23_DIR/G23
    m=read(base/"safe/G23_RUN_MANIFEST.json")
    q24=ws/G23_DIR/G24/"safe/G24_RUN_MANIFEST.json"
    need(read(q24)["landscape_accuracy"]=="NOT_TESTED","G24 accuracy gate")
    members=[base/"safe"/n for n in ("G23_LOCAL_AREA.csv","G23_INTERNAL_STRUCTURE.csv","G23_SENSITIVITY.csv",
                                     "G23_COARSE_SCHEMATICS.csv","G23_RUN_MANIFEST.json")]
    pins={p.name:verify(p) for p in [*members,q24]}
    original=base/"restricted/G23_LOCAL_LABELS.npz"
    need(original.is_file() and not original.is_symlink() and original.parent.stat().st_mode&0o077==0 and original.stat().st_uid==original.parent.stat().st_uid and
         sha(original)==m["archive_labels_sha256"],"private G23 label bytes or permissions")
    out.mkdir(parents=False,exist_ok=True)
    write(out/"BUILD_LOCK.json",dict(fixed_at=now(),code_sha256=sha(Path(__file__)),protocol_sha256=sha(HERE/"PROTOCOL.json"),
                sources_sha256=sha(HERE/"SOURCES.json"),public_input_sha256=pins,private_label_sha256=sha(original)))
    clusters=[]
    a,s,t,sc=map(rows,members[:4])
    with np.load(original,allow_pickle=False) as f:
        need(set(f.files)=={w+k for w in WINDOWS for k in ("_rc","_labels")},"private window keys")
        for w,n in WINDOWS.items():
            x=f[w+"_labels"];rc=f[w+"_rc"]
            need(rc.shape==(n,2) and len(np.unique(rc,axis=0))==n and x.shape==(n,) and set(x)=={0,1,2},"private dimensions")
            for label in (0,1,2):
                r=next(q for q in a if q["window"]==w and int(q["local_id"])==label)
                nloc=int((x==label).sum())
                need(nloc==int(r["n_centers"]),"cluster count disagrees with archive")
                clusters.append(dict(id=f"{w}:{label}",window=w,local_id=label,n_centers=nloc,
                                     fude_supported=int(r["fude_supported"]),h27_supported=int(r["h27_supported"]),
                                     semantic_label=None,status="PROVISIONAL"))
    windows=[]
    for r in s:
        w=r["window"]
        v=[float(q["ari_omitted"]) for q in t if q["window"]==w and q["method"]=="DROP_TWO_BLOCKS"]
        need(len(v)==10,"G23 split support")
        windows.append(dict(id=w,n_centers=int(r["n"]),same_edge_fraction=float(r["same_edge_fraction"]),
                            omitted_ari_min=min(v),omitted_ari_max=max(v),schematic=[
                                [int(q["relative_macro_row"]),int(q["relative_macro_col"]),int(q["dominant_id"]),float(q["purity"])]
                                for q in sc if q["window"]==w]))
    sources=read(HERE/"SOURCES.json")
    byid={x["id"]:x for x in sources}
    relations=[]
    def add(asset,kind,ind,basis,limit,state,c=None):
        src=byid[asset]
        relations.append(dict(local_cluster_id=c,source_run_id=G23,location_support_type=(
            "LOCAL_10M_AGGREGATE" if c else "DOCUMENTARY_NO_SPATIAL_JOIN"),time_support=src["epoch"],source_asset_id=asset,
            knowledge_assertion_id=None,relation_kind=kind,evidence_independence=ind,relation_basis=basis,
            validation_state=state,limitations=limit,lineage_uri=src["uri"],
            evidence_scope="LOCAL_COHORT_PROVENANCE" if c else "SNAPSHOT_DOCUMENTARY"))
    for c in clusters:
        add("P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md","SHARED_INPUT_CONTEXT","SHARED_MODEL_INPUT",
            f'G23集計の有効地物枠は建物 {c["h27_supported"]}、農地筆 {c["fude_supported"]} / {c["n_centers"]} 中心。',
            "枠の0件は土地利用クラスや地物の不存在を意味しない。元分光は2017年、GEOでは近傍S2遮断。","VERIFIED_PROVENANCE_ONLY",c["id"])
    add("LIT-KC-RO-001-D02-02A","SHARED_INPUT_CONTEXT","SHARED_C11_C12_LINEAGE",
        "Regional Ontologyの地形文脈とG23の入力系譜はC11/C12を共有。",
        "旧谷戸の単位、境界、個別区分との重なりは未確認。","VERIFIED_DOCUMENT_SCOPE")
    add("LIT-KC-LI-001-F35","EVIDENCE_INSUFFICIENT","NOT_ESTABLISHED",
        "LIT-LIの航空写真は選定窓・複数年代の記録。","G23と同じ位置・時点・支持の境界を確認できない。","NOT_TESTED")
    add("KNOWLEDGE_MODEL_DEPENDENCY_DESIGN.md","POSTHOC_INTERPRETATION_CANDIDATE","METHODOLOGY_ONLY",
        "LIT-ESの指標には対象・分母・時点・役割の一致が必要。",
        "G23区分から原単位・ES値・条件を推定していない。","INTERPRETATION_ONLY")
    add("LIT-KC-RO-001-E01-E03","TEMPORAL_MISMATCH","NOT_ESTABLISHED",
        "旧調査の枠と2000年表は2015基準の直接観測として使用できない。",
        "観測日およびH12内外枠は未確定。","NOT_TESTED")
    add("LIT-VALID-G2-04-001","POSTHOC_INTERPRETATION_CANDIDATE","NON_INDEPENDENT_MODEL_DERIVATIVE",
        "AE15とS2 NDVIの既存関係はモデル診断の文脈。",
        "AE15番号・既存分類をG23の局所IDに結合していない。","INTERPRETATION_ONLY")
    add(G24,"EVIDENCE_INSUFFICIENT","NO_ELIGIBLE_INDEPENDENT_REFERENCE",
        "G24の選択探索で独立した適格境界は0件。","個別区分の外部分類精度はNOT_TESTED。","NOT_TESTED")
    doc={"schema_version":"1.0","run_id":HERE.parent.name,"source_run_id":G23,
         "science":{"partition":"PROVISIONAL","landscape_accuracy":"NOT_TESTED","formal_adoption":"HOLD",
         "independent_reference":"INDEPENDENT_REFERENCE_UNAVAILABLE","graph_direction":"POSTHOC_READ_ONLY"},
         "sources":sources,"windows":windows,"clusters":clusters,"relations":relations}
    validate(doc)
    checks=negative(doc)
    write(out/"G26_ADAPTER.json",doc)
    with (out/"G26_RELATIONS.csv").open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(relations[0]));w.writeheader();w.writerows(relations)
    write(out/"G26_RUN_MANIFEST.json",dict(run_id=doc["run_id"],start=start,end=now(),state="ADAPTER_TECHNICAL_PASS",
          science=doc["science"],windows=5,centers=352,local_clusters=15,relations=21,independent_relations=0,
          knowledge_assertion_nulls=21,adapter_sha256=sha(out/"G26_ADAPTER.json"),negative_tests=checks,
          new_training_updates=0,new_model_inferences=0,protected_artifacts_changed=0))

def query(doc,window):
    validate(doc)
    need(window is None or window in WINDOWS,"unknown window")
    classes=[r for r in doc["clusters"] if window is None or r["window"]==window]
    ids={r["id"] for r in classes}
    return {"clusters":classes,"relations":[e for e in doc["relations"] if e["local_cluster_id"] in ids or e["local_cluster_id"] is None]}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--workspace",type=Path)
    p.add_argument("--out",type=Path,default=HERE)
    p.add_argument("--window")
    a=p.parse_args()
    if a.workspace:build(a.workspace.resolve(),a.out.resolve())
    else:print(json.dumps(query(read(HERE/"G26_ADAPTER.json"),a.window),ensure_ascii=False,indent=2))
