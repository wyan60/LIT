"""G18-2 frozen Q3 inference entry points. CPU preparation never imports Torch."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import sys
import time

import numpy as np

from g18_2_design import coords, need, now, read, sha, write

PIN_G16D="88d1f9d22036ee27d6356303ada8c09589287137"


def git_blob(p):
    data=p.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()


def module(p,name):
    loader=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(loader)
    loader.loader.exec_module(m)
    return m


def verify_common(root):
    s=root/"safe";p=root/"restricted"
    plan=read(s/"PRE_REGISTRATION.json");sel=read(p/"TILE_SELECTION.json")
    design=read(p/"G18_2_READY_FOR_INPUT.json")
    lock=read(s/"G18_2_SELECTION_LOCK.json")
    need(sha(s/"PRE_REGISTRATION.json")==sel["protocol_sha256"]==lock["protocol_sha256"]
         and sha(p/"TILE_SELECTION.json")==lock["selection_sha256"]==design["manifest"]["selection_sha256"]
         and sha(s/"g18_2_design.py")==lock["script_sha256"]
         and design["manifest"]["design_status"]=="PASS_DESIGN_READY_FOR_NATIVE","Locked design mismatch or ineligible")
    ws=root.parent.parent
    g12=ws/"LIT_Phase5_G12_Runs"/plan["model"]["g12_run"]
    q3=g12/"restricted/Q3"
    g7=ws/"LIT_Phase5_G7_Runs/G7_20270101_233230_51608616/restricted"
    ck=q3/"native_v1"/(plan["model"]["arm"]+".pt")
    need(sha(ck)==design["manifest"]["checkpoint_sha256"],"Q3 checkpoint changed after selection")
    for n,v in plan["references"]["g12_archive_code_sha256"].items():
        need(sha(g12/"safe"/n)==v,"G12 code or frozen configuration changed")
    sys.path.insert(0,str(g12/"safe"))
    import g12_common as common
    import train_g12 as training
    return plan,sel,design,lock,ws,g12,q3,g7,ck,common,training


def prepare(root):
    start=time.perf_counter()
    plan,sel,design,lock,ws,g12,q3,g7,ck,common,training=verify_common(root)
    original=common.legacy(g12,"prepare_g10")
    path=Path.home()/"Downloads/g16d_native_tile.py"
    need(path.is_file() and git_blob(path)==PIN_G16D,"Exact archived G16D assembler needed")
    g16d=module(path,"g18_2_original_g16d")
    source_metadata=read(g7/"G7_RESTRICTED_OUTPUT_MANIFEST.json")["artifacts"]
    for n,h in design["source_pins"].items():
        f=g7/n
        need(f.is_file() and not f.is_symlink() and f.stat().st_size==source_metadata[n]["bytes"]
             and source_metadata[n]["sha256"]==h,"G7 selected source binding changed: "+n)
    # Verify actual byte identity of the nine selected immutable prepared inputs before use.
    for n,h in design["source_pins"].items():
        need(sha(g7/n)==h,"G7 prepared derivative bytes mismatch: "+n)
    prepared=q3/"prepared.npz"
    need(sha(prepared)==design["manifest"]["q3_prepared_sha256"],"Q3 prepared data changed")
    with np.load(prepared,allow_pickle=False) as data:
        norm={k:data[k] for k in ("ymean","yscale","tmean","tscale","types")}
    need(common.normalizer_hash(norm)==design["manifest"]["q3_normalizer_sha256"],"Q3 normalizer bytes mismatch")
    with np.load(g7/(original.TERRAIN+".npz"),allow_pickle=False) as a:
        terrain,grid=a["values"],a["transform"]
    with np.load(g7/(original.S2+".npz"),allow_pickle=False) as a:
        spectral,sgrid=a["values"],a["transform"]
    need(np.array_equal(grid,sgrid) and np.array_equal(grid,sel["affine_gdal"]),"Canonical grid mismatch")
    ctx=dict(terrain=terrain,spec=spectral,grid=grid,g7=g7,norm=norm,
             original=original,foldmask=common.geometric_masks("Q3"))
    all_x=[];all_source=[];all_geo=[];field_counts=[]
    for i,(w,valid) in enumerate(zip(sel["tile_upper_left_rc"],design["comparable_blocks"]),1):
        # Fixed chosen blocks only. No post-support window replacement.
        if not valid:continue
        rows=coords(w)
        x,use=g16d.assemble(ctx,rows)
        m=training.slot_mask(use,2,np.ones(len(rows),dtype=np.int64))
        need(x.shape==(64,13,36) and m.shape==(64,13) and x.dtype==np.float32
             and m[:,0].all() and not m[:,1:5].any() and not m[:,11:].any()
             and np.array_equal(m[:,5:11],use[:,5:11]),"GEO mask or shape does not match frozen recipe")
        all_x.append(x);all_source.append(use);all_geo.append(m)
        field_counts.append(dict(block=f"B{i}",centers=64,terrain=int(m[:,0].sum()),s2_visible=int(m[:,1:5].sum()),
                                 building=int(m[:,5:8].any(1).sum()),fude=int(m[:,8:11].any(1).sum()),text=int(m[:,11:].sum())))
    dest=root/"restricted/G18_2_PRIVATE_GEO_INPUT.npz"
    with dest.open("xb") as f:
        np.savez_compressed(f,x=np.stack(all_x),source_mask=np.stack(all_source),geo_mask=np.stack(all_geo),
                            types=norm["types"],blocks=np.array([r["block"] for r in field_counts]))
    write(root/"safe/G18_2_INPUT_QA.json",dict(state="MODEL_INPUT_PASS",created=now(),seconds=round(time.perf_counter()-start,6),
           fold="Q3",shape=list(np.shape(all_x)),q3_normalizer_sha256=design["manifest"]["q3_normalizer_sha256"],
           checkpoint_sha256=design["manifest"]["checkpoint_sha256"],input_sha256=sha(dest),
           g16d_code_git_blob=PIN_G16D,selection_sha256=lock["selection_sha256"],blocks=field_counts,
           zero_inference_calls=0,active_text_slots=0))
    print("MODEL_INPUT_PASS",len(all_x),"blocks",len(all_x)*64,"centers")


def native(root):
    t=time.perf_counter();start=now()
    need(not os.environ.get("CODEX_SANDBOX"),"WAITING_FOR_NATIVE_TERMINAL_EXECUTION")
    need(os.environ.get("PYTORCH_ENABLE_MPS_FALLBACK","0")=="0","Unverified MPS CPU fallback forbidden")
    plan,sel,design,lock,ws,g12,q3,g7,ck,common,training=verify_common(root)
    s=root/"safe";private=root/"restricted"
    executable=read(s/"G18_2_EXECUTION_LOCK.json")
    for name,fp in executable["sha256"].items():
        need(sha(s/name)==fp,"Execution/analysis lock changed: "+name)
    input_report=read(s/"G18_2_INPUT_QA.json")
    prepared=private/"G18_2_PRIVATE_GEO_INPUT.npz"
    need(input_report["state"]=="MODEL_INPUT_PASS" and input_report["selection_sha256"]==lock["selection_sha256"]
         and sha(prepared)==input_report["input_sha256"],"Prepared G18-2 input changed")
    import torch
    need(torch.__version__==plan["model"]["torch"] and platform.machine()=="arm64" and torch.backends.mps.is_available(),
         "Original Mac MPS backend required")
    dir=private/"native_q3"
    dir.mkdir(mode=0o700,exist_ok=False)
    pack=torch.load(ck,map_location="cpu",weights_only=True)
    q12=read(q3/"native_v1/MANIFEST.json")
    need(pack["fold"]=="Q3" and pack["group_count"]==2 and pack["architecture"]=="64D/2layers/4heads"
         and pack["preregistration_sha256"]==q12["preregistration_sha256"],"Q3 model envelope mismatch")
    enc=common.legacy(g12,"model_g11")
    torch.manual_seed(42)
    net=enc.Encoder()
    net.load_state_dict(pack["model_state"],strict=True)
    net.requires_grad_(False).to("mps").eval()
    with np.load(prepared,allow_pickle=False) as v:
        x=v["x"]; masks=v["geo_mask"]; types=v["types"]; blocks=v["blocks"]
    tensors=torch.tensor(types.tolist(),dtype=torch.long,device="mps")
    vectors=[]; calls=0
    with torch.inference_mode():
        for bx,bm in zip(x,masks):
            row=[]
            for k in range(0,len(bx),16):
                use=bm[k:k+16]
                inp=torch.tensor(np.where(use[...,None],bx[k:k+16],0).tolist(),dtype=torch.float32,device="mps")
                mask=torch.tensor(use.tolist(),dtype=torch.bool,device="mps")
                _,out=net(inp,tensors,mask)
                need(out.device.type=="mps","MPS output required")
                row.extend(out.detach().cpu().tolist());calls+=1
            vectors.append(np.asarray(row,dtype=np.float32))
    torch.mps.synchronize()
    result=np.stack(vectors)
    need(result.shape==(len(blocks),64,64) and np.isfinite(result).all(),"Native output shape/data failure")
    path=dir/"GEO_PRIVATE_EMBEDDINGS.npz"
    with path.open("xb") as f:
        np.savez_compressed(f,blocks=blocks,geo=result)
    write(dir/"NATIVE_INFERENCE_RESULT.json",dict(status="MPS_GEO_PASS",start=start,end=now(),
         seconds=round(time.perf_counter()-t,6),device="mps",torch=torch.__version__,fold="Q3",
         arm=plan["model"]["arm"],blocks=len(blocks),centers=len(blocks)*64,optimizer_updates=0,
         inference_calls=calls,selection_sha256=lock["selection_sha256"],input_sha256=input_report["input_sha256"],
         output_sha256=sha(path),checkpoint_sha256=design["manifest"]["checkpoint_sha256"],
         read_no_historical_latent=True,context="TARGET_HIDDEN_GEO_CONTEXT"))
    print("MPS_GEO_PASS",len(blocks),"blocks",calls,"forward calls")


if __name__=="__main__":
    os.umask(0o077)
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path);p.add_argument("stage",choices=["prepare","native"])
    a=p.parse_args()
    {"prepare":prepare,"native":native}[a.stage](a.root.resolve())
