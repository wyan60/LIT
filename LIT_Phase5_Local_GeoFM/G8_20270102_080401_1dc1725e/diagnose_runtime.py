"""Read-only Mac environment diagnostics. One inherited and one clean primary import."""
import csv
from datetime import datetime
import errno
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import re
import resource
import subprocess
import sys
import time

HOME = Path.home()
RUN = Path(sys.argv[1]).resolve()
SAFE = RUN / "safe"
PRIVATE = RUN / "restricted"
G7 = HOME / "LIT/LIT_Phase5_G7_Runs/G7_20270101_233230_51608616"
ENVS = {"lit_p5_mps": HOME/"miniforge3/envs/lit_p5_mps", "lit":HOME/"miniforge3/envs/lit",
        "anaconda":Path("/opt/anaconda3")}
PACKAGES = {"pytorch", "torch", "pytorch-cpu", "libtorch", "torchvision", "torchaudio", "onednn", "mkl",
            "llvm-openmp", "_openmp_mutex", "libomp", "numpy", "python", "libcxx"}
ROWS = []
COMMANDS = []
START = datetime.now().astimezone().isoformat(timespec="seconds")
resource.setrlimit(resource.RLIMIT_CORE,(0,0))


def safe_path(value):
    return str(value).replace(str(RUN),"<RUN>").replace(str(HOME),"<HOME>")


