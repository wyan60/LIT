#!/usr/bin/python3
"""Pilot-labeled OCR. Annotation point/angle anchor known source only, not blind label recognition.
Truth from pre-existing visual checks. Use first pilot for profile selection, second only for held-out review.
Keep text and geometry private; aggregate counts only."""
import io,csv,json,hashlib,math,re,os,sys,zipfile,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
import numpy as np
from PIL import Image,ImageOps
from osgeo import ogr
cfg=json.loads(Path(sys.argv[1]).read_text())
priv=Path(cfg['private_dir']); priv.mkdir(parents=True,exist_ok=True)
sh=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
s=Path(cfg['source']).resolve()
anns=ogr.Open(f'/vsizip/{s}/ROSN_ANN.SHP'); lines=ogr.Open(f'/vsizip/{s}/ROSN_LIN.SHP')
al=anns.GetLayer(); ll=lines.GetLayer(); byid=defaultdict(list)
for f in ll: byid[f['ROSEN_N']].append(f['ROSEN_K'])
rows=list(csv.DictReader(Path(cfg['manual']).open()))
inputs={}
im={}
with zipfile.ZipFile(cfg['pilot']) as z:
 for i in [1,2]:
  pref=f'ES-M02-tool/test{i:02d}/'; meta=json.loads(z.read(pref+'audit.json'))
  assert meta['center_record']['year']==2026 and meta['center_record']['map_type']=='fixed_asset_tax'
  im[i]=Image.open(io.BytesIO(z.read(pref+'registered.png'))).convert('RGB')
  a,d,b,e,c,q=map(float,z.read(pref+'registered.pgw').decode().split())
  assert d==b==0
  for r in rows:
   if int(r['pilot'])!=i:continue
   af=al.GetFeature(int(r['annotation_fid'])); g=af.GetGeometryRef()
   xy=((g.GetX()-c)/a,(g.GetY()-q)/e)
   # ANG in road annotation: derive undirected text rotation from source (not from observed raw value).
   ang=float(af['ANG']); ang=((ang+90)%180)-90
   raw=r['observed_image_label']; official_key=af['ROSEN_N']; line_match=(raw==af['ROSEN_K'] and bool(byid[official_key]) and set(byid[official_key])=={raw})
   inputs[(i,af.GetFID())]={'image':i,'fid':af.GetFID(),'xy':xy,'angle':ang,'truth':raw,'official_line_agrees':line_match}
def crop(v,profile):
 i=v['image']; x,y=v['xy']; rad=cfg['crop_radius_px']; src=im[i].crop((round(x)-rad,round(y)-rad,round(x)+rad,round(y)+rad))
 if profile['rot']: src=src.rotate(-v['angle'],resample=Image.Resampling.BICUBIC,fillcolor=(255,255,255),expand=False)
 w,h=profile['width'],profile['height']; dy=profile['dy']; src=src.crop((rad-w//2,rad-h//2+dy,rad+w//2,rad+h//2+dy))
 a=np.asarray(src,dtype=np.float32)
 mode=profile['preprocess']
 if mode=='gray': src=ImageOps.grayscale(src)
 elif mode=='achroma':
  mn,mx=a.min(axis=2),a.max(axis=2); l=a.mean(axis=2)
  # Strongly chromatic colored road lines removed. A low-chroma gray/black character retained.
  v2=np.where((mx-mn)<55,l,255)
  src=Image.fromarray(v2.astype('uint8'))
 elif mode=='dark':
  mn,mx=a.min(axis=2),a.max(axis=2); l=a.mean(axis=2)
  v2=np.where(((mx-mn)<65)&(l<170),0,255)
  src=Image.fromarray(v2.astype('uint8'))
 src=src.resize((src.width*profile['scale'],src.height*profile['scale']),Image.Resampling.LANCZOS)
 src=ImageOps.expand(src,border=10,fill=255)
 return src
def job(t):
 key,v,profile=t; src=crop(v,profile); out=priv/f'p{key[0]}_{key[1]}_{profile["id"]}.png';src.save(out)
 cmd=['tesseract',str(out),'stdout','-l','eng','--psm',str(profile['psm']),'-c','tessedit_char_whitelist=0123456789,','tsv']
 r=subprocess.run(cmd,capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'},timeout=20)
 (out.with_suffix('.tsv')).write_text(r.stdout)
 (out.with_suffix('.stderr')).write_text(r.stderr)
 toks=[]
 for l in r.stdout.splitlines()[1:]:
  p=l.split('\t',11)
  if len(p)==12 and p[11].strip():
   toks.append(p[11].strip())
 pred=''.join(toks).replace(',','')
 return {**v,'profile':profile['id'],'raw_tokens':toks,'pred':pred,'exact':pred==v['truth'],'nonempty':bool(pred),'returncode':r.returncode}
cal=cfg['calibration_pilot']; test=cfg['holdout_pilot']
profiles=cfg['profiles']
def run(profs,subset):
 with ThreadPoolExecutor(max_workers=4) as p:
  return list(p.map(job,[(k,v,q) for k,v in inputs.items() if k[0] in subset for q in profs]))
calr=run(profiles,[cal])
summary=[{'profile':p['id'],'n':sum(r['profile']==p['id'] for r in calr),'exact':sum(r['profile']==p['id'] and r['exact'] for r in calr),'nonempty':sum(r['profile']==p['id'] and r['nonempty'] for r in calr)} for p in profiles]
chosen=max(summary,key=lambda x:x['exact'])['profile']
# Evaluate chosen and predeclared baseline only on holdout (not choose using holdout).
testprofs=[p for p in profiles if p['id'] in {chosen,'raw_unrotated'}]
testr=run(testprofs,[test])
testsum=[{'profile':p['id'],'n':sum(r['profile']==p['id'] for r in testr),'exact':sum(r['profile']==p['id'] and r['exact'] for r in testr),'nonempty':sum(r['profile']==p['id'] and r['nonempty'] for r in testr)} for p in testprofs]
assert all(r['returncode']==0 for r in calr+testr)
(priv/'anchored_ocr_detail_PRIVATE.json').write_text(json.dumps(calr+testr,indent=2)+'\n')
result={'status':'anchored OCR evaluation only; official price and candidate road assignment not adopted','input_sha256':{k:sh(cfg[k]) for k in ['source','pilot','manual']},'calibration':summary,'profile_selected_calibration_only':chosen,'holdout':testsum,'road_id_attribute_consistency':{'n_labeled':len(inputs),'label_to_official_ANN_and_same_ROSEN_N_LIN_exact':sum(v['official_line_agrees'] for v in inputs.values())},'limitations':['10 purposively clear manually read labels; 2 overlapping pilot captures; distinct annotation IDs, no geographic external validation','source annotations provide target point and rotation; not blind detection or independent road geometry assignment','exact match without selecting by expected price; no production values adopted','no license or unit approval implied']}
Path(cfg['aggregate']).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
