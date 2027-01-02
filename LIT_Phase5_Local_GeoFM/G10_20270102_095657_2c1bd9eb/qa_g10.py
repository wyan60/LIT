"""Execute source-safe readiness checks and real non-learning S2 baselines."""
import argparse
import csv
import json
import os
from pathlib import Path
import subprocess
import time

import numpy as np

from train_g10 import active_slots,numbers,read_input,stage_count


def main(root):
    start=time.monotonic()
    safe=root/"safe"
    d,bind=read_input(root)
    train=d["x"][~d["phase"]]
    test=d["x"][d["phase"]]
    use=d["use"][d["phase"]]
    qa=[
     ("physical_and_four_spectral_visible_tokens",np.all(use[:,0:5])),
     ("train_and_test_nonempty",len(train)>0 and len(test)>0),
     ("natural_arm_disables_object_and_text",not active_slots(use,1)[:,5:].any()),
     ("two_group_arm_disables_text",not active_slots(use,2)[:,11:].any()),
     ("blind_has_no_inputs",not active_slots(use,2,blind_rows=np.ones(len(use),dtype=bool)).any()),
     ("staged_schedule_balanced_30_30",[stage_count(k,60,2,True) for k in (0,29,30,59)]==[1,1,2,2]),
     ("simultaneous_schedule_both_always",all(stage_count(k,60,2,False)==2 for k in range(60))),
     ("no_text_substitution",not d["use"][:,11:13].any()),
     ("scheduler_train_only",not d["phase"][np.flatnonzero(~d["phase"])[np.random.default_rng(42).integers(0,len(train),size=(60,16))]].any()),
    ]
    proc=subprocess.run(["/bin/bash","-n",str(safe/"run_g10_native.sh")],capture_output=True,timeout=5)
    qa.append(("native_shell_syntax",proc.returncode==0))
    verify=subprocess.run([str(safe/"run_g10_native.sh"),"--check"],capture_output=True,text=True,timeout=10)
    qa.append(("native_interpreter_closed_input_readback_no_torch",verify.returncode==0 and "PASS_INPUT_READBACK_NO_TORCH" in verify.stdout))
    flag=os.environ.get("CODEX_SANDBOX","")
    if flag:
        denied=subprocess.run([str(safe/"run_g10_native.sh")],capture_output=True,text=True,timeout=5)
        qa.append(("launcher_blocks_restricted_context_before_torch",denied.returncode==78 and "WAITING_FOR_NATIVE_TERMINAL_EXECUTION" in denied.stderr))
        blocker=denied.returncode
    else:
        blocker=None
    for name,ok in qa:
        if not ok:
            raise ValueError("Readiness check failed "+name)
    p=d["phase"]
    rows=[]
    for mode in ("visible","blind"):
        m=numbers(d[mode+"_baseline"][p],d["y"][p],d["yscale"])
        rows.append(dict(regime=mode,baseline="visible_disjoint_neighbor_mean" if mode=="visible" else "training_support_mean",
            heldout_centers=int(p.sum()),target_channels=d["y"].shape[1],mse=m["mse"],mae=m["mae"],fold_scaled_mse=m["fold_scaled_mse"],
            real_optimizer_updates=0))
    with (safe/"G10_NO_LEARNING_BASELINES.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
    report={"status":"BASELINES_EVALUATED_REAL_S2_NO_LEARNING","qa":[dict(check=k,status="PASS") for k,v in qa],
            "seconds":round(time.monotonic()-start,6),"test_fold":"Q0",
            "native_runner_blocked_exit":blocker,"mps_or_torch_started":False,"real_optimizer_updates":0,
            "synthetic_optimizer_updates":0,"code_guard_scope":"native launcher + input contract checks; Torch forward/backward unexecuted",
            "native_execute":"WAITING_FOR_NATIVE_TERMINAL_EXECUTION","artifact_binding_sha256":bind["sha256"]}
    (safe/"G10_READINESS_QA.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"checks":len(qa),"real_baselines":len(rows),"seconds":report["seconds"]}))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);main(p.parse_args().root.resolve())