def js(name,value):
    (SAFE/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n")


def csv_out(name, rows):
    with (SAFE/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def run(label, argv, environment=None, timeout=12):
    argv = [str(v) for v in argv]
    now = datetime.now().astimezone().isoformat(timespec="milliseconds")
    clock = time.monotonic()
    try:
        p = subprocess.run(argv, env=environment, text=True, errors="replace", capture_output=True, timeout=timeout)
        stdout, stderr, code = p.stdout, p.stderr, p.returncode
    except subprocess.TimeoutExpired as e:
        stdout, stderr, code = "", f"Timed out after {e.timeout} seconds", 124
    elapsed = round(time.monotonic()-clock,4)
    ROWS.append(dict(check=label, start_jst=now, seconds=elapsed, exit_code=code))
    COMMANDS.append(dict(check=label, argv=argv, environment_mode="child-local" if environment is not None else "inherited", timeout_seconds=timeout))
    (PRIVATE/(label+".log")).write_text(stdout+stderr)
    return stdout, stderr, code


def json_lines(output):
    return [json.loads(l) for l in output.splitlines() if l.startswith("{")]


META = """
import importlib.metadata as m
import importlib.util,json,platform,sys
p=importlib.util.find_spec("torch")
d={}
for x in ("torch","numpy","scipy","pyarrow","rasterio","shapely"):
 try: d[x]=m.version(x)
 except m.PackageNotFoundError: pass
print(json.dumps(dict(python=sys.version.split()[0],process_arch=platform.machine(),torch_path=p.origin if p else None,versions=d)))
"""
PROBE = """
import json
import torch
print(json.dumps(dict(step="import",torch=torch.__version__)),flush=True)
try:
 built,available=torch.backends.mps.is_built(),torch.backends.mps.is_available()
 print(json.dumps(dict(step="mps_query",built=built,available=available)),flush=True)
except Exception as e:
 print(json.dumps(dict(step="mps_query",error=type(e).__name__)),flush=True)
 available=False
torch.set_num_threads(1)
for device in (["cpu","mps"] if available else ["cpu"]):
 try:
  x=torch.tensor([1.,2.,3.,4.],device=device,requires_grad=True)
  loss=(x*x+2*x).sum()
  loss.backward()
  if device=="mps": torch.mps.synchronize()
  assert loss.cpu().item()==50.0 and x.grad.cpu().tolist()==[4.,6.,8.,10.]
  print(json.dumps(dict(step=device,forward_backward="PASS",loss=loss.cpu().item(),grad=x.grad.cpu().tolist())),flush=True)
 except Exception as e:
  print(json.dumps(dict(step=device,forward_backward="FAIL",error=type(e).__name__)),flush=True)
"""
# 30 + 2 * 10 = 50.
normal = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",PYTHONUNBUFFERED="1")
prefixes = ("DYLD_", "OMP_", "MKL_", "KMP_", "DNNL_", "ONEDNN_", "PYTORCH_", "CONDA_PREFIX", "OPENBLAS_")
variable_names = sorted(k for k in os.environ if k.startswith(prefixes) or k in {"PYTHONPATH","PYTHONHOME","VIRTUAL_ENV"})
clean = {k:v for k,v in normal.items() if k not in variable_names}
clean["PATH"] = "/usr/bin:/bin:/usr/sbin:/sbin"
clean["OMP_NUM_THREADS"] = "1"

out,err,code=run("hardware",["/usr/sbin/system_profiler","SPHardwareDataType","-json"],timeout=12)
data=json.loads(out).get("SPHardwareDataType",[{}])[0] if code==0 else {}
hw={k:data[k] for k in ("chip_type","machine_model","number_processors","physical_memory") if k in data}
hw.update(os=platform.mac_ver()[0],agent_process=platform.machine(),shell=Path(os.environ.get("SHELL","unknown")).name,
          injected_env_names_only=variable_names)
out,err,code=run("os_build",["/usr/bin/sw_vers"])
hw["os_build"]=next((l.split()[-1] for l in out.splitlines() if l.startswith("BuildVersion")),None)

sysctl = []
for i,key in enumerate(["hw.optional.arm64","hw.optional.neon","hw.optional.arm.FEAT_SVE","hw.optional.arm.FEAT_SME",
                        "hw.l1dcachesize","hw.l2cachesize","hw.nperflevels","hw.perflevel0.logicalcpu","machdep.cpu.brand_string"]):
    out,err,code = run(f"sysctl_{i+1:02d}", ["/usr/sbin/sysctl","-n",key])
    result="PASS" if not code else "ACCESS_DENIED" if "Operation not permitted" in err else "NOT_AVAILABLE"
    sysctl.append(dict(key=key,result=result,stdout=out.strip() if not code else "",exit_code=code))
csv_out("SYSCTL_PROBES.csv",sysctl)

frames, log_meta = [], []
for path in sorted((HOME/"Library/Logs/DiagnosticReports").glob("python3.11-2027-01-01-233*.ips")):
    with path.open() as f:
        header=json.loads(f.readline())
        d=json.load(f)
    if not d.get("procPath","").startswith(str(ENVS["lit_p5_mps"])) or d.get("faultingThread") is None:
        continue
    found=[]
    for index,frame in enumerate(d["threads"][d["faultingThread"]]["frames"]):
        sym=frame.get("symbol","")
        lib=d["usedImages"][frame["imageIndex"]].get("name","")
        if lib=="libtorch_cpu.dylib" and any(w in sym for w in ("Xbyak","dnnl","jit_sve")):
            found.append(dict(stack_index=index,symbol=sym,library=lib))
    if found:
        frames.append(dict(evidence_id=f"G7-IPS-{len(frames)+1}",occurred_local=header.get("timestamp"),
                           arch=d.get("cpuType"),translated=d.get("translated"),exception=d["exception"]["signal"],
                           model_code=d.get("modelCode"),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),frames=found))
for name in ("G7-3.log","G7-4.log","torch_alternative.log"):
    path=G7/"qa"/name
    if path.is_file():
        data=path.read_bytes()
        log_meta.append(dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),numpy_abi_warning=b"_ARRAY_API" in data))
js("G7_RUNTIME_EVIDENCE.json",dict(ips=frames, prior_local_logs=log_meta,
                                  full_crash_logs="Read-only system reports; selected symbols only in archive."))

_, err, system_code = run("unified_trace",["/usr/bin/log","show","--style","compact",
    "--start","2027-01-01 23:34:45","--end","2027-01-01 23:36:05",
    "--predicate",'process == "python3.11" AND (eventMessage CONTAINS[c] "Xbyak" OR eventMessage CONTAINS[c] "abort")'],timeout=8)
hw["unified_logging_exit_code"]=system_code
js("G8_HOST.json",hw)

