"""Audit already-produced G28 bytes without recomputing fitting or inference."""
import base64,csv,hashlib,json,shutil
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
import numpy as np

d=Path(__file__).resolve().parent
root=d.parent; s=root/"safe"; n=root/"native_results"; old=n/"safe"; p=root/"restricted"
def sha(path):
    with path.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def read(path):return json.loads(path.read_text())
def out(path,o):
    with path.open("x") as f:json.dump(o,f,indent=2,ensure_ascii=False,allow_nan=False);f.write("\n")
def rows(path):
    with path.open(newline="") as f:return list(csv.DictReader(f))
class Pictures(HTMLParser):
    def __init__(self):super().__init__();self.data=[]
    def handle_starttag(self,t,attrs):
        if t=="img":
            a=dict(attrs)
            assert a["src"].startswith("data:image/png;base64,")
            b=base64.b64decode(a["src"].split(",",1)[1],validate=True)
            assert b.startswith(b"\x89PNG\r\n\x1a\n")
            self.data.append(hashlib.sha256(b).hexdigest())

native=p/"native/SESSION.json"; m=read(native)
f=read(n/"COMPARISON_MANIFEST.json"); pre=read(s/"G28_PREPARED_MANIFEST.json"); lock=read(s/"EXECUTION_LOCK.json")
assert m["run_id"]==pre["run_id"]==f["run_id"]==root.name
assert sha(native)==f["session_sha256"]
assert m["checkpoint_sha256"]==pre["checkpoint_sha256"] and m["prepared_sha256"]==pre["prepared_sha256"]==f["prepared_sha256"]
assert m["state"]=="PASS_MPS_DENSE" and f["scope"]=="COMPLETE_SAME_CELL" and f["native_comparison"]
assert m["runtime"]["device"]=="mps" and m["new_forwards"]==f["mps_forwards"]==480 and m["optimizer_updates"]==0
assert m["centers"]==f["centers"]==28494 and f["heldout_safe_n"]==6360
assert f["current_sources"]==["S2_10B","AE_RAW64","GEO_Q1","VISIBLE_Q1"]
assert set(m["modes"])=={"geo","visible"}
assert (sha(s/"PROTOCOL.json")==pre["protocol_sha256"]) and all(sha(s/key)==digest for key,digest in lock["files"].items())
assert len(m["parity"])==14 and all(x["passed"] for x in m["parity"])
assert {x["test"] for x in m["parity"]}=={"archived_a","archived_b","archived_union","overlap_32","batch_128","batch_256","batch_512"}
assert all(sha(n/k)==v and sha(old/k)==v for k,v in f["csv_sha256"].items())
assert sha(old/"COMPARISON_MANIFEST.json")==sha(n/"COMPARISON_MANIFEST.json")
for fn in ("G28_VIEWER_PUBLIC.html","G28_REPORT_JA.html"):
    v=(old/fn).read_text()
    assert all(x not in v for x in ('"uid":','"coordinates":','"latent":','"raw_embedding":'))
loc=p/"native_maps"
private=[loc/x for x in ("PRIVATE_64D.npz","PRIVATE_PCA_MAPS.npz","PRIVATE_CENTERED_RGB.png","PRIVATE_CENTERED_PC1_TO_3.png",
                          "PRIVATE_SUPPORT.png","PRIVATE_CENTERED_RGB.svg","PRIVATE_CENTERED_PC1_TO_3.svg","PRIVATE_SUPPORT.svg",
                          "G28_VIEWER_PRIVATE.html")]
assert all(x.stat().st_mode&0o077==0 for x in private)
viz=Pictures()
viz.feed((loc/"G28_VIEWER_PRIVATE.html").read_text())
assert viz.data==[sha(loc/(x+".png")) for x in ("PRIVATE_SUPPORT","PRIVATE_CENTERED_RGB","PRIVATE_CENTERED_PC1_TO_3")]
offset=0
with np.load(loc/"PRIVATE_64D.npz",allow_pickle=False) as dense, np.load(loc/"PRIVATE_PCA_MAPS.npz",allow_pickle=False) as maps:
    uid=dense["uid"]
    assert len(uid)==len(np.unique(uid))==28494 and np.all(np.diff(uid)>0)
    assert str(dense["checkpoint_sha256"].item())==m["checkpoint_sha256"]
    assert np.array_equal(np.flatnonzero(dense["eligible"]),uid)
    assert len(m["completed_chunks"])==7
    for name,row in sorted(m["completed_chunks"].items()):
        artifact=p/"native"/name
        assert sha(artifact)==row["sha256"] and row["start"]==offset and row["stop"]-offset==row["n"]
        sl=slice(offset,row["stop"]);offset=row["stop"]
        with np.load(artifact,allow_pickle=False) as z:
            assert np.array_equal(z["uid"],uid[sl])
            for mode in ("geo","visible"):
                assert np.isfinite(z[mode]).all() and z[mode].shape==(row["n"],64)
                assert np.array_equal(z[mode],dense[mode][sl])
    assert offset==len(uid)
    hid=uid[dense["heldout_safe"].ravel()[uid]]
    assert len(hid)==f["heldout_safe_n"]
    for scope,ids in (("DENSE_COMMON",uid),("HELDOUT_SAFE",hid)):
        for label in f["current_sources"]:
            for method in ("CENTER","ZSCORE"):
                prefix=f"{scope}_{label}_{method}"
                assert np.array_equal(maps[prefix+"_uid"],ids)
                rgb=maps[prefix+"_rgb"];pc=maps[prefix+"_pc"]
                assert rgb.dtype==np.uint8 and rgb.shape==pc.shape==(len(ids),3)
                assert np.isfinite(pc).all() and np.max(np.abs(pc))<=1+1e-7
                expected=np.rint(127.5*(pc.astype(float)+1))
                assert np.max(np.abs(rgb.astype(float)-expected))<=1
                assert np.array_equal(dense["affine"],maps["affine"])
    check_maps={x.name:sha(x) for x in private}
    assert str(loc.parent.name)=="restricted"
