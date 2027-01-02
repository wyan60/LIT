"""Compute reference-only controls now, and score frozen native results if they later exist."""
import argparse
import csv
import os
from pathlib import Path
import time

from g12_common import FOLDS,G11,workspace,read,write,sha_file,require,read_lock,legacy
from train_g12 import ARMS,GEO,VISIBLE,BLIND,preflight,real_baselines,csv_output

EXPLORER="next_geo_v01_20270102_112641_afb7ae96"

def load_csv(p):
    with p.open() as f:
        return list(csv.DictReader(f))

def prior_q0(root,output):
    p=workspace(root)/"LIT_Phase5_G11_Runs"/G11/"restricted"/EXPLORER/"MANIFEST.json"
    m=read(p)
    require(m["status"]=="PASS_EXECUTED" and m["device"]=="mps" and m["seed"]==42,"Invalid Q0 prior manifest")
    require(set(m["arm_updates"])==set(ARMS) and all(q["updates"]==60 and q["status"]=="PASS_EXECUTED" for q in m["arm_updates"].values()),
            "Invalid Q0 update counts")
    require(len({q["initial_sha256"] for q in m["arm_updates"].values()})==1,"Q0 paired initialization differs")
    rows=[]
    for arm,q in m["arm_updates"].items():
        for context,r in q["metrics"].items():
            x=r["model"];ref=r["mean_reference"]
            rows.append(dict(fold="Q0",status="EXPLORATORY_REUSE",arm=arm,context=context,n=86,raw_mse=x["mse"],
                             scaled_mse=x["fold_scaled_mse"],raw_mae=x["mae"],
                             reference_mse=ref["mse"],reference_scaled_mse=ref["fold_scaled_mse"],
                             archived_updates_per_arm=60))
    csv_output(output/"G12_Q0_EXPLORATORY.csv",rows)
    write(output/"G12_Q0_READBACK.json",dict(job=EXPLORER,manifest_sha256=sha_file(p),prior_updates=180,seed=42,
            previous_train_count=345,previous_heldout_count=86,train_counts_from_runbook=True,
            prior_timing={"start":m["start_jst"],"end":m["end_jst"]},cpu_or_mps_in_g12="NONE",
            note="G11-NEXT Q0 metrics manifest read only. No Q0 arrays/checkpoint bytes opened or retraining."))

def controls(root):
    clock=time.monotonic()
    ready,check=preflight(root)
    api=legacy(root,"evaluate_g11")
    safe=root/"safe"
    old=read(safe/"G12_PREPARATION_RUNTIME.json")
    require(old["q0_inputs_opened"] is False,"Unexpected Q0 preparation")
    rows=[]
    for fold,(a,b) in ready.items():
        values=real_baselines(a,api)
        for key,x in values.items():
            rows.append(dict(fold=fold,baseline=key,heldout=b["coverage"]["heldout"]["eligible"],
                             raw_mse=x["mse"],raw_mae=x["mae"],scaled_mse=x["fold_scaled_mse"],scaled_mae=x["fold_scaled_mae"],
                             fit_or_optimizer_updates=0))
    csv_output(safe/"G12_NO_LEARNING_BASELINES.csv",rows)
    prior_q0(root,safe)
    write(safe/"G12_REFERENCE_EVALUATION.json",dict(status="PASS_NO_LEARNING",seconds=round(time.monotonic()-clock,5),
       rows=len(rows),scope="Measured fixed references only on Q1–Q3. K8 uses G11 train-only fixed distance lookup, no optimized weights.",
       new_optimizer_updates=0))
    print("baseline rows",len(rows),"MPS optimizer updates 0")

