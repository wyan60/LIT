"""Bind historical crashes to the installed image and inspect a targeted local cache."""
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time
import zipfile

run=Path(sys.argv[1])
safe,private=run/"safe",run/"restricted"
home=Path.home()
lib=home/"miniforge3/envs/lit_p5_mps/lib/python3.11/site-packages/torch/lib/libtorch_cpu.dylib"
start=datetime.now().astimezone().isoformat(timespec="milliseconds")
clock=time.monotonic()
commands=[]
def cmd(name, args):
    args=[str(x) for x in args]
    commands.append({"id":name,"argv":[x.replace(str(home),"<HOME>") for x in args],"timeout_seconds":10})
    try:
        r=subprocess.run(args,capture_output=True,text=True,errors="replace",timeout=10)
        (private/(name+".log")).write_text(r.stdout+r.stderr)
        return r.stdout,r.returncode
    except subprocess.TimeoutExpired:
        return "",124

out,code=cmd("dwarfdump_uuid",["/usr/bin/dwarfdump","--uuid",lib])
uuid=out.split()[1].lower() if code==0 and out.startswith("UUID: ") else None
symbol="__ZN13Xbyak_aarch644util10CpuInfoMac8setHwCapEv"
dis,dc=cmd("targeted_native_symbols",["/usr/bin/xcrun","llvm-objdump","--macho","--dis-symname",symbol,lib])
crashes=[]
for p in sorted((home/"Library/Logs/DiagnosticReports").glob("python3.11-2027-01-01-233*.ips")):
    with p.open() as f:
        header=json.loads(f.readline())
        record=json.load(f)
    frames=record["threads"][record["faultingThread"]]["frames"]
    selected=[]
    for index,frame in enumerate(frames):
        image=record["usedImages"][frame["imageIndex"]]
        name=frame.get("symbol","")
        if image.get("name")=="libtorch_cpu.dylib" and uuid==image.get("uuid","").lower() and any(key in name for key in ("Xbyak","dnnl","jit_sve")):
            selected.append({"stack_index":index,"symbol":name,"symbol_offset":frame.get("symbolLocation")})
    if selected:
        crashes.append({"id":f"G7-IPS-{len(crashes)+1}","timestamp":header.get("timestamp"),"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
                        "cpu_arch":record.get("cpuType"),"translated":record.get("translated"),"signal":record["exception"]["signal"],
                        "installed_image_uuid_match":True,"frames":selected})
cache=home/"Library/Caches/pip/http-v2"
candidates=[]
examined=0
for p in cache.rglob("*.body"):
    if p.stat().st_size < 20_000_000:
        continue
    examined+=1
    if not zipfile.is_zipfile(p):
        continue
    with zipfile.ZipFile(p) as z:
        for n in z.namelist():
            if re.fullmatch(r"torch-[^/]+\.dist-info/WHEEL",n):
                tags=[x.removeprefix("Tag: ") for x in z.read(n).decode().splitlines() if x.startswith("Tag: ")]
                candidates.append({"wheel_metadata":n,"tags":tags,"bytes":p.stat().st_size})
assessment={"g7_crash_stacks":crashes,
            "trace_scope":"Stack matches current libtorch_cpu by UUID, including CpuInfoMac::setHwCap and the oneDNN static initializer.",
            "objdump_exit_code":dc,"objdump_has_sysctlbyname":"sysctlbyname" in dis,
            "sysctl_observation":"Codex process denied access to several CPU capabilities/cache sysctls, as separately reported in SYSCTL_PROBES.csv. Matching stack and access results localize the failing path; the exact production trigger is not established.",
            "cache_scope":"pip HTTP cached objects >=20MB; only PyTorch wheel tags and archive names read",
            "cache_objects_examined":examined,"torch_wheel_candidates":candidates,
            "commands":commands,"start_jst":start,"seconds":round(time.monotonic()-clock,4)}
(safe/"G8_NATIVE_DIAGNOSTIC.json").write_text(json.dumps(assessment,indent=2)+"\n")
assert len(crashes)==3
