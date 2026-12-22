"""LIT A04 diagnostic, original K14 outputs reused; new A02 poly and GFA allocation."""
import csv, json, hashlib, sys, zipfile, io, time, bisect, collections, math
from pathlib import Path
import numpy as np
from osgeo import ogr,osr,gdal
gdal.UseExceptions(); ogr.UseExceptions()
root=Path(sys.argv[1]); c=json.loads((root/'config.json').read_text()); p={k:Path(v) for k,v in c['inputs'].items()}
def dig(path):return {'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
manifest={'stage':c['stage'],'version':c['version'],'code':dig(Path(__file__)),'config':dig(root/'config.json'),'inputs':{k:dig(v) for k,v in p.items()},'environment':{'python':sys.version,'gdal':gdal.VersionInfo(),'numpy':np.__version__},'reuse':['K14 Z03 forest/paddy/household results','K18r office total and K18u candidate coefficients','A02 fixed grid and polygon IDs','A03 input land geometry'],'new':['exact H27 polygon-cell overlap for forest/paddy candidate','building use-size-m2 allocation for candidate sites','independent conservation and K14 comparison'],'hold':['EN03 new polygon allocation without original census geometries','K19 household coefficient arithmetic mismatch','EN04 fuel CO2 and formal approval']}
(root/'INPUT_MANIFEST.json').open('x').write(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
out=Path(c['output']);out.mkdir(exist_ok=False)
def writecsv(path,rows,fields=None):
 with (out/path).open('x',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows)
def readzip(z,f):return csv.DictReader(io.StringIO(z.read(f).decode('utf-8-sig')))
with zipfile.ZipFile(p['k14']) as z:
 legacy=json.loads(z.read('ES-K14/ES-K14_legacy_sink.json'));nid=json.loads(z.read('ES-K14/ES-K14_nid2026.json'))
 # Store exact existing output, no re-evaluation of its geography.
 (out/'K14_Z03_ENVIRONMENT_REUSE_PRIVATE.csv').write_bytes(z.read('ES-K14/Z03_ENVIRONMENT.csv'))
 (out/'K14_Z03_EN01_EN02_EN03_REUSE_PRIVATE.json').write_text(json.dumps({'legacy':{k:{i:v[i] for i in ['EN-01','EN-02','EN-03','EN-04']} for k,v in legacy['zones'].items()},'nid2026_EN02':{k:v['EN-02'] for k,v in nid['zones'].items()}},ensure_ascii=False,indent=2))
with zipfile.ZipFile(p['k18r']) as z: oldoffice={int(r['zone']):float(r['private_office_gfa_m2']) for r in readzip(z,'Z03_private_office_stock_by_zone.csv')}
with zipfile.ZipFile(p['k18u']) as z:
 gate={int(r['h27_code']):r for r in readzip(z,'ES-K18u/h27_decc_application_gate.csv')}
 coeff={(r['use_label'],r['area_class'],r['metric']):r for r in readzip(z,'ES-K18u/coefficient_registry_candidate.csv') if r['sector']=='nonresidential'}
base={r['value_id']:r for r in csv.DictReader(p['baseline'].open(encoding='utf-8-sig'))}
def factor(id,unit):
 r=base[id];assert r['unit']==unit;return float(r['value'])
id_f,id_p=legacy['metrics']['EN-01']['value_ids']; id_f=next(x for x in (id_f,id_p) if base[x]['applicability']=='forest');id_p=next(x for x in legacy['metrics']['EN-01']['value_ids'] if base[x]['applicability']=='paddy')
sf,sp=factor(id_f,'t-C/m2'),factor(id_p,'t-C/m2')
sk=factor(legacy['metrics']['EN-02']['value_ids'][0],'t-CO2/m2/year'); sn=factor(nid['metrics']['EN-02']['value_ids'][0],'t-CO2/m2/year')
hc=factor(legacy['metrics']['EN-03']['value_ids'][0],'t-CO2/household/year')
print('REUSE legacy K14 household arithmetic product check',legacy['metrics']['EN-03']['activity_basis']['eligible']*hc,legacy['metrics']['EN-03']['value'],flush=True)
assert np.isclose(legacy['metrics']['EN-03']['activity_basis']['eligible']*hc,legacy['metrics']['EN-03']['value'],rtol=0,atol=1e-6)
ds={k:gdal.Open(str(p[k])) for k in ['landscape','zones','polygon_ids','class_candidates']}
d=ds['landscape'];w,h=d.RasterXSize,d.RasterYSize;gt=d.GetGeoTransform()
for x in ds.values():assert (x.RasterXSize,x.RasterYSize,x.GetGeoTransform(),x.GetSpatialRef().GetAuthorityCode(None))==(w,h,gt,'32654')
fine=d.GetRasterBand(3).ReadAsArray(); valid=fine!=65535;assert valid.sum()==167245
zones=ds['zones'].ReadAsArray();pid=ds['polygon_ids'].ReadAsArray();cls=ds['class_candidates'].ReadAsArray()
assert (pid[:,valid]>0).all()
def rect(x,y):
 a=gt[0]+x*10;b=gt[3]-y*10
 ring=ogr.Geometry(ogr.wkbLinearRing)
 for t in [(a,b),(a+10,b),(a+10,b-10),(a,b-10),(a,b)]:ring.AddPoint_2D(*t)
 g=ogr.Geometry(ogr.wkbPolygon);g.AddGeometry(ring);return g
def bounds(g):
 a,b,c,d=g.GetEnvelope()
 return max(0,math.floor((a-gt[0])/10)),min(w-1,math.floor((b-gt[0])/10)),max(0,math.floor((gt[3]-d)/10)),min(h-1,math.floor((gt[3]-c)/10))
def getlayer(path):
 s=ogr.Open(str(path));l=s.GetLayer();src=l.GetSpatialRef().Clone();src.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);dst=osr.SpatialReference();dst.ImportFromEPSG(32654);dst.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
 return s,l,osr.CoordinateTransformation(src,dst)
def project(f,tr):
 g=f.GetGeometryRef()
 if g is None or g.IsEmpty():return None
 g=g.Clone();g.Transform(tr)
 if not g.IsValid():g=g.MakeValid()
 if g.IsEmpty() or g.GetArea()<=0:return None
 return g
# Land bounding-box index; shared area removed from BOTH record allocations.
s,l,tr=getlayer(p['land']); geoms=[]; codes=[]; idx=collections.defaultdict(list); targets=set()
for f in l:
 g=project(f,tr)
 if g is None:continue
 code=int(f.GetField('LUSEH27')); n=len(geoms);geoms.append(g);codes.append(code)
 x0,x1,y0,y1=bounds(g)
 for y in range(y0,y1+1):
  for x in range(x0,x1+1):
   if valid[y,x]:
    i=y*w+x;idx[i].append(n)
    if code in c['forest']+c['paddy']:targets.add(i)
print('land projected',len(geoms),'candidate cells',len(targets),flush=True)
forest=np.zeros((h,w));paddy=forest.copy();overlap=0.
for i in sorted(targets):
 y,x=divmod(i,w);cell=rect(x,y);fr=[]
 for n in idx[i]:
  g=geoms[n]
  if not g.Intersects(cell):continue
  gg=g.Intersection(cell)
  if gg is not None and not gg.IsEmpty() and gg.GetArea()>0:fr.append((codes[n],gg))
 for j,(co,gg) in enumerate(fr):
  if co not in c['forest']+c['paddy']:continue
  cleaned=gg.Clone()
  for k,(_,other) in enumerate(fr):
   if k!=j and not cleaned.IsEmpty() and cleaned.Intersects(other):cleaned=cleaned.Difference(other)
  area=cleaned.GetArea() if not cleaned.IsEmpty() else 0.;overlap+=gg.GetArea()-area
  (forest if co in c['forest'] else paddy)[y,x]+=area
assert np.max(forest+paddy)<=100+1e-6
stock=forest*sf+paddy*sp; sink0=forest*sk; sink1=forest*sn
print('land allocation',forest.sum(),paddy.sum(),'stock',stock.sum(),'removed target record overlap',overlap,flush=True)
# Building allocated fraction by available projected ROI geometry. No building count -> households.
s,l,tr=getlayer(p['buildings']);stock_rows=collections.defaultdict(lambda:np.zeros(2));gfa_total=np.zeros((h,w)); gfa_candidate=np.zeros((h,w));gfa_covered=np.zeros((h,w));energy=np.zeros((3,h,w));electric=energy.copy()
invalid=[];records=0;gfa_attr_sum=0.;bycode=collections.defaultdict(float);stock_tot=collections.defaultdict(float)
rank={'q1':0,'median':1,'q3':2}
for f in l:
 records+=1; g=project(f,tr)
 code=f.GetField('ITEM001');gfa=f.GetField('ITEM011')
 if g is None or gfa is None or not math.isfinite(gfa) or gfa<=0 or code is None:
  invalid.append({'fid':f.GetFID(),'use':code,'gfa':gfa,'status':'missing_geometry_or_nonpositive_GFA'});continue
 code=int(code);gfa=float(gfa);gfa_attr_sum+=gfa;full=g.GetArea()
 sz=c['size_classes'][bisect.bisect_left(c['size_upper_m2'],gfa)]
 row=gate.get(code,{});mapping=row.get('decc_use_candidate','')
 eligible=row.get('source_mapping_status')=='candidate'
 # Explicit conservative subset for conditional sensitivity, never automatically accepted.
 possible=eligible and code not in [62,110] and '|' not in mapping
 ce=coeff.get((mapping,sz,'primary_energy'),{});el=coeff.get((mapping,sz,'electricity'),{})
 assert not ce or ce['unit']=='MJ/m2/year'
 assert not el or el['unit']=='kWh/m2/year'
 ready=possible and ce.get('status')=='research_candidate_not_approved' and el.get('status')=='research_candidate_not_approved' and all(ce.get(k) and el.get(k) for k in rank)
 if ready:
  e=np.array([float(ce[k]) for k in rank]); ee=np.array([float(el[k]) for k in rank])
 x0,x1,y0,y1=bounds(g); distributed=0.
 for y in range(y0,y1+1):
  for x in range(x0,x1+1):
   if not valid[y,x]:continue
   cell=rect(x,y)
   if not g.Intersects(cell):continue
   gg=g.Intersection(cell);a=gg.GetArea() if gg and not gg.IsEmpty() else 0.
   if a<=0:continue
   q=gfa*a/full;distributed+=q;gfa_total[y,x]+=q
   if eligible:gfa_candidate[y,x]+=q
   if ready:gfa_covered[y,x]+=q;energy[:,y,x]+=q*e;electric[:,y,x]+=q*ee
   key=(int(zones[y,x]),int(pid[0,y,x]),int(pid[1,y,x]),int(cls[0,y,x]),int(cls[1,y,x]),code,sz,mapping,ce.get('coefficient_id','') if ready else '',el.get('coefficient_id','') if ready else '', 'conditional_only' if ready else ('candidate_hold' if eligible else 'not_applicable_or_unmapped'))
   stock_rows[key]+=np.array([q,a])
 assert distributed<=gfa+max(1e-6,gfa*1e-8),(f.GetFID(),distributed,gfa)
 bycode[code]+=distributed
print('building',records,'gfa total',gfa_total.sum(),'candidate',gfa_candidate.sum(),'conditional',gfa_covered.sum(),flush=True)
assert np.isclose(sum(bycode.values()),gfa_total.sum())
# Use-size detail per combination of independently preserved zone and polygon IDs. IDs are crosswalk, not polygons split physically.
detail=[]
for k,(q,a) in sorted(stock_rows.items()):
 z,p50,p75,c50,c75,code,sz,mapping,ec,lc,status=k
 detail.append(dict(zone=z,GH50_pid=p50,GH75_pid=p75,GH50_class=c50,GH75_class=c75,h27_code=code,size_class=sz,decc_candidate=mapping,gfa_m2=q,footprint_m2=a,primary_candidate_id=ec,electricity_candidate_id=lc,status=status))
writecsv('GFA_use_size_dual_series_PRIVATE.csv', detail)
writecsv('GFA_invalid_records_PRIVATE.csv',invalid,fields=['fid','use','gfa','status'])
assert np.isclose(sum(r['gfa_m2'] for r in detail),gfa_total.sum())
bands=[forest,paddy,stock,sink0,sink1,gfa_total,gfa_candidate,gfa_covered,*energy,*electric]
band_names=['forest_m2','paddy_m2','EN01_t_C','EN02_legacy_t_CO2_year','EN02_NID2024_t_CO2_year','GFA_all_m2','GFA_crosswalk_candidate_m2','GFA_numeric_conditional_m2','EN04_primary_Q1_MJ_year','EN04_primary_median_MJ_year','EN04_primary_Q3_MJ_year','EN04_electric_Q1_kWh_year','EN04_electric_median_kWh_year','EN04_electric_Q3_kWh_year']
def agg(name,ids,cl=None):
 v=ids[valid,None] if cl is None else np.stack([ids[valid],cl[valid]],axis=1)
 unique,inv=np.unique(v,axis=0,return_inverse=True);inv=inv.ravel()
 sums=[np.bincount(inv,weights=b[valid]) for b in bands]
 for b,u in zip(bands,sums):assert np.isclose(b.sum(),u.sum(),atol=1e-6)
 rows=[]
 for i,k in enumerate(unique):
  r={'series':name,'unit_id':int(k[0]),'class':int(k[1]) if len(k)>1 else ''}
  for bn,a in zip(band_names,sums):r[bn]=float(a[i])
  # 0 for physical quantities; energy undefined if no applicable allocated GFA.
  if r['GFA_numeric_conditional_m2']<=0:
   for key in band_names[8:]:r[key]=''
  rows.append(r)
 writecsv(name+'_EN_PRIVATE.csv',rows);return rows
zrows=agg('Z03',zones); agg('GH50_polygon',pid[0],cls[0]);agg('GH75_polygon',pid[1],cls[1]);agg('Z03_Fine15',zones,fine);agg('Z03_GH50_class16',zones,cls[0]);agg('Z03_GH75_class16',zones,cls[1])
# Save new scientific diagnostic only. Existing Z03 archival results remain authoritative.
r=gdal.GetDriverByName('GTiff').Create(str(out/'EN_cell_diagnostic_PRIVATE.tif'),w,h,len(bands),gdal.GDT_Float64,options=['COMPRESS=DEFLATE','TILED=YES'])
r.SetGeoTransform(gt);r.SetProjection(d.GetProjection())
for i,(b,n) in enumerate(zip(bands,band_names),1):
 rb=r.GetRasterBand(i);rb.SetNoDataValue(-9999.);rb.SetDescription(n); mask=valid if i<=8 else valid&(gfa_covered>0);rb.WriteArray(np.where(mask,b,-9999.))
r.FlushCache();r=None;r=gdal.Open(str(out/'EN_cell_diagnostic_PRIVATE.tif'))
for i,b in enumerate(bands,1):assert np.array_equal(r.GetRasterBand(i).ReadAsArray(),np.where(valid if i<=8 else valid&(gfa_covered>0),b,-9999.))
cmp=[]
for q in zrows:
 z=q['unit_id'];o=legacy['zones'][str(z)];of=oldoffice.get(z,0);new_of=sum(v[0] for k,v in stock_rows.items() if k[0]==z and k[5]==61)
 cmp.append({'zone':z,'K14_stock_t_C':o['EN-01']['value'],'new_stock_t_C':q['EN01_t_C'],'K14_forest_m2':o['EN-02']['eligible_m2'],'new_forest_m2':q['forest_m2'],'K18r_office_GFA_m2':of,'new_office_GFA_m2':new_of})
writecsv('K14_K18r_comparison_PRIVATE.csv',cmp)
summary={'legacy_reuse':{k:legacy['metrics'][k]['value'] for k in ['EN-01','EN-02','EN-03','EN-04']},'legacy_nid_EN02':nid['metrics']['EN-02']['value'],'legacy_households':legacy['metrics']['EN-03']['activity_basis']['eligible'],'legacy_forest_m2':legacy['metrics']['EN-02']['eligible_m2'],'legacy_paddy_m2':legacy['metrics']['EN-01']['eligible_m2']-legacy['metrics']['EN-02']['eligible_m2'],'legacy_office_gfa_m2':sum(oldoffice.values()),'new':{n:float(b.sum()) for n,b in zip(band_names,bands)},'new_office_gfa_m2':bycode[61],'new_building_records':records,'invalid_or_nonpositive_gfa_records':len(invalid),'primary_covered_share_candidate':float(gfa_covered.sum()/gfa_candidate.sum()),'land_target_overlap_removed_record_m2':overlap,'building_GFA_by_code':bycode,'six_aggregation_paths':'pass','raster_readback':'pass','K19_household_scope':'K14 archived household scalar multiply matches; official linked arithmetic mismatch not resolved, diagnostic only; no polygon allocation','status':'diagnostic; no formal coefficients or CO2 from EN04; Z03 legacy retained'}
(out/'SUMMARY_PRIVATE.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
assert all(dig(v)==manifest['inputs'][k] for k,v in p.items())
print(json.dumps(summary,ensure_ascii=False),flush=True)
