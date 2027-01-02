"""Read-only numerical verification of the archived G20 MPS execution."""
import math
from datetime import datetime
from pathlib import Path
import re
import shutil
import sys
import time

import numpy as np

DEST=Path(__file__).resolve().parent
RUN=DEST.parent
sys.path.insert(0,str(RUN/"safe"))
import g20

ERROR=("raw_mse","scaled_mse","raw_mae","scaled_mae")
FOLDS=g20.FOLDS
MODES=g20.base.MODES
GEO=g20.base.GEO
ARMS=("CONTROL","VARIANCE_AUX")

def equal(value,recorded):
    if value is None:
        return recorded in ("",None)
    if isinstance(value, bool):
        return str(value)==str(recorded)
    return math.isclose(float(value),float(recorded),rel_tol=1e-10,abs_tol=1e-12)

def checked(values,row,label):
    assert all(equal(v,row[k]) for k,v in values.items()),label

def index(rows,keys):
    m={tuple(x[k] for k in keys):x for x in rows}
    assert len(m)==len(rows)
    return m

def metrics_arrays(pred,labels,std):
    e=pred.astype(float)-labels.astype(float)
    sq=np.mean(e*e,axis=0)
    ab=np.mean(abs(e),axis=0)
    return dict(raw_mse=sq,scaled_mse=sq/std**2,raw_mae=ab,scaled_mae=ab/std)

