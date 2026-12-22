#!/usr/bin/python3
"""Fixed, previously tested orientation-sweep profile on 9 newly available named images; private review subset fixed before running.
Report aggregate evidence only. Matching distances and color masks exploratory, not production thresholds."""
import io,csv,json,hashlib,math,re,os,sys,zipfile,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image,ImageOps
from scipy.ndimage import distance_transform_edt
cfg=json.loads(Path(sys.argv[1]).read_text()); private=Path(cfg['private_dir']); private.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
source_files=sorted(Path(cfg['source_dir']).glob(cfg['source_glob']))
assert len(source_files)==9
ims={i:Image.open(f).convert('RGB') for i,f in enumerate(source_files,1)}
manual=list(csv.DictReader(Path(cfg['manual']).open()))
truth=[{**r,'image':int(r['image']),'x':float(r['x']),'y':float(r['y'])} for r in manual]
def job(t):
 i,angle=t; im=ims[i]; a=np.asarray(im,dtype=np.int16); mn=a.min(axis=2); mx=a.max(axis=2); l=a.mean(axis=2)
 # Restrict to dark, near-neutral characters; no price values used for detection.
 neutral=np.where(((mx-mn)<cfg['achroma_max_channel_spread'])&(l<cfg['gray_cutoff']),0,255).astype('uint8')
 b=Image.fromarray(neutral).rotate(angle,expand=True,resample=Image.Resampling.BICUBIC,fillcolor=255)
 nw,nh=b.size; sc=cfg['scale']; b=b.resize((nw*sc,nh*sc),Image.Resampling.LANCZOS)
 out=private/f'img{i:02d}_a{angle:+03d}.png';b.save(out)
 cmd=['tesseract',str(out),'stdout','-l','eng','--psm',str(cfg['psm']),'-c','tessedit_char_whitelist=0123456789,','tsv']
 r=subprocess.run(cmd,capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'},timeout=60)
 out.with_suffix('.tsv').write_text(r.stdout);out.with_suffix('.stderr').write_text(r.stderr)
 hits=[]; theta=math.radians(angle); co,si=math.cos(theta),math.sin(theta)
 for l in r.stdout.splitlines()[1:]:
  p=l.split('\t',11)
  if len(p)!=12 or not re.fullmatch(cfg['digits_pattern'],p[11].strip()):continue
  x,y,w,h=[int(p[k])/sc for k in range(6,10)]
  x=x+w/2-nw/2;y=y+h/2-nh/2
  sx=co*x-si*y+im.width/2;sy=si*x+co*y+im.height/2
  if 0<=sx<im.width and 0<=sy<im.height:
   hits.append({'image':i,'angle':angle,'raw':p[11].strip().replace(',',''),'confidence':float(p[10]),'x':sx,'y':sy,'w':w,'h':h})
 return {'image':i,'angle':angle,'returncode':r.returncode,'hits':hits}
def dedup(hits):
 out=[]
 for v in sorted(hits,key=lambda r:-r['confidence']):
  if any(v['image']==u['image'] and v['raw']==u['raw'] and math.hypot(v['x']-u['x'],v['y']-u['y'])<=cfg['same_text_dedup_distance_px'] for u in out):continue
  out.append(v)
 return out
def matches(hits):
 samples=[]
 for r in truth:
  near=[v for v in hits if r['image']==v['image'] and math.hypot(r['x']-v['x'],r['y']-v['y'])<=cfg['review_sample_match_distance_px']]
  near.sort(key=lambda v:math.hypot(r['x']-v['x'],r['y']-v['y']))
  exact=[v for v in near if r['text']==v['raw']]
  samples.append({**r,'near':near,'any_exact':bool(exact),'nearest_exact':bool(near and near[0]['raw']==r['text'])})
 return samples
def agg(s):
 return {'n_purposive_manual_labels':len(s),'near_any':sum(bool(r['near']) for r in s),'near_exact_any':sum(r['any_exact'] for r in s),'nearest_exact':sum(r['nearest_exact'] for r in s)}
with ThreadPoolExecutor(max_workers=4) as pool:
 results=list(pool.map(job,[(i,a) for i in ims for a in cfg['angles_degrees']]))
assert all(r['returncode']==0 for r in results)
allhits=[v for r in results for v in r['hits']]; hits=dedup(allhits)
mask_dist={}
for i,im in ims.items():
 a=np.asarray(im,dtype=np.int16); r,g,b=(a[:,:,k] for k in range(3)); t=cfg['blue_red_dominance_min']; m=cfg['color_max_channel_min']
 mask=((r-np.maximum(g,b)>=t)&(r>=m))|((b-np.maximum(r,g)>=t)&(b>=m))
 mask_dist[i]=distance_transform_edt(~mask)
for v in hits:
 y,x=int(round(v['y'])),int(round(v['x'])); d=mask_dist[v['image']]; v['nearest_colored_pixel_distance_px']=float(d[min(y,d.shape[0]-1),min(x,d.shape[1]-1)])
bysample=matches(hits)
attrs={'candidate_count':len(hits),'colored_pixel_distance_bins':{str(d):sum(v['nearest_colored_pixel_distance_px']<=d for v in hits) for d in cfg['geometric_proximity_bands_px']}}
(priv:=private/'named_details_PRIVATE.json').write_text(json.dumps({'allhits':allhits,'dedup':hits,'manual_sample_review':bysample},indent=2)+'\n')
result={'status':'fixed-profile named-image review; exploratory image OCR only, not production road matching','input_sha256':{'manual':sha(cfg['manual']),'sources_sorted':[sha(p) for p in source_files],'fixed_profile_parent':sha(Path(sys.argv[1]).parent/cfg['fixed_profile_parent'])},'runs':len(results),'raw_hits_total':len(allhits),'deduplicated_hits':len(hits),'by_angle':{str(a):sum(len(r['hits']) for r in results if r['angle']==a) for a in cfg['angles_degrees']},'profile_unchanged':True,'source_image_count':len(ims),'manual_review_image_count':len(set(r['image'] for r in truth)),'orientation_sweep_review':agg(bysample),'image_candidate_proximity_only':attrs,'limitations':['manual labels independently recorded from screenshot before running sweep; selected clear labels, not comprehensive truth, some overlapping captured locations','9 named image candidates; 15 pre-recorded purposive labels from first 3; independence of locations has not been established; image pixel geometry only, no certified capture centers or road segments','candidate precision on entire screenshot not established; same-string pixel radius dedup and match radius are exploratory diagnostic choices only','near colored pixels not evidence of correct connected road assignment; labels and arrows/symbols both occur','raw values and crops private; no unit, price, thresholds, or road associations adopted']}
Path(cfg['aggregate']).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
