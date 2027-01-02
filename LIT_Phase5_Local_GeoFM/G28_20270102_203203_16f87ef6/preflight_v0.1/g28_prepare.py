"""Freeze source binding and generate the dense G28 inputs without a model call."""
import csv, hashlib, importlib.util, json, os, time
from datetime import datetime
from pathlib import Path
import numpy as np

RUN=Path(__file__).resolve().parents[1]
S=RUN/"safe"; P=RUN/"restricted"; W=RUN.parent.parent
EXPECTED_AE="9553286dc56347c11854bba1b484ac455f7435b3d8e5814d735e956d5bc5880c"
AE=Path.home()/"LIT_Environment_Backup/ENV-07b2_20261217_200000_22AxLl/C11_AE2017_Raw64_10m.tif"
REFERENCE=next((W/"LIT_Phase4/G5_v1_acceptance").glob("**/C11_2017_AE_original.tif"))
G16ARCH=W/"LIT_Phase5_G16_Runs/G16D_ARCHIVE_20270102_145911_8c6fac52/safe/G16D_ARCHIVE_MANIFEST.json"
def require(v,m):
    if not v:raise ValueError(m)
def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def gitblob(p):
    b=p.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,o):
    with p.open("x") as f:json.dump(o,f,indent=2,allow_nan=False);f.write("\n")
def stamp():return datetime.now().astimezone().isoformat()
def csvwrite(p,rows):
    with p.open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def save(p,**data):
    with p.open("xb") as f:np.savez_compressed(f,**data)
def importg16():
    require(gitblob(S/"g16d_pinned.py")=="88d1f9d22036ee27d6356303ada8c09589287137","G16D assembler version")
    spec=importlib.util.spec_from_file_location("g28_g16",S/"g16d_pinned.py")
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def erode(m,r):
    from scipy.ndimage import minimum_filter
    return minimum_filter(m,size=r*2+1,mode="constant",cval=0).astype(bool)

