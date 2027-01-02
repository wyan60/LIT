"""Assess independent reference eligibility and synthesize existing stage evidence."""
import csv,hashlib,json
from datetime import datetime
from pathlib import Path

d=Path(__file__).resolve().parent
top=d.parents[1]
ws=d.parents[3]
g14=ws/"LIT_Phase5_G14_Runs/G14_20270102_123742_a69254b4/safe"
g20=ws/"LIT_Phase5_G20_Runs/G20_20270102_171058_f30d694f/final_v1"
def now(): return datetime.now().astimezone().isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def write(n,v):
    with (d/n).open("x") as f:json.dump(v,f,indent=2,ensure_ascii=False);f.write("\n")
def csvr(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))
def csvw(n,rows):
    with (d/n).open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def check_manifest(p):
    table=(p.parent/"SHA256SUMS").read_text()
    assert sha(p)==next(x.split()[0] for x in table.splitlines() if x.split()[-1]==p.name)
start=now()
p21,p22,p23=[next(top.glob(f"G{i}_*"))/"safe" for i in range(21,24)]
manifest=[g20/"G20_FINAL_RUN_MANIFEST.json",*(p/f"G{i}_RUN_MANIFEST.json" for i,p in zip(range(21,24),(p21,p22,p23)))]
check_manifest(manifest[0])
prior=g14/"G14_REFERENCE_LINEAGE_MATRIX.csv"
check_manifest(prior)
lookup=d/"G24_REFERENCE_SEARCH_RECEIPT.json"
searchlock=read(d/"SEARCH_PROTOCOL_LOCK.json")
assert searchlock["sha256"]==sha(d/"PREREGISTRATION.json")
lock=dict(fixed_at=now(),code_sha256=sha(Path(__file__)),protocol_sha256=searchlock["sha256"],
          input_search_receipt_sha256=sha(lookup),registrations={p.parent.parent.name:sha(p) for p in manifest},
          lineage_matrix_sha256=sha(prior),g23_structure_sha256=sha(p23/"G23_INTERNAL_STRUCTURE.csv"),
          g23_sensitivity_sha256=sha(p23/"G23_SENSITIVITY.csv"))
write("PREREGISTRATION_LOCK.json",lock)
rows=csvr(prior)
assert len(rows)==11 and not any(x["independence"]=="INDEPENDENT" for x in rows)
old=[dict(candidate=r["source_id"],verification="G14_LINEAGE_REUSE",source=r["catalog_source"],
          temporal=r["observation_and_edition"],geometry=r["geometry_georeference"],accuracy=r["map_scale_and_accuracy"],
          independence=r["independence"],eligible="NO",notes=r["admissible_use"]) for r in rows]
new=[
 ("CONCEPT_BOUNDARY","NOT_APPLICABLE","Conceptual report","Research publication 2026","No observed landscape geometry","NOT_APPLICABLE","NOT_APPLICABLE","Conceptual system boundaries"),
 ("C12_DRIVE_MATCH","READ_TEXT","C12 EV1a-5d","H27 2015 / AE S2 2017","Threshold-based DEM-derived partitions","No independent boundary accuracy","NOT_INDEPENDENT","Same G14 shared lineage"),
 ("LEGACY_RESULT_TABLE","NOT_VERIFIED","Drive legacy results workbook","Unknown","No verified geometry or target region","Unknown","UNVERIFIED","File present; no admissible GIS proof"),
 ("FOREIGN_STUDY","OUTSIDE_SCOPE","Filename metadata","2025 publication","Ethiopia/South Sudan","Outside target region","NOT_APPLICABLE","Spatially irrelevant"),
 ("CENSUS2015_A08","METADATA_ONLY","Master Catalog REFERENCE","2015","Census reporting areas","No observed landscape boundary","TARGET_MISMATCH","Administrative support, not a landscape reference")]
for key,ver,source,t,geom,acc,ind,note in new:
    old.append(dict(candidate=key,verification=ver,source=source,temporal=t,geometry=geom,accuracy=acc,independence=ind,eligible="NO",notes=note))
csvw("G24_REFERENCE_ELIGIBILITY.csv",old)
m0,m1,m2,m3=map(read,manifest)
g23=csvr(p23/"G23_INTERNAL_STRUCTURE.csv")
stability=csvr(p23/"G23_SENSITIVITY.csv")
omit=[float(r["ari_omitted"]) for r in stability if r["method"]=="DROP_TWO_BLOCKS"]
assert m0["MPS_status"]=="PASS_MPS_180" and len(g23)==m3["n_windows"]==5 and len(omit)==50
summary=[
 dict(stage="G20",run_id=m0["run_id"],finding="FINAL_ARCHIVE_PASS; small metric-sensitive objective effect",gate="Formal model adoption HOLD"),
 dict(stage="G21",run_id=m1["run_id"],finding="Q1/Q3 counterexamples; compare existing CONTROL and AUX",gate="RESEARCH_CANDIDATES"),
 dict(stage="G22",run_id=m2["run_id"],finding="Natural and geometric stages reused; regional text not eligible for testing",gate="NOT_TESTED_INPUT_ELIGIBILITY"),
 dict(stage="G23",run_id=m3["run_id"],finding="Five exploratory local partitions from archived 10m outputs",gate="PROVISIONAL"),
 dict(stage="G24",run_id=d.parent.name,finding="Internal structural assessment and targeted reference review completed",gate="EXTERNAL_NOT_TESTED")]
csvw("G24_SYNTHESIS.csv",summary)
sm=dict(centers=m3["centers"],windows=m3["n_windows"],candidates_reviewed=len(old),eligible_reference=0,
        same_edge_range=[min(float(r["same_edge_fraction"]) for r in g23),max(float(r["same_edge_fraction"]) for r in g23)],
        omitted_ari_range=[min(omit),max(omit)],new_training_updates=0,new_inference_calls=0)
write("G24_RUN_MANIFEST.json",dict(run_id=d.parent.name,stage=24,start=start,end=now(),
     decision="INTERNAL_VALIDATION_COMPLETE_EXTERNAL_REFERENCE_UNAVAILABLE",
     reference="INDEPENDENT_REFERENCE_UNAVAILABLE",landscape_accuracy="NOT_TESTED",formal_adoption="HOLD",
     independent_boundary_pairs_evaluated=0,prereg_lock_sha256=sha(d/"PREREGISTRATION_LOCK.json"),**sm))