pca=rows(n/"PCA_VARIANCE.csv"); sm=rows(n/"PCA_SUMMARY.csv")
assert len(sm)==40 and len(pca)==400
for v in sm:
    block=[q for q in pca if all(q[k]==v[k] for k in ("population","origin","policy"))]
    assert list(map(lambda x:int(x["pc"]),block))==list(range(1,11))
    sh=np.array([float(x["share"]) for x in block])
    co=np.array([float(x["cumulative"]) for x in block])
    assert np.all(sh>=0) and np.all(np.diff(co)>=0) and co[-1]<=1+1e-12
    np.testing.assert_allclose(np.cumsum(sh),co,atol=1e-12)
    assert abs(co[2]*100-float(v["pc3_cumulative_pct"]))<1e-10 and abs(100-float(v["pc3_cumulative_pct"])-float(v["residual_pc4plus_pct"]))<1e-10
dense_calls=sum(x["forward_calls"] for x in m["completed_chunks"].values())
assert dense_calls==446 and m["new_forwards"]-dense_calls==34
duration=(datetime.fromisoformat(m["end"])-datetime.fromisoformat(m["start"])).total_seconds()
check=dict(run_id=root.name,version="final_v1",cpu_preflight_rerun=False,c11_c12_reverification=False,
    training_updates_new=0,inference_calls_this_recovery=0,native_state=m["state"],comparison=f["scope"],
    centers=f["centers"],heldout_safe=f["heldout_safe_n"],mode_center_outputs=2*f["centers"],
    native_forwards=m["new_forwards"],dense_forwards=dense_calls,parity_forwards=34,native_session_wall_seconds=duration,
    native_session_sha256=sha(native),frozen_comparison_sha256=sha(n/"COMPARISON_MANIFEST.json"),verified_at=datetime.now().astimezone().isoformat(),
    parity_passes=len(m["parity"]),max_abs_diff=max(x["max_abs_diff"] for x in m["parity"]),
    max_cosine_distance=max(x["max_cosine_distance"] for x in m["parity"]),
    private_output_sha256=check_maps,checked_pca_rows=len(pca),landscape_accuracy="NOT_TESTED",formal_adoption="HOLD",browser="GUI_NOT_VERIFIED")
out(d/"G28_FINAL_RUN_MANIFEST.json",check)
out(loc/"G28_FINAL_SHA256_PRIVATE.json",check_maps)
for name in f["csv_sha256"]:shutil.copyfile(n/name,d/name)
for name in ("COMPARISON_MANIFEST.json",):shutil.copyfile(n/name,d/name)
for name in ("G28_VIEWER_PUBLIC.html","MODULE_CONTRACT.json","FIG01_SUPPORT.png","FIG01_SUPPORT.svg",
             "FIG02_VARIANCE.png","FIG02_VARIANCE.svg","FIG03_FOLD_TAGS.png","FIG03_FOLD_TAGS.svg"):
    shutil.copyfile(old/name,d/name)
for name in ("PROTOCOL.json","EXECUTION_LOCK.json","G28_PREPARED_MANIFEST.json","g28_native.py","g28_compare.py","g28_report.py",
             "run_g28_native.sh","g28_prepare.py","g16d_pinned.py","test_viewer.js","SUPPORT_COUNTS.csv","COARSE_SUPPORT.csv"):
    shutil.copyfile(s/name,d/name)
shutil.copyfile(native,d/"G28_NATIVE_SESSION.json")
print("PASS: 7 native chunks; 14 parity gates; 40 summaries; 400 frozen PCA rows; 3 private images")
