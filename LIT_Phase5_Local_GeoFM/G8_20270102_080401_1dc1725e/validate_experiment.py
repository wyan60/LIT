"""G8 dry-run contract. Exercises the pinned G7 model with synthetic tokens only."""
from dataclasses import dataclass
from datetime import datetime
import csv
import hashlib
import json
import math
from pathlib import Path
import statistics
import sys
import time

root,g7=map(Path,sys.argv[1:3])
out=root/"safe"
clock=time.monotonic()
started=datetime.now().astimezone().isoformat(timespec="milliseconds")
checks=[]


def require(ok):
    if not ok:
        raise ValueError("contract invariant")


def check(name, fn, reject=False):
    stamp=time.monotonic()
    try:
        fn()
        status = "FAIL" if reject else "PASS"
    except ValueError:
        status = "PASS" if reject else "FAIL"
    checks.append(dict(test=name,scope="SIMULATED" if name!="pinned_g7_metadata" else "EXISTING_METADATA_ONLY",
                       expected="REJECT" if reject else "ACCEPT",status=status,seconds=round(time.monotonic()-stamp,6)))


def read(folder,name):
    return json.loads((folder/name).read_text())


pins=read(out,"G7_PINNED_EVIDENCE.json")
def pinned():
    for name,want in pins["files"].items():
        base=g7.parent if name=="G7_RUNTIME_ENVIRONMENTS.json" else g7
        b=(base/name).read_bytes()
        got=hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
        require(got==want)
check("pinned_g7_metadata",pinned)
require(checks[-1]["status"]=="PASS")

natural=read(g7,"G7_NATURAL_INPUT_CONTRACT.json")
composite=read(g7,"G7_BUILDING_AND_PARCEL_TOKEN_CONTRACT.json")
text=read(g7,"G7_TEXT_SUPPORT_CONTRACT.json")
manifest=read(g7,"G7_RUN_MANIFEST.json")
with (out/"SOURCE_ADMISSION_MATRIX.csv").open() as f:
    admission=list(csv.DictReader(f))
require(len(admission)==9 and {r["SCIENTIFIC_ADMISSION_APPROVED"] for r in admission}=={"HOLD"})
require(natural["folds"]==manifest["source_fold_masks"] and len(natural["folds"])==4)
require(composite["overlap"]["pairs"]==13313 and text["status"]=="ARCHITECTURE_ONLY")
existing={name:rec["mask_sha256"] for name,rec in natural["groups"].items()}

def fingerprint(d):
    return hashlib.sha256(json.dumps(d,sort_keys=True,separators=(",",":")).encode()).hexdigest()

