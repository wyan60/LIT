"""G16 selected-input integrity and non-training native MPS parity replay."""
import argparse
import csv
from datetime import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import sys
import time

import numpy as np


def check(test, description):
    if not test:
        raise ValueError(description)


def read(path):
    return json.loads(path.read_text())


def stamp():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def shab(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def git_blob(path):
    b=path.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()


def save_json(path, obj):
    with path.open("x") as out:
        json.dump(obj,out,ensure_ascii=False,indent=2,allow_nan=False)
        out.write("\n")


def save_csv(path,rows):
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with path.open("x",newline="") as out:
        writer=csv.DictWriter(out,fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def checked_file(rows,name,path,expected=None,expected_bytes=None,git_pin=None,private=False):
    check(path.is_file() and not path.is_symlink(),f"{name} missing or symlink")
    st=path.stat()
    if private:
        check(st.st_mode&0o077==0,f"{name} access permissions")
    found=file_sha(path)
    check(expected is None or found==expected,f"{name} byte SHA mismatch")
    check(expected_bytes is None or st.st_size==expected_bytes,f"{name} byte size mismatch")
    if git_pin:
        check(git_blob(path)==git_pin,f"{name} Git blob mismatch")
    rows.append(dict(asset=name,status="REUSE",sha256=found,bytes=st.st_size,
                     prior_sha256=expected,prior_bytes=expected_bytes,prior_git_blob=git_pin,
                     check_basis="PRIOR_DIGEST_MATCH" if (expected or git_pin) else "NEW_BYTE_FINGERPRINT_ONLY"))
    return found


def check_bytes(rows,name,data,expected=None):
    sha=shab(data)
    check(expected is None or sha==expected,f"{name} embedded bytes mismatch")
    rows.append(dict(asset=name,status="REUSE",sha256=sha,bytes=len(data),prior_sha256=expected,
                     check_basis="PRIOR_DIGEST_MATCH" if expected else "NEW_EMBEDDED_BYTE_FINGERPRINT"))


def evidence(root):
    p=root/"safe/G16_PROTOCOL.json"
    spec=read(p)
    proof=read(root/"safe/G16_PROTOCOL_RECEIPT.json")
    check(file_sha(p)==proof["sha256"],"G16 tolerances changed")
    workspace=root.parent.parent
    g12=workspace/"LIT_Phase5_G12_Runs"/spec["upstream"]["g12"]
    g13=workspace/"LIT_Phase5_G13_Runs"/spec["upstream"]["g13"]
    g14=workspace/"LIT_Phase5_G14_Runs"/spec["upstream"]["g14"]
    g15=workspace/"LIT_Phase5_G15_Runs"/spec["upstream"]["g15"]
    rows=[]
    for key,directory,manifest in (("g13",g13,"G13_RUN_MANIFEST.json"),("g14",g14,"G14_RUN_MANIFEST.json"),
                                   ("g15",g15,"G15_RUN_MANIFEST.json"),("g12",g12,"G12_RUN_MANIFEST.json")):
        checked_file(rows,key+"_report_manifest",directory/"safe"/manifest,git_pin=spec["reference_git_blobs"][key])
    check(read(g14/"safe/G14_RUN_MANIFEST.json")["state"]=="INDEPENDENT_REFERENCE_UNAVAILABLE","G14 state mismatch")
    for name,sha in spec["pinned_g12_archive_sha256"].items():
        checked_file(rows,name,g12/"safe"/name,expected=sha)
    old=read(g12/"safe/G12_PREREGISTRATION.json")
    frozen=read(g12/"safe/G12_PREREGISTRATION_RECEIPT.json")
    check(frozen["verified_before_input_preparation"] and file_sha(g12/"safe/G12_PREREGISTRATION.json")==frozen["sha256"],
          "G12 preregistration is not bound")
    upstream=old["upstream_assets"]
    g10=workspace/"LIT_Phase5_G10_Runs"/"G10_20270102_095657_2c1bd9eb"/"safe/prepare_g10.py"
    model=workspace/"LIT_Phase5_G11_Runs"/"G11_20270102_111318_41519833"/"safe/model_g11.py"
    checked_file(rows,"upstream_prepare_g10",g10,git_pin=upstream["g10_prepare_blob"])
    checked_file(rows,"upstream_encoder_g11",model,git_pin=upstream["g11_model_blob"])
    fold,arm=spec["chosen_fold"],spec["arm"]
    directory=g12/"restricted"/fold
    native=directory/"native_v1"
    binding_path=directory/"G12_FOLD_BINDING.json"
    native_path=native/"MANIFEST.json"
    b=read(binding_path)
    n=read(native_path)
    checked_file(rows,"fold_binding_private",binding_path,private=True)
    checked_file(rows,"native_manifest_private",native_path,private=True)
    check(b["fold"]==n["fold"]==fold and b["status"]=="PASS_INPUT_READY" and n["status"]=="PASS_EXECUTED"
          and n["device"]=="mps" and n["torch"]==spec["expected_torch"] and n["optimizer_updates"]==180,
          "Unexpected native fold execution receipt")
    for bk,nk in (("processed_sha256","input_sha256"),("normalizer_sha256","normalizer_sha256"),
                  ("anchor_partition_sha256","anchor_partition_sha256"),("original_fold_sha256","original_fold_sha256"),
                  ("preregistration_sha256","preregistration_sha256")):
        check(b[bk]==n[nk],f"Native and input binding disagree: {bk}")
    check(n["preregistration_sha256"]==frozen["sha256"]
          and n["original_fold_sha256"]==old["upstream_folds"][fold],"Selected fold preregistration mismatch")
    records=read(g13/"safe/G13_RUN_MANIFEST.json")["analysis"]["checkpoint_provenance"]
    g13_ref=next(v for v in records if v["fold"]==fold and v["arm"]==arm)
    g15_ref=next(v for v in read(g15/"safe/G15_RUN_MANIFEST.json")["inherited_checkpoint_provenance"]
                 if v["fold"]==fold and v["arm"]==arm)
    check(g15_ref==g13_ref and b["processed_sha256"]==g13_ref["prepared_binding_sha256_record"],
          "G13/G15 checkpoint provenance mismatch")
    arm_meta=n["arms"][arm]
    check(arm_meta["checkpoint_name"]==arm+".pt" and arm_meta["status"]=="PASS_EXECUTED" and arm_meta["updates"]==60
          and arm_meta["checkpoint_sha256"]==g13_ref["recorded_checkpoint_sha256"],
          "Checkpoint arm mismatch")
    checkpoint=native/(arm+".pt")
    checked_file(rows,"checkpoint_one_arm",checkpoint,arm_meta["checkpoint_sha256"],
                 g13_ref["checkpoint_bytes_present"],private=True)
    prepared=directory/"prepared.npz"
    checked_file(rows,"prepared_fold_input",prepared,b["processed_sha256"],b["processed_bytes"],private=True)
    with np.load(prepared,allow_pickle=False) as data:
        a={k:data[k] for k in ("fold","original_fold_sha256","x","y","xy","phase","use","types",
                               "ymean","yscale","tmean","tscale")}
    check(str(a["fold"].item())==fold and str(a["original_fold_sha256"].item())==b["original_fold_sha256"],
          "Embedded fold binding mismatch")
    check_bytes(rows,"train_only_normalizer_ymean_yscale_tmean_tscale",
                b"".join(a[k].tobytes() for k in ("ymean","yscale","tmean","tscale")),b["normalizer_sha256"])
    check_bytes(rows,"anchor_partition",a["xy"].astype("<i8").tobytes()+a["phase"].tobytes(),
                b["anchor_partition_sha256"])
    check_bytes(rows,"exact_source_token_mask_within_hashed_fold",a["use"].tobytes())
    check_bytes(rows,"exact_slot_type_order_within_hashed_fold",a["types"].tobytes())
    check_bytes(rows,"actual_model_input_x_within_hashed_fold",a["x"].tobytes())
    # G7 spatial mask file is the exact linked payload, not a new terrain audit.
    source=workspace/"LIT_Phase5_G7_Runs/G7_20270101_233230_51608616/restricted"
    g7_summary=read(source/"G7_RESTRICTED_OUTPUT_MANIFEST.json")["artifacts"]["terrain_folds.npz"]
    path=source/"terrain_folds.npz"
    checked_file(rows,"g7_bound_fold_masks",path,b["prior_prepared_source_sha256"]["terrain_folds.npz"],
                 g7_summary["bytes"],private=True)
    with np.load(path,allow_pickle=False) as src:
        splits=src["splits"][int(fold[-1])]
    check_bytes(rows,"g7_selected_q1_train_test_purge",splits.tobytes(),old["upstream_folds"][fold])
    check(a["x"].shape==(len(a["phase"]),13,36) and a["use"].shape==(len(a["phase"]),13)
          and a["use"].dtype==np.bool_ and a["phase"].dtype==np.bool_
          and np.array_equal(a["types"],[0,1,1,1,1,2,2,2,3,3,3,4,4])
          and np.isfinite(a["x"]).all() and np.isfinite(a["y"]).all() and not a["use"][:,11:].any(),
          "Archived input tensor/mask schema mismatch")
    held=np.flatnonzero(a["phase"])
    check(len(held)==spec["expected_n"],"Unexpected heldout count")
    archive=native/(arm+"_restricted_predictions.npz")
    checked_file(rows,"archived_heldout_npz",archive,private=True)
    saved={}
    with np.load(archive,allow_pickle=False) as v:
        check(np.array_equal(v["xy"],a["xy"][held]) and np.array_equal(v["y"],a["y"][held]),
              "Saved vectors or predictions do not match ordered heldout anchors")
        for mode in spec["contexts"]:
            for kind,dim in (("latent",64),("pred",10)):
                key=mode+"_"+kind
                saved[key]=v[key]
                check(saved[key].shape==(len(held),dim) and np.isfinite(saved[key]).all(),f"Invalid {key}")
                check_bytes(rows,"archived_"+key,saved[key].tobytes())
    # Resolve the exact original mask function only after all its code is pinned.
    sys.path.insert(0,str(g12/"safe"))
    import train_g12 as runner
    check(Path(runner.__file__).resolve()==(g12/"safe/train_g12.py").resolve(),"Original mask origin mismatch")
    modes={}
    for code,mode in enumerate(spec["contexts"]):
        modes[mode]=runner.slot_mask(a["use"][held],spec["groups"],np.full(len(held),code))
        check_bytes(rows,"replay_mask_"+mode,modes[mode].tobytes())
    return spec,proof,rows,a,held,saved,modes,checkpoint,model


def metrics(ref,actual,atol,rtol,floor):
    check(ref.shape==actual.shape and np.isfinite(actual).all() and np.isfinite(ref).all(),"Nonfinite or mis-shaped replay")
    d=np.abs(actual-ref)
    equal=actual==ref
    return dict(max_abs=float(d.max()),max_relative=float((d/np.maximum(np.abs(ref),floor)).max()),
                median_abs=float(np.median(d)),exact_elements=int(equal.sum()),
                exact_rows=int(equal.all(1).sum()),elements=int(equal.size),
                failing_elements=int((d>atol+rtol*np.abs(ref)).sum()),
                pass_tolerance=bool((d<=atol+rtol*np.abs(ref)).all()))


def parity(root, checked):
    spec,proof,rows,a,held,saved,modes,checkpoint,model=checked
    stamp0=stamp()
    started=time.perf_counter()
    check(not os.environ.get("CODEX_SANDBOX"),"WAITING_FOR_NATIVE_TERMINAL_EXECUTION")
    check(os.environ.get("PYTORCH_ENABLE_MPS_FALLBACK","0")=="0","MPS fallback disabled by protocol")
    import torch
    check(torch.__version__==spec["expected_torch"] and torch.backends.mps.is_available()
          and platform.machine()=="arm64","Original Mac MPS backend/version required")
    folder=root/"restricted/native_parity"
    folder.mkdir(mode=0o700,exist_ok=False)
    save_json(folder/"SOURCE_RECEIPT.json",rows)
    check(file_sha(checkpoint)==next(r["sha256"] for r in rows if r["asset"]=="checkpoint_one_arm"),"Checkpoint changed")
    pack=torch.load(checkpoint,map_location="cpu",weights_only=True)
    check(pack["fold"]==spec["chosen_fold"] and pack["architecture"]=="64D/2layers/4heads"
          and pack["group_count"]==spec["groups"] and
          pack["preregistration_sha256"]==spec["pinned_g12_archive_sha256"]["G12_PREREGISTRATION.json"],
          "Model envelope mismatch")
    mod=importlib.util.spec_from_file_location("g16_pinned_encoder",model)
    encoder=importlib.util.module_from_spec(mod)
    mod.loader.exec_module(encoder)
    torch.manual_seed(spec["seed"])
    net=encoder.Encoder()
    net.load_state_dict(pack["model_state"],strict=True)
    net.requires_grad_(False).to("mps").eval()
    assert next(net.parameters()).device.type=="mps"
    types=torch.tensor(a["types"].tolist(),dtype=torch.long,device="mps")
    table=[]; values={}; settings=spec["parity"]; calls=0
    with torch.inference_mode():
        for mode in spec["contexts"]:
            raw=[]; latent=[]
            for offset in range(0,len(held),spec["batch_size"]):
                ix=held[offset:offset+spec["batch_size"]]
                mask=modes[mode][offset:offset+len(ix)]
                x=torch.tensor(np.where(mask[...,None],a["x"][ix],0).tolist(),dtype=torch.float32,device="mps")
                active=torch.tensor(mask.tolist(),dtype=torch.bool,device="mps")
                pred,z=net(x,types,active)
                raw.extend(pred.detach().cpu().tolist())
                latent.extend(z.detach().cpu().tolist())
                calls+=1
            values[mode+"_latent"]=np.asarray(latent)
            values[mode+"_pred"]=np.asarray(raw)*a["yscale"]+a["ymean"]
            for kind,dim in (("latent",64),("pred",10)):
                k=mode+"_"+kind
                atol,rtol=settings[kind+"_atol"],settings[kind+"_rtol"]
                stats=metrics(saved[k],values[k],atol,rtol,settings["max_relative_denominator_floor"])
                if kind=="latent":
                    stats["exact_fp32_bits"]=int((saved[k].astype("<f4").view("<u4")==values[k].astype("<f4").view("<u4")).sum())
                table.append(dict(context=mode,artifact=kind,n=len(held),dimensions=dim,atol=atol,rtol=rtol,**stats))
    torch.mps.synchronize()
    both=all(r["pass_tolerance"] for r in table)
    save_csv(folder/"PARITY_QA.csv",table)
    with (folder/"PRIVATE_REPLAY.npz").open("xb") as out:
        np.savez_compressed(out,row_col=a["xy"][held],prepared_row_ids=held,**values)
    save_json(folder/"NATIVE_PARITY_RESULT.json",dict(state="PARITY_PASS" if both else "PARITY_HOLD",
         fold=spec["chosen_fold"],arm=spec["arm"],protocol_sha256=proof["sha256"],
         start=stamp0,end=stamp(),seconds=round(time.perf_counter()-started,6),calls=calls,
         samples=len(held),outputs=len(held)*len(spec["contexts"]),new_optimizer_updates=0,
         runtime=dict(device="mps",torch=torch.__version__,python=platform.python_version(),arch=platform.machine()),
         checkpoint_sha256=next(r["sha256"] for r in rows if r["asset"]=="checkpoint_one_arm"),
         normalizer_sha256=next(r["sha256"] for r in rows if r["asset"].startswith("train_only_normalizer")),
         next_gate="TILE_SELECTION_ELIGIBLE" if both else "STOP_BEFORE_TILES"))
    print("PARITY_PASS" if both else "PARITY_HOLD",flush=True)
    return 0 if both else 4


def main():
    os.umask(0o077)
    parser=argparse.ArgumentParser()
    parser.add_argument("root",type=Path)
    parser.add_argument("--native",action="store_true")
    args=parser.parse_args()
    root=args.root.resolve()
    if args.native and os.environ.get("CODEX_SANDBOX"):
        print("WAITING_FOR_NATIVE_TERMINAL_EXECUTION",file=sys.stderr)
        return 78
    started=time.perf_counter()
    evidence_result=evidence(root)
    receipt_path=root/"qa/G16_SOURCE_INTEGRITY.json"
    if args.native:
        frozen=read(receipt_path)
        check(frozen["protocol_sha256"]==evidence_result[1]["sha256"]
              and frozen["assets"]==evidence_result[2],"Previously read bytes have changed")
        return parity(root,evidence_result)
    save_json(receipt_path,dict(state="PASS_SELECTED_SOURCE_BYTES",protocol_sha256=evidence_result[1]["sha256"],
                               finished=stamp(),seconds=round(time.perf_counter()-started,6),assets=evidence_result[2]))
    print("PASS_SELECTED_SOURCE_BYTES",len(evidence_result[2]),flush=True)
    return 0


if __name__=="__main__":
    sys.exit(main())
