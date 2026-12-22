import csv, hashlib, io, json, re, sys, zipfile, glob, math
from pathlib import Path
from collections import Counter
import numpy as np
from PIL import Image
from scipy import signal, ndimage
from osgeo import gdal,ogr,osr
from pyproj import Transformer
cfg=json.load(open(sys.argv[1])); pub=Path(cfg['public_out']); priv=Path(cfg['private_out']); pub.mkdir(parents=True,exist_ok=True); priv.mkdir(parents=True,exist_ok=True)
sha=lambda b: hashlib.sha256(b).hexdigest()
fsha=lambda p:sha(Path(p).read_bytes())
archives=sorted(Path(cfg['archive_root']).glob('*.zip'))
assert len(archives)==2
archive_hashes=[fsha(p) for p in archives]; assert len(set(archive_hashes))==1
z=zipfile.ZipFile(archives[0])
records=list(csv.DictReader(open(cfg['manifest'],encoding='utf-8-sig')))
fnames=[n for n in z.namelist() if n.lower().endswith('.png') and not n.startswith('__MACOSX/')]
assert len(fnames)==41
bybasename={Path(n).name:n for n in fnames}
images=[]; hashes=[]; webp_corr=[]; ebina=[]
ebz=zipfile.ZipFile(cfg['ebina_archive'])
ebhash={sha(ebz.read(s)):s for s in ebz.namelist() if s.endswith('.webp')}
for r in records:
 b=z.read(bybasename[r['filename']]); h=sha(b); im=Image.open(io.BytesIO(b)).convert('RGB'); im.load()
 assert h==r['sha256']; assert int(r['bytes'])==len(b)
 rec={'source_type':'archive_png','name':r['filename'],'sha256':h,'bytes':len(b),'shape':list(im.size),'column':int(r['column']),'order':int(r['provisional_order']),'prior_png_equal':True}
 hashes.append(h); images.append((rec,im))
 webp=Path(cfg['webp_root'])/(Path(r['filename']).stem+'.webp')
 if webp.exists():
  wb=webp.read_bytes(); wi=Image.open(io.BytesIO(wb)).convert('RGB'); wi.load()
  arr1=np.array(im,dtype=np.float32);arr2=np.array(wi,dtype=np.float32)
  wc={'png':r['filename'],'webp':webp.name,'webp_sha256':sha(wb),'same_size':im.size==wi.size,'same_decoded_pixels':False,'pixel_mae':None,'pixel_corr':None,'ebina_byte_equal':ebhash.get(sha(wb))}
  if arr1.shape==arr2.shape:
   wc['same_decoded_pixels']=bool(np.array_equal(arr1,arr2));wc['pixel_mae']=float(np.mean(np.abs(arr1-arr2)));wc['pixel_corr']=float(np.corrcoef(arr1.ravel(),arr2.ravel())[0,1])
  elif abs(arr1.shape[0]-arr2.shape[0])<=2 and arr1.shape[1:]==arr2.shape[1:]:
   hh=min(arr1.shape[0],arr2.shape[0]); wc['common_top_crop_mae']=float(np.mean(np.abs(arr1[:hh]-arr2[:hh])));wc['common_top_crop_corr']=float(np.corrcoef(arr1[:hh].ravel(),arr2[:hh].ravel())[0,1])
  webp_corr.append(wc)
for p in sorted(Path(cfg['archive_root']).glob('M02-*.webp')):
 b=p.read_bytes();im=Image.open(io.BytesIO(b)).convert('RGB');im.load()
 images.append(({'source_type':'grid_named_webp','name':p.name,'sha256':sha(b),'bytes':len(b),'shape':list(im.size),'filename_grid_id':p.name.split()[0]},im))
