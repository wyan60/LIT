"""G12 frozen protocol, imports and independent fold-binding checks."""
from pathlib import Path
import hashlib
import importlib
import json
import re
import sys

import numpy as np

FOLDS=("Q1","Q2","Q3")
G7="G7_20270101_233230_51608616"
G10="G10_20270102_095657_2c1bd9eb"
G11="G11_20270102_111318_41519833"
TYPES=np.array([0,1,1,1,1,2,2,2,3,3,3,4,4],dtype=np.int64)

def require(ok, why):
    if not ok:
        raise ValueError(why)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def sha_file(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def git_blob(path):
    content=path.read_bytes()
    return hashlib.sha1(f"blob {len(content)}\0".encode()+content).hexdigest()

def read(path):
    return json.loads(path.read_text())

def write(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n")

def workspace(root):
    return root.resolve().parent.parent

def read_lock(root):
    p=root/"safe/G12_PREREGISTRATION.json"
    receipt=read(root/"safe/G12_PREREGISTRATION_RECEIPT.json")
    spec=read(p)
    require(receipt["run_id"]==spec["run_id"]==root.name,"Foreign G12 registration")
    require(receipt["verified_before_input_preparation"] is True and re.fullmatch("[0-9a-f]{40}",receipt["commit"]),
            "Immutable registration receipt required")
    require(sha_file(p)==receipt["sha256"] and git_blob(p)==receipt["blob"],"Frozen registration changed")
    require(tuple(spec["fold_ids"])==FOLDS and spec["q0_prohibited"],"Q0 is not eligible")
    model=spec["model"]
    require((model["dim"],model["layers"],model["heads"],model["seed"],model["steps_per_arm"],
             model["batch"],model["lr"],model["stage_switch_after"])==(64,2,4,42,60,16,.001,30),
             "Frozen training settings mismatch")
    require([model["mask_schedule"][k] for k in ("visible","geo_context","query_only")]==[8,6,2],
            "Frozen mask allocation mismatch")
    require(spec["data"]["radius_cells"]=={"g7_purge":32,"terrain":56,"s2":4}
            and spec["data"]["anchor_stride_cells"]==10 and spec["data"]["neighbor_cardinal_offset_cells"]==9
            and spec["data"]["object_context_m"]==30,"Frozen support settings mismatch")
    return spec,receipt

def legacy(root,module):
    spec,_=read_lock(root)
    parts={"prepare_g10":("G10",G10,"g10_prepare_blob"),"evaluate_g11":("G11",G11,"g11_metrics_blob"),
           "model_g11":("G11",G11,"g11_model_blob")}
    phase,run,pin=parts[module]
    folder=workspace(root)/("LIT_Phase5_"+phase+"_Runs")/run/"safe"
    path=folder/(module+".py")
    require(git_blob(path)==spec["upstream_assets"][pin],"Frozen dependency code changed: "+module)
    sys.path.insert(0,str(folder))
    result=importlib.import_module(module)
    require(Path(result.__file__).resolve()==path.resolve(),"Incorrect dependency origin")
    return result

def fold_rect(fold):
    require(fold in FOLDS,"Only Q1, Q2, Q3 may be loaded")
    i=int(fold[-1])
    r0,r1=(0,201) if i<2 else (201,402)
    c0,c1=(0,215) if i%2==0 else (215,431)
    return r0,r1,c0,c1

def geometric_masks(fold):
    r0,r1,c0,c1=fold_rect(fold)
    y,x=np.indices((402,431))
    test=(y>=r0)&(y<r1)&(x>=c0)&(x<c1)
    train=~((y>=r0-32)&(y<r1+32)&(x>=c0-32)&(x<c1+32))
    return train,test

def normalizer_hash(a):
    return digest(a["ymean"].tobytes()+a["yscale"].tobytes()+a["tmean"].tobytes()+a["tscale"].tobytes())

def split_hash(a):
    return digest(a["xy"].astype("<i8").tobytes()+a["phase"].tobytes())

def source_support_counts(a):
    rows={}
    for partition,p in (("train",~a["phase"]),("heldout",a["phase"])):
        masks=a["use"][p]
        n=int(p.sum())
        counts={"terrain":int(masks[:,0].sum()),"h27":int(masks[:,5:8].any(1).sum()),
                "fude":int(masks[:,8:11].any(1).sum()),"either_object":int(masks[:,5:11].any(1).sum()),
                "eligible":n}
        rows[partition]={**counts,**{k+"_fraction":v/n if n else 0. for k,v in counts.items() if k!="eligible"}}
    return rows

def enforce_eligibility(coverage, spec):
    e=spec["eligibility"]
    require(coverage["train"]["eligible"]>=e["min_train_centers"] and coverage["heldout"]["eligible"]>=e["min_heldout_centers"],
            "Insufficient eligible centers")
    for c in coverage.values():
        require(c["terrain_fraction"]>=e["min_terrain_context_fraction_each_partition"],"Incomplete terrain")
        require(c["either_object_fraction"]>=e["min_any_object_context_fraction_each_partition"],"Insufficient combined object coverage")
        require(min(c["h27_fraction"],c["fude_fraction"])>=e["min_each_object_group_fraction_each_partition"],
                "Insufficient H27 or parcel coverage")

def validate_arrays(a,fold,spec):
    require(fold in FOLDS and str(a["fold"].item())==fold,"Fold file ID does not match requested fold")
    require(str(a["original_fold_sha256"].item())==spec["upstream_folds"][fold],"Fold file G7 fingerprint mismatch")
    n=len(a["phase"])
    require(a["phase"].dtype==bool and a["use"].dtype==bool and a["x"].shape==(n,13,36)
            and a["use"].shape==(n,13) and a["y"].shape==(n,10) and a["xy"].shape==(n,2),"Bad fold tensor schema")
    require(np.issubdtype(a["xy"].dtype,np.integer) and a["phase"].shape==(n,) and np.array_equal(a["types"],TYPES),
            "Bad coordinate, partition or slot layout")
    require(np.isfinite(a["x"]).all() and np.isfinite(a["y"]).all() and np.isfinite(a["yscale"]).all()
            and (a["yscale"]>0).all() and not a["use"][:,11:].any() and a["use"][:,:5].all(),"Missing valid natural or unexpected text")
    train,held=geometric_masks(fold)
    y,x=a["xy"].T
    require(((y>=0)&(y<402)&(x>=0)&(x<431)).all() and (a["xy"]%10==0).all()
            and len(np.unique(a["xy"],axis=0))==n,"Wrong anchor lattice or duplicate anchors")
    require(train[y[~a["phase"]],x[~a["phase"]]].all() and held[y[a["phase"]],x[a["phase"]]].all(),
            "Fold geometry mismatches registered train/heldout regions")
    require(np.array_equal(a["blind_baseline"],np.broadcast_to(a["ymean"],(n,10))),"Blind baseline differs from fold mean")
    coverage=source_support_counts(a)
    enforce_eligibility(coverage,spec)
    return coverage

def load_fold(root,fold):
    spec,receipt=read_lock(root)
    require(fold in FOLDS,"Q0 rejected before payload access")
    directory=root.resolve()/"restricted"/fold
    require(directory.is_dir() and not directory.is_symlink() and directory.stat().st_mode&0o077==0,"Private fold destination invalid")
    bind=read(directory/"G12_FOLD_BINDING.json")
    require(bind["status"]=="PASS_INPUT_READY" and bind["fold"]==fold and bind["preregistration_sha256"]==receipt["sha256"]
            and bind["original_fold_sha256"]==spec["upstream_folds"][fold],"Not a bound, ready fold")
    payload=directory/"prepared.npz"
    require(not payload.is_symlink() and payload.stat().st_mode&0o077==0 and sha_file(payload)==bind["processed_sha256"],
            "Fold private payload hash or permissions changed")
    with np.load(payload,allow_pickle=False) as f:
        a={k:f[k] for k in f.files}
    coverage=validate_arrays(a,fold,spec)
    require(bind["coverage"]==coverage and bind["normalizer_sha256"]==normalizer_hash(a)
            and bind["anchor_partition_sha256"]==split_hash(a) and all(bind["support_qa"].values()),
            "Fold diagnostics, support proof or normalizer fingerprint mismatch")
    return a,bind