def run():
    start=time.perf_counter()
    lock=g20.frozen_check()
    protocol=g20.read(RUN/"safe/G20_PREREGISTRATION.json")
    src=RUN/"native_summary"
    frozen=g20.read(src/"G20_FROZEN_NUMBERS.json")
    receipt=RUN/"restricted/NATIVE_SESSION.json"
    session=g20.read(receipt)
    assert g20.sha(receipt)==frozen["native_session_sha256"]
    assert session==frozen["native"] and session["run_id"]==RUN.name==frozen["run_id"]
    assert session["device"]=="mps" and session["status"]=="PASS_MPS_180" and session["optimizer_updates"]==180
    assert session["prereg_sha256"]==lock["lock_sha256"]["G20_PREREGISTRATION.json"]
    assert list(session["folds"])==list(FOLDS) and frozen["new_control_updates"]==0 and not frozen["knowledge_core_used"]
    assert all(session[k]==protocol["backend"][k] for k in ("device","torch","python","machine"))
    assert math.isclose(session["negative_qa"]["constant_loss"],.9801,abs_tol=2e-6)
    assert all(session["negative_qa"][k] for k in ("finite_constant_grad","constant_grad_zero","finite_nonzero_perturbed_grad"))
    assert set(frozen["file_sha256"])=={"G20_SCORES.csv","G20_BANDS.csv","G20_LATENT.csv","G20_LOSS.csv","G20_PAIRED_GEO.csv"}
    for n,s in frozen["file_sha256"].items():
        assert g20.sha(src/n)==s,n
    scores=index(g20.csvread(src/"G20_SCORES.csv"),["fold","arm","context"])
    bands=index(g20.csvread(src/"G20_BANDS.csv"),["fold","arm","context","band"])
    lat=index(g20.csvread(src/"G20_LATENT.csv"),["fold","arm","context"])
    losses=index(g20.csvread(src/"G20_LOSS.csv"),["fold","arm","step"])
    pair_csv=index(g20.csvread(src/"G20_PAIRED_GEO.csv"),["fold"])
    assert (len(scores),len(bands),len(lat),len(losses),len(pair_csv))==(27,270,18,360,3)
    upstream=g20.common.legacy(g20.G12,"evaluate_g11")
    readbacks=[]
    observed=[]
    for fold in FOLDS:
        a,draws,cats,mask,old,pin=g20.check_fold(fold,upstream)
        p=a["phase"]
        dst=RUN/"restricted"/fold
        rec=g20.read(dst/"MANIFEST.json")
        ref=session["folds"][fold]
        assert g20.sha(dst/"MANIFEST.json")==ref["receipt_sha256"] and rec["fold"]==fold
        assert rec["optimizer_updates"]==ref["optimizer_updates"]==60 and rec["control_optimizer_updates_new"]==0
        assert rec["status"]==ref["status"]=="PASS_EXECUTED" and rec["binding"]==pin==lock["folds"][fold]
        assert rec["actual_mask_sha256"]==g20.arrsha(mask)==pin["actual_mask_sha256"]
        assert rec["batch0_actual_mask_sha256"]==g20.arrsha(mask[0])==pin["batch0_actual_mask_sha256"]
        assert not p[draws].any() and not mask[cats==1,1:5].any() and not mask[cats==2].any()
        assert rec["init_sha256"]==pin["archived_init_sha256"]
        assert rec["archived_first_s2_mse"]==pin["archived_batch0_mse"]
        assert math.isclose(rec["first_s2_mse"],pin["archived_batch0_mse"],rel_tol=protocol["batch0_tolerance"]["mse_rel"],
                            abs_tol=protocol["batch0_tolerance"]["mse_abs"])
        for field in ("batch0_forward_sha256","batch0_latent_sha256"):
            assert re.fullmatch("[a-f0-9]{64}",rec[field])
        for name,field in (("VARIANCE_AUX.pt","checkpoint_sha256"),("PREDICTIONS.npz","prediction_sha256"),("LOSS.csv","loss_log_sha256")):
            assert g20.sha(dst/name)==rec[field]
        _,oldpaths=g20.fold_paths(fold)
        for arm,file in (("CONTROL",oldpaths[2]),("VARIANCE_AUX",dst/"LOSS.csv")):
            log=g20.csvread(file);assert len(log)==60
            for j,row in enumerate(log,1):
                assert int(row["step"])==j
                if arm=="CONTROL":
                    assert equal(row["loss"],losses[(fold,arm,str(j))]["mse"])
                else:
                    row={k:float(v) for k,v in row.items()}
                    assert 0<=row["var_aux"]<=1 and row["elapsed_seconds"]>=0
                    assert math.isclose(row["total"],row["mse"]+.01*row["var_aux"],rel_tol=1e-6,abs_tol=2e-7)
                    checked(row,losses[(fold,arm,str(j))],f"{fold} loss {j}")
            if arm=="VARIANCE_AUX":
                assert equal(log[0]["mse"],rec["first_s2_mse"])
        for arm,path in (("CONTROL",oldpaths[-1]),("VARIANCE_AUX",dst/"PREDICTIONS.npz")):
            with np.load(path,allow_pickle=False) as pred:
                assert np.array_equal(pred["xy"],a["xy"][p]) and np.array_equal(pred["y"],a["y"][p])
                for mode in MODES:
                    arr=metrics_arrays(pred[mode+"_pred"],a["y"][p],a["yscale"])
                    key=fold,arm,mode
                    assert int(scores[key]["n"])==int(p.sum())
                    checked({k:np.mean(v) for k,v in arr.items()},scores[key],key)
                    for j,band in enumerate(g20.base.BANDS):
                        assert int(bands[(*key,band)]["n"])==int(p.sum())
                        checked({k:v[j] for k,v in arr.items()},bands[(*key,band)],(*key,band))
                    z=pred[mode+"_latent"]
                    r=g20.rank(z)
                    assert r["collapse"]==(mode==g20.base.BLIND)
                    checked({**r,**g20.geo(z,a["xy"][p],a["x"][p,0,:13],r["collapse"])},lat[key],key)
        for name in ("train_mean","visible_mean","geo_k8_two_group"):
            m=old["baselines"][name]
            key=fold,name,"REFERENCE"
            checked(dict(zip(ERROR,(m["mse"],m["fold_scaled_mse"],m["mae"],m["fold_scaled_mae"]))),scores[key],key)
            for j,b in enumerate(g20.base.BANDS):
                checked({k:m["band_"+k.replace("raw_","")][j] for k in ERROR},bands[(*key,b)],(*key,b))
        base,aux=[scores[(fold,x,GEO)] for x in ARMS]
        r0,r1=[lat[(fold,x,GEO)] for x in ARMS]
        changes={f"{k}_cost":float(aux[k])/float(base[k])-1 for k in ERROR}
        summary=dict(fold=fold,n=int(base["n"]),rank_control=float(r0["effective_rank"]),rank_aux=float(r1["effective_rank"]),
                     rank_gain=float(r1["effective_rank"])-float(r0["effective_rank"]),**changes,
                     pc1_delta=float(r1["pc1"])-float(r0["pc1"]),
                     knn_recall_delta=float(r1["geo_4nn_recall"])-float(r0["geo_4nn_recall"]),
                     terrain_r_delta=float(r1["terrain_rank_r"])-float(r0["terrain_rank_r"]))
        summary["warning"]=max(changes["raw_mse_cost"],changes["scaled_mse_cost"])>protocol["success"]["max_relative_mse_cost_either"]
        checked({k:v for k,v in summary.items() if k!="fold"},pair_csv[(fold,)],fold)
        stored=next(x for x in frozen["paired"] if x["fold"]==fold)
        checked({k:v for k,v in summary.items() if k!="fold"},stored,fold)
        observed.append(summary)
        duration=(datetime.fromisoformat(rec["end"])-datetime.fromisoformat(rec["start"])).total_seconds()
        readbacks.append(dict(fold=fold,train=pin["train"],heldout=pin["heldout"],updates=60,seconds=duration,
                              checkpoint_sha256=rec["checkpoint_sha256"],prediction_sha256=rec["prediction_sha256"],
                              loss_log_sha256=rec["loss_log_sha256"],initial_weights_match=True,
                              first_s2_mse=rec["first_s2_mse"],historical_s2_mse=pin["archived_batch0_mse"],
                              historical_scalar_exact=rec["first_s2_mse"]==pin["archived_batch0_mse"],
                              batch0_forward_sha256=rec["batch0_forward_sha256"],batch0_latent_sha256=rec["batch0_latent_sha256"],
                              actual_mask_sha256=rec["actual_mask_sha256"],batch0_mask_sha256=rec["batch0_actual_mask_sha256"],
                              prepared_sha256=pin["input_sha256"],normalizer_sha256=pin["normalizer_sha256"],
                              sample_order_sha256=pin["sample_order_sha256"],category_schedule_sha256=pin["category_schedule_sha256"]))
    met=sum(r["rank_gain"]>0 for r in observed)>=protocol["success"]["min_strict_rank_gain_folds"] and not any(r["warning"] for r in observed)
    result="DESCRIPTIVE_RANK_GAIN_WITH_BOUNDED_PREDICTION_COST" if met else "CRITERION_NOT_MET"
    assert frozen["descriptive_decision"]==result
    effects=[]
    latent_effects=[]
    for fold in FOLDS:
        for mode in MODES:
            for name in ["ALL_G10_BANDS",*g20.base.BANDS]:
                source=scores if name=="ALL_G10_BANDS" else bands
                keys=[(fold,arm,mode)+(() if name=="ALL_G10_BANDS" else (name,)) for arm in ARMS]
                a,b=[source[x] for x in keys]
                for k in ERROR:
                    c,d=float(a[k]),float(b[k])
                    effects.append(dict(fold=fold,context=mode,band=name,metric=k,control=c,aux=d,
                                        relative_change=d/c-1,disposition="WORSE" if d>c else ("BETTER" if d<c else "EQUAL")))
            a,b=[lat[(fold,arm,mode)] for arm in ARMS]
            for k in ("effective_rank","pc1","pc3","zscore_effective_rank","geo_4nn_recall","terrain_rank_r"):
                c,d=(float(x[k]) if x[k] else None for x in (a,b))
                delta=d-c if c is not None and d is not None else None
                latent_effects.append(dict(fold=fold,context=mode,metric=k,control=c,aux=d,delta=delta,
                    direction="UNDEFINED" if delta is None else "UP" if delta>0 else "DOWN" if delta<0 else "EQUAL"))
    # Keep the upstream frozen tables byte-identical in the new archive.
    for n in (*frozen["file_sha256"],"G20_FROZEN_NUMBERS.json"):
        shutil.copyfile(src/n,DEST/n)
    for n in ("g20.py","run_g20_native.sh","G20_PREREGISTRATION.json","G20_PRE_EXECUTION_LOCK.json"):
        shutil.copyfile(RUN/"safe"/n,DEST/n)
    shutil.copyfile(receipt,DEST/"G20_NATIVE_SESSION.json")
    g20.csvwrite(DEST/"G20_VERIFIED_FOLD_EVIDENCE.csv",readbacks)
    g20.csvwrite(DEST/"G20_ALL_ERROR_CHANGES.csv",effects)
    g20.csvwrite(DEST/"G20_ALL_LATENT_CHANGES.csv",latent_effects)
    session_seconds=(datetime.fromisoformat(session["end"])-datetime.fromisoformat(session["start"])).total_seconds()
    g20.write(DEST/"G20_FINAL_RUN_MANIFEST.json",dict(run_id=RUN.name,version="final_v1",MPS_status=session["status"],
        verified_at=g20.stamp(),verification_wall_seconds=time.perf_counter()-start,session_seconds=session_seconds,
        new_aux_updates=180,new_control_updates=0,recovery_training=0,recovery_inference=0,decision=result,
        selected_metrics=observed,original_session_sha256=g20.sha(receipt),original_frozen_numbers_sha256=g20.sha(src/"G20_FROZEN_NUMBERS.json"),
        prereg_sha256=session["prereg_sha256"],validation_counts=dict(score_rows=len(scores),band_rows=len(bands),latent_rows=len(lat),loss_rows=len(losses)),
        formal_adoption="HOLD",independent_boundary="INDEPENDENT_REFERENCE_UNAVAILABLE",landscape_accuracy="NOT_TESTED"))
    print(result,"executed updates",session["optimizer_updates"])

if __name__=="__main__":
    run()