# test original and retakes against same georeferenced mosaic using independent patch matching
mosaic=Image.open(cfg['mosaic']).convert('L'); scale=cfg['match_downsample']; sig=cfg['match_lowpass_sigma'];pw,ph=cfg['patch_size_downsampled']
def hp(im):
 a=np.array(im.resize((im.width//scale,im.height//scale),Image.Resampling.BILINEAR),dtype=np.float32)/255
 return a-ndimage.gaussian_filter(a,sig)
M=hp(mosaic)
def rectsum(a,h,w):
 s=np.pad(a.cumsum(0,dtype=np.float64).cumsum(1,dtype=np.float64),((1,0),(1,0)))
 return s[h:,w:]-s[:-h,w:]-s[h:,:-w]+s[:-h,:-w]
den_cache={}
def nccmap(a,t,cache=False):
 h,w=t.shape; t=t-t.mean(); ts=float(np.sqrt(np.sum(t*t)))
 if ts<1e-8:return np.zeros((a.shape[0]-h+1,a.shape[1]-w+1))
 if cache and (h,w) in den_cache: denom=den_cache[(h,w)]
 else:
  ss=rectsum(a*a,h,w); s=rectsum(a,h,w); denom=np.sqrt(np.maximum(ss-s*s/(h*w),1e-15))
  if cache:den_cache[(h,w)]=denom
 num=signal.fftconvolve(a.astype(np.float64),t[::-1,::-1].astype(np.float64),mode='valid')
 valid=denom>max(0.05*ts,1e-6)
 out=np.full(denom.shape,-1.0,dtype=np.float64)
 out[valid]=num[valid]/(denom[valid]*ts)
 assert np.max(out)<=1.0001, f'out of range NCC: {np.max(out)}'
 return out.clip(-1,1)
ds=gdal.Open(cfg['georef']);gt=ds.GetGeoTransform();inv=np.linalg.inv(np.array([[gt[1],gt[2]],[gt[4],gt[5]]]))
aff=lambda px,py:[gt[0]+gt[1]*px+gt[2]*py,gt[3]+gt[4]*px+gt[5]*py]
prior=json.load(open(cfg['footprints']));prior_by_name={x['properties']['image']:x['properties'] for x in prior['features']}
grid=json.load(open(cfg['grid_prior']));grid_by_id={x['properties']['id']:x['properties'] for x in grid['features']}
tr=Transformer.from_crs(4326,32654,always_xy=True)
allresults=[]
for index,(r,im) in enumerate(images):
 a=hp(im.convert('L'));h,w=a.shape
 patches=[]
 for fx,fy in cfg['patch_centers_fraction']:
  x=max(0,min(w-pw,round(fx*w-pw/2)));y=max(0,min(h-ph,round(fy*h-ph/2)))
  t=a[y:y+ph,x:x+pw]
  patches.append((float(t.var()),x,y,t))
 patches.sort(key=lambda x:x[0],reverse=True)
 _,x,y,t=patches[0]; score=nccmap(M,t,cache=True)
 sy,sx=np.unravel_index(np.argmax(score),score.shape); best=float(score[sy,sx]); ex=cfg['runnerup_exclusion_px']
 score[max(0,sy-ex):sy+ex+1,max(0,sx-ex):sx+ex+1]=-2
 second=float(score.max()); tx=sx-x;ty=sy-y; corroboration=[]
 for _,px,py,pt in patches[1:]:
  xx=tx+px;yy=ty+py; q=cfg['corroboration_window_downsampled_px']
  x0=max(0,xx-q);y0=max(0,yy-q);x1=min(M.shape[1],xx+pw+q);y1=min(M.shape[0],yy+ph+q)
  if x1-x0<pw or y1-y0<ph:
   corroboration.append({'ncc':None,'reason':'outside_mosaic'})
   continue
  local=nccmap(M[y0:y1,x0:x1],pt)
  ry,rx=np.unravel_index(np.argmax(local),local.shape)
  corroboration.append({'ncc':float(local[ry,rx]),'dx_downsampled_px':int(x0+rx-xx),'dy_downsampled_px':int(y0+ry-yy)})
 c=cfg['diagnostic_only']; nconfirm=sum(v['ncc'] is not None and v['ncc']>=c['ncc_secondary_min'] for v in corroboration)
 diag=bool(best>=c['ncc_primary_min'] and best-second>=c['ncc_margin_min'] and nconfirm>=c['min_secondary'])
 rc=aff((tx+w/2)*scale,(ty+h/2)*scale)
 r.update({'candidate_mosaic_top_left_px':[int(tx*scale),int(ty*scale)],'candidate_center_utm':rc,'primary_ncc':best,'runnerup_ncc':second,'margin':best-second,'secondary':corroboration,'secondary_confirm_count':nconfirm,'relative_diagnostic_agreement':diag})
 if r['source_type']=='archive_png':
  p=prior_by_name.get(r['name'])
  if p:r['prior_footprint_center_utm']=[p['cx_utm'],p['cy_utm']];r['prior_vs_match_distance_m']=float(np.linalg.norm(np.array(rc)-np.array(r['prior_footprint_center_utm'])))
 else:
  p=grid_by_id[r['filename_grid_id']];gc=list(tr.transform(p['lon'],p['lat']));r['filename_grid_center_utm']=gc;r['filename_grid_vs_match_distance_m']=float(np.linalg.norm(np.array(rc)-np.array(gc)))
 allresults.append(r); print(index,r['source_type'],'primary',round(best,3),'margin',round(best-second,3),'confirm',nconfirm,'diagnostic',diag,flush=True)
 # free temporary NCC map
 del score
# coverage recalculation using old 41 footprints, from exact geometries and grid intersection in UTM
def transform_geo(g):
 sr=osr.SpatialReference();sr.ImportFromEPSG(4326);sr.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
 dst=osr.SpatialReference();dst.ImportFromEPSG(32654);dst.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
 geom=ogr.CreateGeometryFromJson(json.dumps(g));geom.Transform(osr.CoordinateTransformation(sr,dst));return geom
foot_geoms=[transform_geo(f['geometry']) for f in prior['features']]
union=foot_geoms[0].Clone()
for g in foot_geoms[1:]:union=union.Union(g)
grid_dist=[]
for f in grid['features']:
 g=transform_geo(f['geometry']);area=g.GetArea();c=g.Intersection(union).GetArea()/area*100
 grid_dist.append({'id':f['properties']['id'],'computed_percent':c,'prior_percent':f['properties']['coverage_percent'],'difference_pct_point':c-f['properties']['coverage_percent'],'prior_status':f['properties']['status']})
def stats(x):
 if not x:return None
 return {'count':len(x),'min':float(min(x)),'median':float(np.median(x)),'max':float(max(x)),'p95':float(np.quantile(x,.95))}
out={'version':'0.2','archive_inputs':{'archive_count':2,'archive_sha256':archive_hashes[0],'archives_byte_equal':True,'records':len(records),'png_byte_hash_matches':41,'unique_png_sha256':len(set(hashes)),'exact_duplicate_extra':len(hashes)-len(set(hashes)),'dimensions':dict(Counter(str(r['shape']) for r,i in images if r['source_type']=='archive_png'))},'same_stem_webp':{'n':len(webp_corr),'ebina_byte_equal':sum(w['ebina_byte_equal'] is not None for w in webp_corr),'same_dimensions':sum(w['same_size'] for w in webp_corr),'same_pixels':sum(w['same_decoded_pixels'] for w in webp_corr),'same_dimensions_corr':stats([w['pixel_corr'] for w in webp_corr if w['pixel_corr'] is not None]),'same_dimensions_pixel_mae':stats([w['pixel_mae'] for w in webp_corr if w['pixel_mae'] is not None]),'common_crop_corr':stats([w['common_top_crop_corr'] for w in webp_corr if 'common_top_crop_corr' in w])},'relative_matching':{},'coverage_recalc_old_footprints_only':{'n_grids':len(grid_dist),'max_abs_prior_difference_pp':max(abs(g['difference_pct_point']) for g in grid_dist),'median_abs_prior_difference_pp':float(np.median([abs(g['difference_pct_point']) for g in grid_dist])),'old_status_counts':dict(Counter(g['prior_status'] for g in grid_dist)),'note':'recalculation from already-existing approximate footprints; not independent capture georeference. No updated coverage adoption.'},'limits':cfg['notes']}
for typ in ['archive_png','grid_named_webp']:
 rr=[r for r in allresults if r['source_type']==typ]; good=[r for r in rr if r['relative_diagnostic_agreement']]
 dd='prior_vs_match_distance_m' if typ=='archive_png' else 'filename_grid_vs_match_distance_m'
 out['relative_matching'][typ]={'n':len(rr),'diag_high_agreement_n':len(good),'primary_ncc':stats([r['primary_ncc'] for r in rr]),'agreement_distance_m':stats([r[dd] for r in good if dd in r]),'all_candidate_distance_m':stats([r[dd] for r in rr if dd in r]),'meaning':'relative to same existing mosaic; diagnostic-only thresholds; no output accepted as absolute true capture center'}
json.dump(allresults,open(priv/'capture_candidate_manifest_PRIVATE.json','w'),indent=2,ensure_ascii=False)
json.dump(webp_corr,open(priv/'webp_png_byte_pixel_checks_PRIVATE.json','w'),indent=2,ensure_ascii=False)
json.dump(grid_dist,open(priv/'prior_footprints_coverage_recalc_PRIVATE.json','w'),indent=2,ensure_ascii=False)
json.dump(out,open(pub/'reconcile_summary.json','w'),indent=2,ensure_ascii=False)
print(json.dumps(out,indent=2,ensure_ascii=False))