def run():
    from scipy.ndimage import maximum_filter
    from pyproj import Transformer
    import rasterio
    os.umask(0o077); start=stamp(); tic=time.perf_counter()
    mod=importg16();ctx=mod.setup(RUN)
    orig=ctx["original"]; gm=ctx["train_g12"]
    prot=sha(S/"PROTOCOL.json")
    q12=ctx["g12"]/"restricted/Q1"
    baseline=read(q12/"native_v1/MANIFEST.json")
    binding=read(q12/"G12_FOLD_BINDING.json")
    require(baseline["arms"]["TWO_GROUP_SIMULTANEOUS"]["checkpoint_sha256"]==ctx["checkpoint_sha256"],"Q1 checkpoint identity")
    require(baseline["normalizer_sha256"]==binding["normalizer_sha256"],"Q1 normalizer identity")
    maskpath=ctx["c"]/"restricted/G16D_derived_product_tile_v01"
    old=read(G16ARCH); require(old["technical_status"]=="TILE_OVERLAP_PASS","G16D archive gate")
    pins={str(ctx["g7"]/n):v for n,v in ctx["g7_hashes"].items()}
    for n,v in old["source_private_hashes"].items():
        p=maskpath/n;require(sha(p)==v,"archived G16D bytes");pins[str(p)]=v
    for f in (q12/"prepared.npz",q12/"G12_FOLD_BINDING.json",q12/"native_v1/MANIFEST.json",ctx["checkpoint"],ctx["c"]/"restricted/TILE_SELECTION.json",
              ctx["g12"]/"safe/g12_common.py",ctx["g12"]/"safe/train_g12.py",Path(orig.__file__),
              W/"LIT_Phase5_G11_Runs/G11_20270102_111318_41519833/safe/model_g11.py",G16ARCH,REFERENCE):
        pins[str(f)]=sha(f)
    require(AE.stat().st_size==33299456 and sha(AE)==EXPECTED_AE,"Registered AE Raw64 identity")
    pins[str(AE)]=EXPECTED_AE
    # This lock stays in the closed data store because it lists private locators.
    write(P/"SOURCE_LOCK.json",dict(protocol_sha256=prot,run_id=RUN.name,selected_source_hashes=pins))
    affine=ctx["grid"]
    rr,cc=np.indices((402,431))
    lon,lat=Transformer.from_crs(32654,4326,always_xy=True).transform(
        affine[0]+(cc+.5)*affine[1],affine[3]+(rr+.5)*affine[5])
    bbox=read(P/"ROI_CONTRACT.json")
    roi=(lon>=bbox["west"])&(lon<=bbox["east"])&(lat>=bbox["south"])&(lat<=bbox["north"])
    def aligned(ds):
        return ds.shape==(402,431) and ds.crs.to_epsg()==32654 and np.array_equal(ds.transform.to_gdal(),affine)
    with rasterio.open(REFERENCE) as ds:
        require(aligned(ds) and ds.count==3 and ds.descriptions==("Major5","Small10","Fine15"),"unaligned footprint record")
        require(np.array_equal(roi,ds.read_masks(1)>0),"C11 coordinate footprint differs from historical support")
    require(int(roi.sum())==167245,"recorded ROI support mismatch")
    with rasterio.open(AE) as ds:
        require(aligned(ds) and ds.count==64 and all(d=="float32" for d in ds.dtypes) and
                tuple(ds.descriptions)==tuple(f"A{i:02}" for i in range(64)),"C11 AE grid or bands")
        ae=ds.read()
        ae_valid=(ds.read_masks()>0).all(axis=0)&np.isfinite(ae).all(0)
    require(int(ae_valid.sum())==168021 and ae_valid[roi].all(),"AE native coverage")
    with np.load(ctx["g7"]/"C11_Spectral2017_Final10m.npz",allow_pickle=False) as f:
        spectral=f["values"].astype(np.float32); sm=f["valid"].all(0)&np.isfinite(spectral).all(0)
    tv=np.isfinite(ctx["terrain"]).all(0)
    with np.load(ctx["g7"]/"terrain_folds.npz",allow_pickle=False) as f:
        folds=f["splits"][1]
    tr,held=ctx["foldmask"]
    require(np.array_equal(folds[0],tr&tv) and np.array_equal(folds[1],held&tv)
            and np.array_equal(folds[2],(~tr&~held)&tv),"Q1 masks changed")
    terra=erode(roi&tv,56)
    sm_source=erode(roi,4)&sm
    spectral_keep=sm_source.copy()
    for dr,dc in orig.OFFSETS:
        spectral_keep &= np.roll(sm_source.astype(bool),shift=(-int(dr),-int(dc)),axis=(0,1))
    eligible=terra&spectral_keep
    hold_safe=eligible&erode(folds[1]&roi,56)
    support_train=maximum_filter(tr,size=113,mode="constant",cval=0)
    require(not (hold_safe & support_train).any(),"Q1 heldout-safe terrain crossing train")
    # Object slots use the frozen geometry-within-support contract with either the entire
    # descriptive ROI or the authentic Q1 heldout geometry (for heldout-safe cells).
    xy=np.argwhere(eligible); uid=(xy[:,0]*431+xy[:,1]).astype(np.int32)
    safe=hold_safe[tuple(xy.T)]
    data=np.zeros((len(xy),13,36),np.float32);use=np.zeros((len(xy),13),bool)
    for subset,regions in ((safe,ctx["foldmask"]),(~safe,[roi,np.zeros_like(roi)])):
        if subset.any():data[subset],use[subset]=mod.assemble({**ctx,"foldmask":regions},xy[subset])
    geo=gm.slot_mask(use,2,np.ones(len(xy),dtype=int))
    require(not geo[:,1:5].any() and not geo[:,11:].any() and geo[:,0].all(),"GEO leakage")
    cells=ctx["tiles"];lookup={tuple(o):i for i,o in enumerate(xy)}
    ids=[]
    with np.load(maskpath/"PRIVATE_INPUT_TILES.npz",allow_pickle=False) as stored:
        for n,k in zip(("a","b","union"),cells):
            require(all(tuple(row) in lookup for row in k),"Archived QA tile outside G28 support")
            ix=np.asarray([lookup[tuple(row)] for row in k]);ids.append(ix)
            require(safe[ix].all() and np.array_equal(stored[n+"_x"],data[ix]) and
                    np.array_equal(stored[n+"_mask"],use[ix]),"G28 archived tile CPU parity")
    q1pos=np.where(tr,1,np.where(held,2,3))
    with np.load(q12/"prepared.npz",allow_pickle=False) as a:
        training=a["xy"][~a["phase"]]
        require(len(training)==342,"Q1 training count")
        actual_ids=training[:,0]*431+training[:,1]
    arr=dict(x=data,use=use,geo=geo,uid=uid,types=ctx["norm"]["types"],grid_transform=affine,
        shape=np.array(roi.shape),roi=roi,eligible=eligible,heldout_safe=hold_safe,fold_tag=q1pos.astype(np.uint8),
        train_overlap=support_train,train_anchor=np.isin(np.arange(402*431).reshape(402,431),actual_ids),
        s2=spectral[:,xy[:,0],xy[:,1]].T,ae=ae[:,xy[:,0],xy[:,1]].T,ae_valid=ae_valid[tuple(xy.T)],
        parity_A=ids[0],parity_B=ids[1],parity_union=ids[2])
    save(P/"PREPARED.npz",**arr)
    counts=[dict(scope="NOMINAL_ROI",n=int(roi.sum())),dict(scope="TERRAIN_HALO_PASS",n=int(terra.sum())),
        dict(scope="S2_SUPPORT_PASS_WITHIN_TERRAIN",n=len(xy)),dict(scope="EXCLUDED",n=int(roi.sum())-len(xy)),
        dict(scope="HELDOUT_SAFE",n=int(safe.sum())),dict(scope="TRAIN_CONTEXT_NONINDEPENDENT",n=int(support_train[tuple(xy.T)].sum())),
        dict(scope="TRAIN_ANCHOR_CENTERS",n=int(np.isin(uid,actual_ids).sum())),dict(scope="COMMON_CANDIDATE_S2_AE",n=int(ae_valid[tuple(xy.T)].sum())),
        dict(scope="H27_LINKED",n=int(use[:,5:8].any(1).sum())),dict(scope="FUDE_LINKED",n=int(use[:,8:11].any(1).sum()))]
    for k,n in enumerate(("Q1_TRAIN","Q1_HELDOUT","Q1_PURGE"),1):
        counts.append(dict(scope=n,n=int((q1pos[tuple(xy.T)]==k).sum())))
    csvwrite(S/"SUPPORT_COUNTS.csv",counts)
    block=[]
    for j in range(4):
        for k in range(4):
            view=(slice(j*101,min(j*101+101,402)),slice(int(k*431/4),int((k+1)*431/4)))
            block.append(dict(block_group=f"B{j+1}{k+1}",roi=int(roi[view].sum()),eligible=int(eligible[view].sum()),heldout_safe=int(hold_safe[view].sum())))
    csvwrite(S/"COARSE_SUPPORT.csv",block)
    with np.load(maskpath/"PRIVATE_TILE_EMBEDDINGS.npz",allow_pickle=False) as f:
        save(P/"PARITY_REFERENCE.npz",**{key:f[key] for key in f.files if key.endswith(("GEO_CONTEXT","VISIBLE_NEIGHBOR"))})
    write(S/"G28_PREPARED_MANIFEST.json",dict(run_id=RUN.name,stage="G28-0",state="CPU_PREFLIGHT_PASS_NATIVE_PARITY_REQUIRED",
          start=start,end=stamp(),wall_seconds=time.perf_counter()-tic,prepared_sha256=sha(P/"PREPARED.npz"),
          source_lock_sha256=sha(P/"SOURCE_LOCK.json"),protocol_sha256=prot,checkpoint_sha256=ctx["checkpoint_sha256"],
          normalizer_sha256=baseline["normalizer_sha256"],training_anchors=342,preflight_forward_calls=0,
          optimizer_updates=0,parity_reference_sha256=sha(P/"PARITY_REFERENCE.npz"),input_parity_centers=96,input_overlap_centers=32,
          ae_sha256=EXPECTED_AE,ae_native_valid=int(ae_valid.sum()),candidate_common_cells=len(xy),
          estimated_fwd_calls_per_context_128=int(np.ceil(len(xy)/128)),
          estimated_fp32_bytes_per_output_mode=len(xy)*64*4,landscape_accuracy="NOT_TESTED"))
if __name__=="__main__":run()
