"""H27 functional denominators and explicit PR diagnostic scenarios.
Reuse existing land use, GH areas and polygon IDs; no EC or classification rerun.
"""
import csv,hashlib,json,sys,zipfile,collections
from pathlib import Path
import numpy as np
from osgeo import gdal,ogr,osr
gdal.UseExceptions(); ogr.UseExceptions()
cfg=Path(sys.argv[1]); c=json.loads(cfg.read_text()); ins={k:Path(v) for k,v in c['inputs'].items()}
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
m=json.loads((cfg.parent/'INPUT_MANIFEST.json').read_text())
assert sha(cfg)==m['config_sha256'] and sha(__file__)==m['code_sha256']
for k,p in ins.items():assert sha(p)==m['inputs'][k]['sha256'],k
assert sha(ins['a02_archive'])=='702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9'
with zipfile.ZipFile(ins['a02_archive']) as z:
 for k in ['gh','polygon_ids','class_candidates','class_legend']:
  assert hashlib.sha256(z.read('GIS_and_report/'+ins[k].name)).hexdigest()==sha(ins[k]),k
 assert hashlib.sha256(z.read('workflow/inputs/baseline_snapshot.csv')).hexdigest()==sha(ins['baseline'])
assert sha(ins['landscape'])=='cb3862f6185029ca2c4c16852103bdcd3a2257d45beb416734462297489597f8'
assert sha(ins['zones'])=='95a9686b4389da4aaaa8c7c5e1b90ae326b694838486014003a254cc3b467f45'
ds={k:gdal.Open(str(ins[k])) for k in ['landscape','zones','landuse','gh','polygon_ids','class_candidates']}
ld=ds['landscape'];gt=ld.GetGeoTransform();w,h=ld.RasterXSize,ld.RasterYSize
srs=ld.GetSpatialRef().Clone();srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
for d in ds.values(): assert (d.RasterXSize,d.RasterYSize,d.GetGeoTransform(),d.GetSpatialRef().GetAuthorityCode(None))==(w,h,gt,'32654')
fine=ld.GetRasterBand(3).ReadAsArray();valid=fine!=65535; assert valid.sum()==167245
z=ds['zones'].ReadAsArray().astype(int); lu=ds['landuse'].ReadAsArray()
known=valid&(lu!=-9999);assert known.sum()==167114
ab,abc,cc=ds['gh'].ReadAsArray();ab=np.where(valid,ab,0);abc=np.where(valid,abc,0);cc=np.where(valid,cc,0);assert np.allclose(ab+cc,abc,atol=1e-8);assert np.all((abc>=0)&(abc<=100.00000001))
pid50,pid75=ds['polygon_ids'].ReadAsArray().astype(int);cl50,cl75=ds['class_candidates'].ReadAsArray().astype(int)
assert len(np.unique(pid50[valid]))==7255 and len(np.unique(pid75[valid]))==7264
# New municipality attribution only; use H27 polygons, not 2026 proxy or regenerated H27 classes.
d=ogr.Open(str(ins['landuse_vector']));l=d.GetLayer(0);assert l.GetFeatureCount()==12198
src=l.GetSpatialRef().Clone();src.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
tr=osr.CoordinateTransformation(src,srs)
mem=ogr.GetDriverByName('Memory').CreateDataSource(''); ml=mem.CreateLayer('city',srs,ogr.wkbUnknown);ml.CreateField(ogr.FieldDefn('city',ogr.OFTInteger))
cities=[14205,14207,14215,14321];counts=collections.Counter()
for f in l:
 code=14000+f.GetField('city_cd');assert code in cities
 g=f.GetGeometryRef().Clone();g.Transform(tr);assert g.IsValid()
 of=ogr.Feature(ml.GetLayerDefn());of.SetField('city',code);of.SetGeometry(g);ml.CreateFeature(of);counts[code]+=1
masks=[]
for city in cities:
 ml.SetAttributeFilter(f'city = {city}')
 rd=gdal.GetDriverByName('MEM').Create('',w,h,1,gdal.GDT_Byte);rd.SetGeoTransform(gt);rd.SetProjection(srs.ExportToWkt());gdal.RasterizeLayer(rd,[1],ml,burn_values=[1]);masks.append(rd.ReadAsArray().astype(bool))