def score_native(root):
    spec,receipt=read_lock(root)
    stage=root/"restricted"
    dest=stage/"G12_NATIVE_AGGREGATES"
    dest.mkdir(exist_ok=True,mode=0o700)
    records=[]; bands=[]; qualified=[]
    for fold in FOLDS:
        directory=stage/fold/"native_v1"
        m=directory/"MANIFEST.json"
        if not m.is_file():
            continue
        d=read(m)
        if d.get("status")!="PASS_EXECUTED":
            continue
        require(d["fold"]==fold and d["device"]=="mps" and d["optimizer_updates"]==180
                and d["preregistration_sha256"]==receipt["sha256"] and d["original_fold_sha256"]==spec["upstream_folds"][fold],
                "Native result prerequisites not matched")
        bind=read(stage/fold/"G12_FOLD_BINDING.json")
        require(d["input_sha256"]==bind["processed_sha256"] and d["anchor_partition_sha256"]==bind["anchor_partition_sha256"]
                and d["normalizer_sha256"]==bind["normalizer_sha256"],"Native data binding differs")
        require(set(d["arms"])==set(ARMS) and len({q["init_sha256"] for q in d["arms"].values()})==1
                and all(q["updates"]==60 and q["sampler_sha256"]==d["sample_order_sha256"]
                        and q["mask_schedule_sha256"]==d["mask_schedule_sha256"] for q in d["arms"].values()),"Native parity check failed")
        for name,v in d["arms"].items():
            p=directory/v["checkpoint_name"]
            require(p.parent==directory and p.is_file() and not p.is_symlink() and sha_file(p)==v["checkpoint_sha256"],
                    "Native emitted checkpoint SHA mismatch")
        r=load_csv(directory/"G12_FOLD_TRAINED_METRICS.csv")
        b=load_csv(directory/"G12_FOLD_PER_BAND.csv")
        require(len(r)==9 and len(b)==90 and all(x["fold"]==fold for x in r+b),"Native result row binding failed")
        require({(x["arm"],x["context"]) for x in r}=={(x,y) for x in ARMS for y in (VISIBLE,GEO,BLIND)},"Missing native metrics")
        records.extend(r);bands.extend(b);qualified.append(fold)
    dec=spec["decision"]
    meaningful=dec["meaningful_dual_gain_fraction"];complete=set(qualified)==set(FOLDS)
    geo={(r["fold"],r["arm"]):r for r in records if r["context"]==GEO}
    arm_rollups=[];paired=[];paired_counts=[];per_band_counts=[]
    for arm in ARMS:
        subset=[]
        for fold in qualified:
            r=geo[fold,arm]
            raw,scaled=float(r["raw_mse"]),float(r["scaled_mse"])
            gains=[1-raw/float(r["reference_mse"]),1-scaled/float(r["reference_scaled_mse"])]
            lookup=[1-raw/float(r["lookup_mse"]),1-scaled/float(r["lookup_scaled_mse"])]
            subset.append(dict(fold=fold,raw_mean_gain=gains[0],scaled_mean_gain=gains[1],raw_lookup_gain=lookup[0],scaled_lookup_gain=lookup[1]))
            bb=[float(x["band_delta"]) for x in bands if x["fold"]==fold and x["arm"]==arm and x["context"]==GEO]
            per_band_counts.append(dict(fold=fold,arm=arm,improved=sum(v<0 for v in bb),worsened=sum(v>0 for v in bb),tied=sum(v==0 for v in bb)))
        robust=sum(min(x["raw_mean_gain"],x["scaled_mean_gain"])>=meaningful for x in subset)
        worst=min(subset,key=lambda x:min(x["raw_mean_gain"],x["scaled_mean_gain"])) if subset else None
        signal=complete and robust>=dec["replication_count_required"] and worst is not None and min(worst["raw_mean_gain"],worst["scaled_mean_gain"])>=-.05
        arm_rollups.append(dict(arm=arm,complete_folds=len(subset),dual_strict=sum(min(x["raw_mean_gain"],x["scaled_mean_gain"])>0 for x in subset) if subset else None,
            dual_meaningful=robust if subset else None,lookup_dual_meaningful=sum(min(x["raw_lookup_gain"],x["scaled_lookup_gain"])>=meaningful for x in subset) if subset else None,
            worst_relative_fold=worst,max_raw_mse=max((float(geo[f,arm]["raw_mse"]) for f in qualified),default=None),
            max_scaled_mse=max((float(geo[f,arm]["scaled_mse"]) for f in qualified),default=None),
            frozen_signal="PASS_THRESHOLD" if signal else "NOT_MET" if complete else "UNDETERMINED_INCOMPLETE",
            gains=subset))
    for first,second in ((ARMS[1],ARMS[0]),(ARMS[2],ARMS[0]),(ARMS[2],ARMS[1])):
        subset=[]
        for f in qualified:
            r=geo[f,first];c=geo[f,second]
            raw=float(r["raw_mse"]);scaled=float(r["scaled_mse"]);cr=float(c["raw_mse"]);cs=float(c["scaled_mse"])
            row=dict(fold=f,arm=first,reference=second,raw_mse_delta=raw-cr,scaled_mse_delta=scaled-cs,raw_gain=1-raw/cr,scaled_gain=1-scaled/cs)
            paired.append(row);subset.append(row)
        n=sum(min(r["raw_gain"],r["scaled_gain"])>=meaningful for r in subset)
        worst=min((min(r["raw_gain"],r["scaled_gain"]) for r in subset),default=None)
        paired_counts.append(dict(arm=first,reference=second,meaningful_dual_folds=n if subset else None,worst_relative_gain=worst,
             status="PASS_THRESHOLD" if complete and n>=dec["replication_count_required"] and worst>=-.05 else "NOT_MET" if complete else "UNDETERMINED_INCOMPLETE"))
    csv_output(dest/"G12_CROSS_FOLD_MODEL_METRICS.csv",records)
    csv_output(dest/"G12_CROSS_FOLD_PER_BAND.csv",bands)
    csv_output(dest/"G12_GEO_PAIRED_DIFFERENCES.csv",paired)
    csv_output(dest/"G12_GEO_BAND_OUTCOMES.csv",per_band_counts)
    write(dest/"G12_REPLICATION_SUMMARY.json",dict(status="FROZEN_PROTOCOL_CROSS_FOLD_REPLICATION" if complete else "INCOMPLETE",
         completed_folds=qualified,arms=arm_rollups,paired_contrasts=paired_counts,new_updates_count_from_completed_folds=180*len(qualified),
         thresholds=dec,preregistration_sha256=receipt["sha256"],
         scope="Q0 exploratory and excluded. Independent landscape interpretation remains unresolved."))
    print("scored completed frozen folds",qualified)

if __name__=="__main__":
    os.umask(0o077)
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("--controls",action="store_true")
    a=p.parse_args()
    (controls if a.controls else score_native)(a.root.resolve())