MODALITIES=("natural","composite","text")
def schedule(mode,step,budget):
    require(mode in {"staged","simultaneous"} and 0 <= step < budget and budget % 3 == 0)
    if mode=="staged":
        return MODALITIES[:step//(budget//3)+1]
    return MODALITIES

common=dict(seed=42,folds={x["fold"]:x["sha256"] for x in natural["folds"]},purge_cells=32,
            source_mask_fingerprints=existing,training_sample_policy="same sampler and ordered batch keys",
            real_optimizer_updates=0,synthetic_optimizer_updates=0,
            supports_policy="Fit split only; drop whole native support if crossing purge/holdout; no pooled region text",
            input_channels=list(MODALITIES),architecture="Pinned G7 Encoder, 64D, 2 layers, 4 heads",
            admission="GATE_D_HOLD", real_sources_read=False,planned_steps_per_arm=60)
arm_contracts={arm:dict(shared_config_sha256=fingerprint(common),example_modality_schedule=[list(schedule(arm,s,60)) for s in (0,20,40)])
               for arm in ("staged","simultaneous")}
plan=dict(shared=common,arms=arm_contracts,scope="Plan only; actual backward smoke separate, no optimizer instantiated.")
(out/"G8_EXPERIMENT_CONTRACT.json").write_text(json.dumps(plan,indent=2)+"\n")

BANNED={"AE","GLOBAL_GEOFM","H27_LANDUSE","KC_ONTOLOGY","REGIONAL_ONTOLOGY","POPULATION_2020","AE_SAMPLE","PC1","PC2","PC3","MORPHOLOGY24"}


@dataclass(frozen=True)
class Token:
    source: str
    role: str
    span: tuple[int,int]
    valid: bool=True
    simulated: bool=True
    support: str="POINT"
    hard_cell: bool=False
    component: str=""
    partition: str="train"


def validate(token):
    require(token.simulated and token.valid)
    require(token.source not in BANNED and token.role in {"input","teacher","evaluation"})
    require(token.support in {"POINT","AREA","REGION","ROUTE","UNKNOWN"})
    require(token.support=="POINT" or not token.hard_cell)
    require(token.role!="teacher" or token.source=="SIMULATED_OBSERVATION")
    require(token.partition in {"train","heldout"})
    require(token.role!="evaluation" or token.partition=="heldout")
    require(token.role!="teacher" or token.partition=="train")
    lo,hi=token.span
    allowed={"train":(0,95),"heldout":(128,191)}
    lower,upper=allowed[token.partition]
    require(lower<=lo<=hi<=upper)
    if token.support=="UNKNOWN":
        require(token.role=="evaluation")


def normalizer(rows):
    fit=[x for split,valid,x in rows if split=="train" and valid and math.isfinite(x)]
    require(len(fit)>1 and statistics.pstdev(fit)>0)
    return statistics.mean(fit),statistics.pstdev(fit)


def objects(tokens):
    require(len({t[0] for t in tokens})<=1) # one H27 or PLATEAU view
    require(len({t[1] for t in tokens})==len(tokens)) # each source occurrence once
    require(all(not t[2] for t in tokens)) # no inferred canonical links


check("matched_folds_seed_masks_and_budget",
      lambda: require(arm_contracts["staged"]["shared_config_sha256"]==arm_contracts["simultaneous"]["shared_config_sha256"]
                      and len(common["folds"])==4 and common["purge_cells"]==32 and common["planned_steps_per_arm"]==60))
check("modality_schedule",
      lambda: require([schedule("staged",i,60) for i in (0,20,40)]==[MODALITIES[:1],MODALITIES[:2],MODALITIES]
                      and all(schedule("simultaneous",i,60)==MODALITIES for i in (0,20,40))))
check("masked_input_rejected",lambda:validate(Token("synthetic","input",(2,2),valid=False)),True)
check("real_records_rejected",lambda:validate(Token("candidate","input",(2,2),simulated=False)),True)
for value in sorted(BANNED):
    for role in ("input","teacher","evaluation"):
        split="heldout" if role=="evaluation" else "train"
        span=(129,129) if split=="heldout" else (2,2)
        check("blocked_"+value+"_"+role,lambda:validate(Token(value,role,span,partition=split)),True)
check("native_support_crosses_purge",lambda:validate(Token("SYNTHETIC_LST","input",(90,128),support="AREA")),True)
check("valid_support_inside_fold",lambda:validate(Token("SYNTHETIC_LST","input",(54,63),support="AREA")))
check("heldout_cannot_enter_teacher",lambda:validate(Token("SIMULATED_OBSERVATION","teacher",(136,136),partition="heldout")),True)
check("training_cannot_enter_heldout_evaluation",lambda:validate(Token("synthetic","evaluation",(40,40))),True)
check("heldout_observation_allowed_for_eval",lambda:validate(Token("synthetic","evaluation",(135,135),partition="heldout")))
check("train_only_normalization_heldout_and_missing_invariance",
      lambda:require(normalizer([("train",True,2),("train",True,4),("heldout",True,100),("train",False,99),("train",True,float("nan"))]) ==
                     normalizer([("train",True,2),("train",True,4),("heldout",True,-1000000)])==(3,1)))
check("eligible_teacher_is_synthetic_train",
      lambda:validate(Token("SIMULATED_OBSERVATION","teacher",(40,40))))
check("double_building_variant",lambda:objects([("H27","a",False),("PLATEAU","b",False)]),True)
check("repeat_building_occurrence",lambda:objects([("H27","a",False),("H27","a",False)]),True)
check("many_to_many_cannot_imply_identity",lambda:objects([("H27","a",True),("H27","b",True)]),True)
check("one_building_variant_distinct",lambda:objects([("H27","a",False),("H27","b",False)]))
for kind in ("AREA","REGION","ROUTE","UNKNOWN"):
    check("text_no_exact_cell_"+kind,lambda:validate(Token("SYNTHETIC_TEXT","input",(40,40),support=kind,hard_cell=True)),True)
check("region_scope_cannot_pool_across_fold",
      lambda:validate(Token("SYNTHETIC_TEXT","input",(40,130),support="REGION")),True)
check("route_scope_inside_split",
      lambda:validate(Token("SYNTHETIC_TEXT","input",(140,170),support="ROUTE",partition="heldout")))

require(all(r["status"]=="PASS" for r in checks))
sys.path.insert(0,str(g7))
import torch
from fixture import Encoder
torch.set_num_threads(1)
device="mps" if torch.backends.mps.is_available() else "cpu"
gen=torch.Generator().manual_seed(common["seed"])
sample=[torch.rand((2,n,4),generator=gen).to(device) for n in [4,2,1]]
target=torch.tensor([0.25,0.5],device=device)
smoke=[]
for mode in arm_contracts:
    torch.manual_seed(common["seed"])
    enc=Encoder().to(device)
    initial=fingerprint([p.detach().cpu().reshape(-1).tolist() for p in enc.parameters()])
    t=time.monotonic()
    order=[MODALITIES.index(m) for m in schedule(mode,0,common["planned_steps_per_arm"])]
    pred, embedding = enc(sample,order)
    loss=(pred-target).square().mean()
    loss.backward()
    if device=="mps":
        torch.mps.synchronize()
    require(embedding.shape==(2,64) and torch.isfinite(embedding).all().item())
    require(torch.isfinite(enc.anchor.grad).all().item())
    untouched=fingerprint([p.detach().cpu().reshape(-1).tolist() for p in enc.parameters()])
    require(initial==untouched)
    smoke.append(dict(mode=mode,device=device,optimizer_steps=0,forwards=1,backwards=1,
                      active_modalities=len(order),loss=float(loss.item()),gradient_norm=float(enc.anchor.grad.norm().item()),
                      seconds=round(time.monotonic()-t,6),initialization_sha256=initial))
require(smoke[0]["initialization_sha256"]==smoke[1]["initialization_sha256"])

def write_csv(name,rows):
    with (out/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

write_csv("G8_CONTRACT_QA.csv",checks)
write_csv("G8_64D_BACKWARD_SMOKE.csv",smoke)
(out/"G8_C_SESSION.json").write_text(json.dumps(dict(start_jst=started,end_jst=datetime.now().astimezone().isoformat(timespec="milliseconds"),
       seconds=round(time.monotonic()-clock,4),device=device,tests=len(checks),rejections=sum(x["expected"]=="REJECT" for x in checks),
       torch=torch.__version__,optimizer_steps=0,scientific_evaluation="NOT_RUN",real_data_read=False),indent=2)+"\n")
print(f"{len(checks)} contract checks, {len(smoke)} forward/backward, 0 optimizer updates")