by_env, arch_compare, libraries = {}, [], {}
for name, prefix in ENVS.items():
    python = prefix/"bin/python"
    if not python.is_file():
        python=prefix/"bin/python3"
    out,_,code=run(name+"_meta",[python,"-I","-B","-c",META],clean)
    data=json_lines(out)[0] if not code else {}
    source = data.get("torch_path")
    if source:
        data["torch_path"]=safe_path(source)
    out,_,_=run(name+"_architecture",["/usr/bin/file","-bL",python])
    data["binary_arch"]=out.strip()
    conda= HOME/"miniforge3/bin/conda" if name!="anaconda" else prefix/"bin/conda"
    out,_,code=run(name+"_conda_list",[conda,"--no-plugins","list","-p",prefix,"--json"],dict(clean,CONDA_OFFLINE="true"),timeout=12)
    data["conda_list_exit"]=code
    selected=[]
    if code==0:
        for row in json.loads(out):
            if row["name"].lower() in PACKAGES:
                selected.append({k:row.get(k) for k in ("name","version","build_string","platform","base_url") if k!="base_url"})
    data["selected_conda_packages"]=selected
    by_env[name]=data
    if source:
        lib_path=Path(source).parent/"lib/libtorch_cpu.dylib"
        o,_,c=run(name+"_torch_lib_arch",["/usr/bin/file","-bL",lib_path])
        deps,_,dc=run(name+"_torch_links",["/usr/bin/otool","-L",lib_path],timeout=10)
        libraries[name]={"file":o.strip(),"file_exit":c,"otool_exit":dc,
                         "dependencies":[safe_path(l.strip().split(" (",1)[0]) for l in deps.splitlines()[1:]],
                         "mtime_jst":datetime.fromtimestamp(lib_path.stat().st_mtime).astimezone().isoformat(timespec="seconds") if lib_path.exists() else None}
    tests=[("inherited",normal),("clean",clean)] if name=="lit_p5_mps" else [("clean",clean)]
    for mode,env in tests:
        key=name+"_torch_"+mode
        out,err,code=run(key,[python,* (["-I"] if mode=="clean" else []),"-B","-u","-c",PROBE],env,timeout=16)
        steps={x["step"]:x for x in json_lines(out)}
        q=steps.get("mps_query",{})
        status="PASS" if "import" in steps else "XBYAK_ABORT" if "Xbyak" in err else "MISSING_TORCH" if "No module named 'torch'" in err else "NOT_IMPORTED"
        arch_compare.append(dict(environment=name,process_settings=mode,arch=data.get("process_arch"),python=data.get("python"),
                                 torch_meta=data.get("versions",{}).get("torch","NOT_INSTALLED"),
                                 import_status=status,exit_code=code,mps_built=q.get("built","NOT_RUN"),
                                 mps_available=q.get("available","NOT_RUN"),
                                 cpu_forward_backward=steps.get("cpu",{}).get("forward_backward","NOT_RUN"),
                                 mps_forward_backward=steps.get("mps",{}).get("forward_backward","NOT_RUN"),
                                 seconds=ROWS[-1]["seconds"]))
        js(key+".json",dict(steps=steps,exit_code=code,xbyak_error11="bad err=11" in err,numpy_abi_warning="_ARRAY_API" in err))

js("G8_ENVIRONMENT_METADATA.json",by_env)
js("G8_TORCH_LINKAGE.json",libraries)
csv_out("G8_ENVIRONMENT_COMPARISON.csv",arch_compare)
cache_roots = [HOME/"miniforge3/pkgs",HOME/"Library/Caches/pip/wheels",Path("/opt/anaconda3/pkgs")]
candidates=[]
for p in cache_roots:
    for child in p.glob("**/*.whl") if p.name=="wheels" else p.iterdir() if p.is_dir() else []:
        if re.match(r"(?:lib)?(?:py)?torch[-_]",child.name,re.I):
            candidates.append(dict(cache=safe_path(p),package=child.name))
js("G8_CACHE_CHECK.json",dict(candidates=candidates,
   scope="Named prefix caches and pip wheel cache; no search of unrelated files and no install, clone, or network."))
csv_out("G8_RUNTIME_PROBES.csv",ROWS)
js("G8_RUNTIME_COMMANDS.json",[{**r,"argv":[safe_path(a) for a in r["argv"]]} for r in COMMANDS])
(PRIVATE/"runtime_commands_absolute.json").write_text(json.dumps(COMMANDS,indent=2)+"\n")
js("G8_RUNTIME_SESSION.json",dict(run_id=RUN.name,pid=os.getpid(),start_jst=START,
    end_jst=datetime.now().astimezone().isoformat(timespec="seconds"),diagnostic_exit=0))