stack=np.stack(masks);n=stack.sum(0);city=np.where(valid&(n==1),np.asarray(cities)[stack.argmax(0)],0)
# independently preserve unique source city only; outside or ambiguously intersected cells are not imputed.
validf=valid.ravel();vindex=np.flatnonzero(validf);zv=z.ravel()[vindex];fv=fine.ravel()[vindex];lv=lu.ravel()[vindex];cv=city.ravel()[vindex]
abv=ab.ravel()[vindex];abcv=abc.ravel()[vindex];ccv=cc.ravel()[vindex];remain=100.-abcv
assert np.min(remain)>-1e-9
labels={int(r['diagnostic_code']):r['label'] for r in csv.DictReader(open(ins['class_legend'],encoding='utf-8-sig'))}
b={r['value_id']:r for r in csv.DictReader(open(ins['baseline'],encoding='utf-8-sig'))}
out=Path(c['output']);out.mkdir(exist_ok=False)
def writecsv(file,rows):
 rows=list(rows);assert rows
 with (out/file).open('x',encoding='utf-8-sig',newline='') as f:wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
def dump(file,obj):(out/file).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def values_for(case):
 rs=[b[k] for k in case['ids']]
 assert all(x['unit']=='JPY/m2/year' for x in rs)
 coef=np.full(len(vindex),np.nan)
 ind=case['indicator']
 if ind in ('PR-01','PR-04'):coef[:]=float(rs[0]['value'])
 elif ind=='PR-02':
  assert len(rs)==4
  for x in rs:coef[cv==int(x['region_code'])]=float(x['value'])
 else:
  assert rs[0]['region_name']=='藤沢市'
  coef[cv==14205]=float(rs[0]['value'])
 return coef
def group_series(case,area,coef,series,keys,pclass=None):
 uq,inv=np.unique(keys,return_inverse=True,axis=0);inv=inv.ravel()
 amount=np.where(np.isfinite(coef),area*coef,0.); covered=np.where(np.isfinite(coef),area,0.)
 a=np.bincount(inv,weights=area); b=np.bincount(inv,weights=covered); val=np.bincount(inv,weights=amount)
 rows=[]
 for i,k in enumerate(uq):
  if a[i]<=1e-9:continue
  k=np.atleast_1d(k)
  d={'scenario':case['id'],'indicator':case['indicator'],'series':series,'unit_id':str(int(k[0])),'landscape_code':str(int(k[1])) if len(k)>1 else '', 'landscape_label':labels.get(int(k[1]),'') if len(k)>1 else '', 'eligible_m2':a[i],'coefficient_covered_m2':b[i], 'missing_coefficient_m2':max(0.,a[i]-b[i]),'conditional_JPY_year':val[i] if b[i]>0 else '', 'status':case['status']}
  rows.append(d)
 return rows,float(a.sum()),float(b.sum()),float(val.sum())
zkey=zv[:,None];classkey=fv.copy();p50=pid50.ravel()[vindex];p75=pid75.ravel()[vindex]
p50key=np.stack([p50,cl50.ravel()[vindex]],axis=1);p75key=np.stack([p75,cl75.ravel()[vindex]],axis=1)
summary=[];allrows=collections.defaultdict(list);diagrows=[];maparrays=[];mapnames=[]
for case in c['scenarios']:
 ind=case['indicator'];mask=np.isin(lv,c['functional_codes'][ind]);area=abv if ind=='PR-04' else remain*mask
 orig=abv if ind=='PR-04' else 100.*mask
 coef=values_for(case);clkey=np.full(len(vindex),160) if ind=='PR-04' else classkey
 outkey=np.stack([zv,clkey],axis=1);ckey=clkey[:,None]
 result=[]
 for name,keys in [('Z03',zkey),('Z03_class16',outkey),('class16',ckey),('GH50_polygon',p50key),('GH75_polygon',p75key),('municipality_H27',cv[:,None])]:
  rows,a,b_,v=group_series(case,area,coef,name,keys);allrows[name].extend(rows);result.append((name,a,b_,v))
 expected=[float(area.sum()),float(area[np.isfinite(coef)].sum()),float(np.nansum(area*coef))]
 assert all(np.allclose(r[1:],expected,rtol=1e-10,atol=1e-5) for r in result)
 summary.append({'scenario':case['id'],'indicator':ind,'status':case['status'],'year':case['year'],'coefficient_ids':case['ids'],'gross_H27_or_AB_m2':float(orig.sum()),'eligible_m2':expected[0],'GH_ABC_excluded_m2':float(orig.sum()-area.sum()),'covered_m2':expected[1],'missing_m2':expected[0]-expected[1],'conditional_JPY_year':expected[2]})
 if case['id'] in ['PR01_Forest2024','PR02_Paddy2015','PR03_FieldLegacy','PR04_GH_standard','PR05_CommerceLegacy','PR06_IndustryLegacy']:
  arr=np.full(w*h,-9999.,dtype=np.float64);arr[vindex]=area;maparrays.append(arr.reshape(h,w));mapnames.append(ind+'_eligible_m2')
  arr=np.full(w*h,-9999.,dtype=np.float64);ok=(area>0)&np.isfinite(coef);arr[vindex[ok]]=area[ok]*coef[ok];maparrays.append(arr.reshape(h,w));mapnames.append(ind+'_conditional_JPY_year_where_supported')
 # record missing coefficient by geography, including city 0
 print(case['id'],round(expected[0]/10000,4),round(expected[1]/10000,4),round(expected[2],2),flush=True)
