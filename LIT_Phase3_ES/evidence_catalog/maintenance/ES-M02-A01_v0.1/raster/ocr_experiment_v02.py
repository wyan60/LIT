#!/usr/bin/python3
"""Two exploratory OCR preprocessing profiles on private original screenshots.
Public output is counts only; raw tokens/Tesseract process images stay private."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os, sys, re, json, io, zipfile, subprocess
from statistics import mean
import numpy as np
from PIL import Image

cfg=json.loads(Path(sys.argv[1]).read_text())
private=Path(cfg["output_private"]); private.mkdir(parents=True,exist_ok=True)
def work(task):
    name, data, profile = task
    num=Path(name).stem
    pid=profile["id"]
    im=Image.open(io.BytesIO(data)).convert("RGB")
    n=profile["scale"]; im=im.resize((im.width*n,im.height*n),Image.Resampling.BICUBIC)
    if "exploratory_color_dominance_min" in profile:
        a=np.array(im,dtype=np.int16); r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
        t=profile["exploratory_color_dominance_min"]; m=profile["exploratory_channel_min"]
        mask=((r-np.maximum(g,b)>=t)&(r>=m))|((b-np.maximum(r,g)>=t)&(b>=m))
        im=Image.fromarray(np.where(mask,0,255).astype(np.uint8))
    out=private/(num+"_"+pid+".png"); im.save(out)
    cmd=["tesseract",str(out),"stdout","-l","eng","--psm",str(profile["psm"]),"-c","tessedit_char_whitelist="+profile["whitelist"],"tsv"]
    p=subprocess.run(cmd,capture_output=True,text=True,env={**os.environ,"OMP_THREAD_LIMIT":"1"},timeout=60)
    (private/(num+"_"+pid+".tsv")).write_text(p.stdout)
    (private/(num+"_"+pid+".stderr")).write_text(p.stderr)
    hits=[]
    for l in p.stdout.splitlines()[1:]:
        a=l.split("\t",11)
        if len(a)==12 and re.fullmatch(cfg["digit_pattern"],a[11].strip()):
            hits.append({"raw":a[11],"confidence":float(a[10]),"bbox_scaled":[int(a[k]) for k in range(6,10)]})
    (private/(num+"_"+pid+"_raw.json")).write_text(json.dumps(hits,indent=2))
    return {"image":name,"profile":pid,"returncode":p.returncode,"numeric_token_candidates":len(hits),"mean_confidence":round(mean(x["confidence"] for x in hits),2) if hits else None}

with zipfile.ZipFile(cfg["source"]) as z:
    tasks=[(name,z.read(name),profile) for profile in cfg["profiles"] for name in sorted(n for n in z.namelist() if n.lower().endswith((".webp",".jpg",".png")))]
with ThreadPoolExecutor(max_workers=4) as pool:
    result=list(pool.map(work,tasks))
agg={p["id"]:sum(v["numeric_token_candidates"] for v in result if v["profile"]==p["id"]) for p in cfg["profiles"]}
res={"config":cfg,"results":result,"profile_total":agg,"status":"exploratory only; token counts do not imply correctness. No road associations; no price values adopted."}
Path(cfg["output_public"]).write_text(json.dumps(res,indent=2)+"\n")
print(json.dumps(res,indent=2))
assert all(r["returncode"]==0 for r in result)
