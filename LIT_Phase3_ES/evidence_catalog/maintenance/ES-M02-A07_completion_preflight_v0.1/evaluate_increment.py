"""Incremental PR05/06 municipal candidates: no upstream reclassification or denominator changes."""
import csv,json,hashlib,sys
from pathlib import Path
import numpy as np
from osgeo import gdal
gdal.UseExceptions()
cfg=Path(sys.argv[1]); c=json.loads(cfg.read_text()); d=cfg.parent
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
m=json.loads((d/'INPUT_MANIFEST.json').read_text()); assert sha(cfg)==m['config_sha256'] and sha(__file__)==m['code_sha256']
for k,v in c['inputs'].items():assert sha(v)==m['inputs'][k]['sha256'],k
ins=c['inputs']; ds={k:gdal.Open(ins[k]) for k in ['denom','city','fine','zone','pid','classes']}
base=ds['denom']; w,h=base.RasterXSize,base.RasterYSize
for v in ds.values():assert (v.RasterXSize,v.RasterYSize,v.GetGeoTransform(),v.GetSpatialRef().GetAuthorityCode(None))==(w,h,base.GetGeoTransform(),'32654')
fine=ds['fine'].GetRasterBand(3).ReadAsArray(); valid=fine!=65535;assert valid.sum()==167245
city=ds['city'].ReadAsArray()[valid]; z=ds['zone'].ReadAsArray()[valid]; f=fine[valid]
p50,p75=ds['pid'].ReadAsArray()[:,valid];cl50,cl75=ds['classes'].ReadAsArray()[:,valid]
keys={'Z03':z[:,None], 'Z03_class16':np.stack([z,f],1),'class16':f[:,None], 'GH50_polygon':np.stack([p50,cl50],1),'GH75_polygon':np.stack([p75,cl75],1),'municipality_H27':city[:,None]}
coeff=list(csv.DictReader(open(ins['coefficient'],encoding='utf-8')))
old={r['indicator']:r for r in csv.DictReader(open(ins['previous_summary'],encoding='utf-8-sig')) if r['indicator'] in ['PR-05','PR-06']}
out=Path(c['output']);out.mkdir(exist_ok=False)
def write(fn,rows):
 with (out/fn).open('x',encoding='utf-8-sig',newline='') as ff:
  ww=csv.DictWriter(ff,fieldnames=list(rows[0]));ww.writeheader();ww.writerows(rows)
allrows={k:[] for k in keys}; sums=[];maps=[];names=[];checks=[]
for ind,band in [('PR-05',9),('PR-06',11)]:
 assert base.GetRasterBand(band).GetDescription()==ind+'_eligible_m2'
 area=base.GetRasterBand(band).ReadAsArray()[valid]; assert (area>=0).all()
 coef=np.full(len(city),np.nan)
 for r in coeff:
  if r['indicator']==ind:coef[city==int(r['city_code'])]=float(r['coefficient_JPY_m2_year'])
 covered=np.isfinite(coef)&(area>0); val=np.where(covered,area*coef,0)
 expected=[float(area.sum()),float(area[covered].sum()),float(val.sum())]
 assert np.isclose(expected[0],float(old[ind]['eligible_m2']),rtol=1e-10,atol=1e-6)
 for name,key in keys.items():
  uq,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel()
  a=np.bincount(inv,weights=area);b=np.bincount(inv,weights=np.where(covered,area,0));v=np.bincount(inv,weights=val)
  assert np.allclose([a.sum(),b.sum(),v.sum()],expected,rtol=1e-10,atol=1e-5)
  prior={(int(r['unit_id']),r['landscape_code']):float(r['eligible_m2']) for r in csv.DictReader(open(ins['previous_'+name],encoding='utf-8-sig')) if r['indicator']==ind}
  new={}
  for i,k in enumerate(uq):
   if a[i]<=1e-9:continue
   k0=int(k[0]);k1=str(int(k[1])) if len(k)>1 else ''
   new[(k0,k1)]=float(a[i])
   allrows[name].append(dict(scenario=ind+'_municipal2015_v01',indicator=ind,series=name,unit_id=k0,landscape_code=k1,eligible_m2=a[i],coefficient_covered_m2=b[i],missing_coefficient_m2=max(0.,a[i]-b[i]),conditional_JPY_year=v[i] if b[i]>0 else '',status='diagnostic_candidate_not_approved'))
  assert new.keys()==prior.keys() and all(np.isclose(new[k],prior[k],rtol=1e-10,atol=1e-6) for k in new)
  checks.append({'indicator':ind,'series':name,'group_count':len(new),'denominators_equal':True,'conservation':True})
 sums.append(dict(indicator=ind,eligible_m2=expected[0],old_covered_m2=float(old[ind]['covered_m2']),new_covered_m2=expected[1],missing_m2=expected[0]-expected[1],conditional_JPY_year=expected[2],old_conditional_JPY_year=float(old[ind]['conditional_JPY_year']),status='diagnostic_candidate_not_approved'))
 for data,lab,mask in [(area,ind+'_eligible_m2',np.ones(len(area),bool)),(val,ind+'_conditional_JPY_year',covered)]:
  a=np.full((h,w),-9999.,dtype=np.float64);b=np.full(len(area),-9999.);b[mask]=data[mask];a[valid]=b;maps.append(a);names.append(lab)
for k,rows in allrows.items():write(k+'_PR0506_PRIVATE.csv',rows)
write('scenario_summary_PRIVATE.csv',sums)
p=out/'PR0506_municipal2015_PRIVATE.tif'
t=gdal.GetDriverByName('GTiff').Create(str(p),w,h,4,gdal.GDT_Float64,options=['COMPRESS=DEFLATE','TILED=YES']);t.SetGeoTransform(base.GetGeoTransform());t.SetProjection(base.GetProjection())
for i,(a,n) in enumerate(zip(maps,names),1):
 b=t.GetRasterBand(i);b.SetDescription(n);b.SetNoDataValue(-9999);b.WriteArray(a);b=None
t.FlushCache();t=None
r=gdal.Open(str(p));assert r.GetGeoTransform()==base.GetGeoTransform()
for i,a in enumerate(maps,1):assert np.array_equal(r.GetRasterBand(i).ReadAsArray(),a)
assert all(sha(v)==m['inputs'][k]['sha256'] for k,v in ins.items())
(out/'validation.json').write_text(json.dumps({'status':'PASS diagnostic only','checks':checks,'input_hashes_unchanged':True,'raster_exact_readback':True,'upstream_recomputed':False,'formal_approval':False},indent=2))
print(json.dumps(sums,indent=2))