for name,rows in allrows.items():writecsv(name+'_PR_PRIVATE.csv',rows)
writecsv('scenario_summary_PRIVATE.csv',[{**r,'coefficient_ids':';'.join(r['coefficient_ids'])} for r in summary])
# Extra function contrasts (not evaluations) for mixed facilities, abandonment, and farm land.
function_rows=[]
for code in sorted(np.unique(lv)):
 mask=lv==code
 for clas in sorted(np.unique(fv[mask])):
  s=mask&(fv==clas)
  function_rows.append({'H27_code':int(code),'Fine15_code':int(clas),'Fine15_label':labels[int(clas)],'center_cells':int(s.sum()),'H27_center_m2':float(s.sum()*100),'GH_ABC_overlap_cell_m2':float(abcv[s].sum()),'non_GH_m2':float(remain[s].sum())})
writecsv('H27_Fine15_function_crosswalk_PRIVATE.csv',function_rows)
# private rasters: city with 0 unknown, functional denominator and indicator-specific conditional output; no all-PR mosaic.
drv=gdal.GetDriverByName('GTiff')
def raster(fn,bands,names,typ,nd):
 t=drv.Create(str(out/fn),w,h,len(bands),typ,options=['COMPRESS=DEFLATE','TILED=YES']);t.SetGeoTransform(gt);t.SetProjection(srs.ExportToWkt())
 for i,(a,name) in enumerate(zip(bands,names),1):
  bb=t.GetRasterBand(i);bb.SetNoDataValue(nd);bb.SetDescription(name);bb.WriteArray(a)
 t.FlushCache();t=None
 rr=gdal.Open(str(out/fn));assert rr.RasterCount==len(bands)
 for i,a in enumerate(bands,1):assert np.allclose(rr.GetRasterBand(i).ReadAsArray(),a,atol=1e-8)
raster('H27_municipality_center_PRIVATE.tif',[np.where(valid,city,-9999)],['H27_source_city_code_zero_unknown'],gdal.GDT_Int32,-9999)
raster('PR_denominator_and_proxy_PRIVATE.tif',maparrays,mapnames,gdal.GDT_Float64,-9999.)
metrics={'valid_cells':int(valid.sum()),'H27_known_cells':int(known.sum()),'H27_missing_cells':int((valid&~known).sum()),'H27_unique_city_in_known_cells':int((known&(n==1)).sum()),'H27_city_overlap_known_cells':int((known&(n>1)).sum()),'H27_city_missing_known_cells':int((known&(n==0)).sum()),'gh_AB_m2':float(abv.sum()),'gh_ABC_m2':float(abcv.sum()),'gh_C_increment_held_m2':float(ccv.sum()),'valid_h27_forest_m2':float(np.isin(lv,c['functional_codes']['PR-01']).sum()*100),'valid_paddy_m2':float(np.isin(lv,c['functional_codes']['PR-02']).sum()*100),'valid_farmfacility_H27_m2':float(np.isin(lv,[22000,22001,22002]).sum()*100),'GH_ABC_overlap_farmfacility_m2':float(abcv[np.isin(lv,[22000,22001,22002])].sum()),'valid_school_welfare_H27_m2':float(np.count_nonzero(lv==21300)*100),'valid_mixed_commerce_H27_m2':float(np.count_nonzero(np.isin(lv,[20300,21100]))*100),'abandoned_H27_m2':float(np.count_nonzero(np.isin(lv,[10701,10702]))*100),'series_conservation_pass':True,'raster_readback_pass':True,'counts_by_series':{k:len(v) for k,v in allrows.items()},'source_city_feature_counts':dict(counts)}
dump('summary_PRIVATE.json',{'metrics':metrics,'scenarios':summary,'limitations':c['source_notes']+[c['overlap'],c['no_total']]})
dump('validation.json',{'input_hashes_unchanged':all(sha(x)==m['inputs'][k]['sha256'] for k,x in ins.items()),'A02_member_sha_match':True,'base_grid_match':True,'H27_coverage_matches_prior_audit':True,'series_conservation_all_9_scenarios':True,'raster_readback_pass':True,'formal_approval':False})
print(json.dumps(metrics,ensure_ascii=False),flush=True)
