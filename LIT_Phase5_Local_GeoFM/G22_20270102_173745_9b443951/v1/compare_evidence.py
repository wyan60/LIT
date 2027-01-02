"""G21 and G22: comparisons from approved aggregate files only."""
import csv, hashlib, json, sys
from datetime import datetime
from pathlib import Path
top=Path(__file__).resolve().parent
ws=top.parent.parent
G20="LIT_Phase5_G20_Runs/G20_20270102_171058_f30d694f/final_v1"
G19="LIT_Phase5_G19_Runs/G19_20270102_165400_82fe9361/safe"
G13="LIT_Phase5_G13_Runs/G13_20270102_121353_65eabc20/safe"
G7="LIT_Phase5_G7_Runs/G7_20270101_233230_51608616/safe"
G10="LIT_Phase5_G10_Runs/G10_20270102_095657_2c1bd9eb/safe"
paths={
  21:[f"{G20}/{n}" for n in ("G20_PAIRED_GEO.csv","G20_SCORES.csv","G20_LATENT.csv","G20_ALL_ERROR_CHANGES.csv","G20_FROZEN_NUMBERS.json")]+
     [f"{G19}/{n}" for n in ("G19_FACTOR_ASSOCIATIONS.csv","G19_GEOMETRY.csv","G19_Q3_DECOMPOSITION.csv","G19_OBJECT_SUPPORT.csv","G19_LEAVE_BLOCK_OUT.csv")],
  22:[f"{G13}/{n}" for n in ("G13_G12_PAIRED_DIFFERENCES_REUSED.csv","G13_SOURCE_ABLATION_METRICS.csv")]+
     [f"{G7}/G7_TEXT_SUPPORT_CONTRACT.json",f"{G10}/G10_STAGE_STATUS.json"]}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def now(): return datetime.now().astimezone().isoformat()
def write(p,o):
    with p.open("x") as f: json.dump(o,f,ensure_ascii=False,indent=2);f.write("\n")
def csvr(p):
    with p.open(newline="") as f: return list(csv.DictReader(f))
def csvw(p,rows):
    with p.open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def verified(rel):
    p=ws/rel
    ledger=p.parent/"SHA256SUMS"
    expected=next(x.split()[0] for x in ledger.read_text().splitlines() if x.split()[-1]==p.name)
    assert sha(p)==expected,rel
    return expected
def main(stage):
    safe=next(top.glob(f"G{stage}_*"))/"safe"
    start=now()
    me=safe/Path(__file__).name
    me.write_bytes(Path(__file__).read_bytes())
    source={p:verified(p) for p in paths[stage]}
    lock={"fixed_at":now(),"code_sha256":sha(me),"protocol_sha256":sha(safe/"PREREGISTRATION.json"),"sources":source}
    write(safe/"PREREGISTRATION_LOCK.json",lock)
    for p,h in source.items(): assert sha(ws/p)==h
    f={Path(p).name:ws/p for p in source}
    if stage==21:
        rows=csvr(f["G20_PAIRED_GEO.csv"])
        table=[]
        for r in rows:
            g=float(r["rank_gain"])
            flags=[n for n in ("raw_mse_cost","scaled_mse_cost","raw_mae_cost","scaled_mae_cost") if float(r[n])>0]
            flags+=["terrain_rank_r"] if float(r["terrain_r_delta"])<0 else []
            table.append({**r,"centered_rank_gain":g>0,"adverse_metrics":"|".join(flags),
                          "gain_with_adverse_metric":bool(g>0 and flags),
                          "aux_dense_land_objects":"NOT_MEASURED_NO_MATCHED_DENSE_AUX"})
        csvw(safe/"G21_PAIRED_COUNTEREXAMPLES.csv",table)
        for name in f:
            if name.endswith(".csv") and name!="G20_PAIRED_GEO.csv":
                (safe/name).write_bytes(f[name].read_bytes())
        decomp=csvr(f["G19_Q3_DECOMPOSITION.csv"])[0]
        state={"decision":"PARALLEL_RESEARCH_CANDIDATES_NO_WINNER",
               "counterexample_folds":[r["fold"] for r in table if r["gain_with_adverse_metric"]],
               "q3_control_between_share":float(decomp["between_share"]),"dense_aux_comparison":"NOT_TESTED",
               "g20_reprocessing":0}
    else:
        pair=csvr(f["G13_G12_PAIRED_DIFFERENCES_REUSED.csv"])
        drops=csvr(f["G13_SOURCE_ABLATION_METRICS.csv"])
        csvw(safe/"G22_NATURAL_GEOMETRY_COMPARISONS.csv",pair)
        csvw(safe/"G22_OBJECT_AND_TERRAIN_REMOVALS.csv",drops)
        text=json.loads(f["G7_TEXT_SUPPORT_CONTRACT.json"].read_text())
        csvw(safe/"G22_TEXT_ELIGIBILITY.csv",[
            dict(source=r["id"],support=r["support"],valid_time=r["valid_time"],source_class=r["source_class"],
                 historical_rights_record=r["rights"],decision="NOT_TESTED_INPUT_ELIGIBILITY",
                 reason="No verified rights + time/support + matched heldout contract for this research use")
            for r in text["sources"]])
        csvw(safe/"G22_TEXT_FUTURE_DESIGN.csv",[
            dict(arm="T2_GEOMETRY_ONLY",input_scope="Frozen T2",purpose="Primary matched baseline",state="DESIGN_ONLY"),
            dict(arm="MASKED_REGIONAL_TEXT",input_scope="Document/event/route support, acceptable time and permission",purpose="Fixed capacity paired weak alignment without 10m assignment",state="DESIGN_ONLY"),
            dict(arm="STRATIFIED_SHUFFLE",input_scope="Permute documents across disjoint region/time supports",purpose="Control surface sharing or name leakage",state="DESIGN_ONLY")])
        stage=json.loads(f["G10_STAGE_STATUS.json"].read_text())
        write(safe/"G22_EXISTING_TEXT_STATUS.json",stage)
        sim=[r for r in pair if r["reference"]=="NATURAL_ONLY" and r["arm"]=="TWO_GROUP_SIMULTANEOUS"]
        state={"decision":"NATURAL_GEOMETRY_REUSE_PASS_TEXT_NOT_TESTED_INPUT_ELIGIBILITY",
               "simultaneous_better_than_natural_raw_and_scaled":sum(float(r["raw_mse_delta"])<0 and float(r["scaled_mse_delta"])<0 for r in sim),
               "text_training":0}
    write(safe/f"G{stage}_RUN_MANIFEST.json",{"run_id":safe.parent.name,"stage":stage,"start":start,"end":now(),
        "new_training_updates":0,"new_inference_calls":0,"prereg_lock_sha256":sha(safe/"PREREGISTRATION_LOCK.json"),
        "science":"EXPLORATORY_DESCRIPTIVE","formal_adoption":"HOLD",**state})
if __name__=="__main__": main(int(sys.argv[1]))
