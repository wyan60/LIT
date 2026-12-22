"""A08: new spatial allocation of K14-compatible main-household counts, and electricity-only conditional emissions using A04 energy raster. No upstream recomputation."""
from pathlib import Path
import csv,json,sys,hashlib,collections,math,os
from osgeo import gdal,ogr,osr
import numpy as np
gdal.UseExceptions();ogr.UseExceptions()
root=Path(sys.argv[1]); c=json.loads((root/'config.json').read_text()); p={k:Path(v)for k,v in c['inputs'].items()}
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
m=json.loads((root/'INPUT_MANIFEST.json').read_text());assert m['code_sha256']==sha(__file__) and m['config_sha256']==sha(root/'config.json')
for k,v in p.items():assert m['inputs'][k]['sha256']==sha(v),k
out=Path(c['output']);out.mkdir(exist_ok=False)
def savecsv(fn,rows):
 with (out/fn).open('x',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def read_raster(k):return gdal.Open(str(p[k]))
ds={k:read_raster(k) for k in ['landscape','zones','pid','classes','a04']}
d=ds['landscape']; w,h=d.RasterXSize,d.RasterYSize; gt=d.GetGeoTransform()
assert gt[1]==10 and gt[5]==-10 and gt[2]==gt[4]==0
srs=d.GetSpatialRef();srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
for x in ds.values():assert (x.RasterXSize,x.RasterYSize,x.GetGeoTransform(),x.GetSpatialRef().GetAuthorityCode(None))==(w,h,gt,'32654')
fine=d.GetRasterBand(3).ReadAsArray(); valid=fine!=65535;assert valid.sum()==167245
z=ds['zones'].ReadAsArray();p50,p75=ds['pid'].ReadAsArray();cl50,cl75=ds['classes'].ReadAsArray()
census=list(csv.reader(p['census'].open(encoding='cp932')))
assert '第8表' in census[1][1] and '総数（住宅の建て方）'==census[4][11]
r=[a for a in census[5:] if a[1] in c['municipalities'] and a[3] in ['2','3']]
leaf={a[1]+a[2]:a for a in r if a[3]=='3' or not any(b[1]==a[1] and b[3]=='3' and b[2].startswith(a[2]) for b in r)}
assert len(leaf)==471
for k,v in c['municipalities'].items():
 assert sum(int(a[11]) for a in leaf.values() if a[1]==k and a[11].isdigit())==v
# Boundary parts grouped by exact KEY_CODE, no clipping before denominator.
bds=ogr.Open('/vsizip/'+str(p['boundary'].resolve()));bl=bds.GetLayer(0);src=bl.GetSpatialRef().Clone();src.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
tr=osr.CoordinateTransformation(src,srs)
parts=collections.defaultdict(list);invalid=0
for feat in bl:
 k=feat.GetField('KEY_CODE')
 if k[:5] not in c['municipalities']:continue
 assert k in leaf,k
 g=feat.GetGeometryRef().Clone();g.Transform(tr)
 if not g.IsValid():g=g.MakeValid();invalid+=1
 assert g.GetArea()>0,k
 parts[k].append(g)
assert set(parts)==set(leaf)
def union(geoms):
 g=geoms[0].Clone()
 for q in geoms[1:]:g=g.Union(q)
 return g
geoms={k:union(v)for k,v in parts.items()}
assert all(g.IsValid() and g.GetArea()>0 for g in geoms.values())
# Privacy mergers from both source rows; keep exact recipients and union rather than impute.
suppressed={k:a[1]+a[5] for k,a in leaf.items() if a[11]=='X'}
assert len(suppressed)==3
groups=[]
for k,a in leaf.items():
 if k in suppressed:continue
 members=[k]+[s for s,t in suppressed.items()if t==k]
 if len(members)>1:
  assert set(a[6].split(';'))=={leaf[s][2] for s in members[1:]},(a,members)
 val=0 if a[11]=='-' else int(a[11])
 groups.append((k,members,val,union([geoms[i]for i in members])))
assert len(groups)==468 and sum(g[2] for g in groups)==sum(c['municipalities'].values())
# Rasterize center and boundary for interior/edge optimization; exact GEOS intersection for all boundary cells.
def raster_geom(g,all_touched=False):
 mem=ogr.GetDriverByName('Memory').CreateDataSource('');l=mem.CreateLayer('g',srs,ogr.wkbUnknown)
 f=ogr.Feature(l.GetLayerDefn());f.SetGeometry(g);l.CreateFeature(f)
 rd=gdal.GetDriverByName('MEM').Create('',w,h,1,gdal.GDT_Byte);rd.SetGeoTransform(gt);rd.SetProjection(srs.ExportToWkt())
 opt=['ALL_TOUCHED=TRUE']if all_touched else []
 gdal.RasterizeLayer(rd,[1],l,burn_values=[1],options=opt)
 return rd.ReadAsArray().astype(bool)
def cell(y,x):
 a=gt[0]+10*x;b=gt[3]-10*y
 ring=ogr.Geometry(ogr.wkbLinearRing)
 for q in [(a,b),(a+10,b),(a+10,b-10),(a,b-10),(a,b)]:ring.AddPoint_2D(*q)
 g=ogr.Geometry(ogr.wkbPolygon);g.AddGeometry(ring);return g
hh=np.zeros((h,w));cover=hh.copy();group_rows=[];edge=0
minx,maxx,miny,maxy=gt[0],gt[0]+w*10,gt[3]-h*10,gt[3]
for k,mem,n,g in groups:
 a,b,e,f=g.GetEnvelope()
 if b<minx or a>maxx or f<miny or e>maxy:continue
 full=g.GetArea();center=raster_geom(g)&valid
 # ALL_TOUCHED polygon acts as conservative gate; boundary raster catches partially occupied center cells.
 touch=raster_geom(g,True)&valid
 boundary=raster_geom(g.Boundary(),True)&valid
 ed=touch&(~center|boundary)
 interior=center&~boundary
 area=np.where(interior,100.,0.)
 for y,x in zip(*np.nonzero(ed)):
  area[y,x]=g.Intersection(cell(int(y),int(x))).GetArea()
 edge+=int(ed.sum())
 if area.sum()<=0:continue
 assert area.min()>=0 and area.max()<=100.000001 and area.sum()<=full+1e-5
 cover+=area;hh+=area*(n/full)
 group_rows.append({'census_key':k,'merged_members':'|'.join(mem),'source_main_households':n,'full_area_m2':full,'roi_overlap_m2':float(area.sum()),'allocated_households':float(area.sum()*n/full)})
print('groups intersect',len(group_rows),'edge cells',edge,'households',hh.sum(),'cover',cover.sum(),'max gap',float(np.max(np.abs(cover[valid]-100))),flush=True)
# Compare each archived Z03 and independently verify full area coverage.
old={}
for row in csv.DictReader(p['k14'].open(encoding='utf-8-sig')):
 if row['item_id']=='EN-03' and row['value']:
  old[int(row['zone'])]=json.loads(row['activity_basis_json'])['eligible']
compare=[]
for k,v in old.items():
 new=float(hh[valid&(z==k)].sum())
 compare.append({'zone':k,'K14_households':v,'A08_households':new,'delta':new-v})
max_delta=max(abs(r['delta'])for r in compare)
print('K14 max zone delta',max_delta,'total',sum(old.values()),flush=True)
# Strict no replacement unless numerically reproduced; if not, fail and preserve diagnostics.
assert len(group_rows)==31 and np.max(np.abs(cover[valid]-100))<1e-4,(len(group_rows),float(np.max(np.abs(cover[valid]-100))))
assert max_delta<1e-4,compare
savecsv('census_group_overlap_PRIVATE.csv',group_rows);savecsv('K14_zone_readback_PRIVATE.csv',compare)
# EN04: use only existing conditional electricity dataset and FY2015 supplier scenario.
s=p['electric_factor_txt'].read_text();assert any('東京電力エナジーパートナー' in line and '0.500' in line for line in s.splitlines())
a04=ds['a04'];assert a04.GetRasterBand(8).GetDescription()=='GFA_numeric_conditional_m2'
gfa=a04.GetRasterBand(8).ReadAsArray()
elec=np.stack([a04.GetRasterBand(i).ReadAsArray() for i in [12,13,14]])
assert a04.GetRasterBand(13).GetDescription()=='EN04_electric_median_kWh_year'
supported=valid&(gfa>0)
assert (elec[:,supported]>=0).all()
co2=np.where(supported,elec*c['electric_scenario_kg_per_kWh']/1000,0.)
hhco2=hh*c['household_factor_tonne']
arrays=[hh,hhco2,gfa,*co2]; masks=[valid,valid,valid,*([supported]*3)]
labels=['EN03_main_households_2015_area_weighted','EN03_CO2_t_year_2023_factor','EN04_eligible_conditional_GFA_m2','EN04_electric_CO2_Q1_t_year_FY2015_supplier_scenario','EN04_electric_CO2_median_t_year_FY2015_supplier_scenario','EN04_electric_CO2_Q3_t_year_FY2015_supplier_scenario']
keys={'Z03':z[valid,None], 'Z03_Fine15':np.stack([z[valid],fine[valid]],1),'GH50_polygon':np.stack([p50[valid],cl50[valid]],1),'GH75_polygon':np.stack([p75[valid],cl75[valid]],1),'Z03_GH50_class16':np.stack([z[valid],cl50[valid]],1),'Z03_GH75_class16':np.stack([z[valid],cl75[valid]],1)}
expected=[float(a[mask].sum())for a,mask in zip(arrays,masks)]
checks=[]
for name,keys_ in keys.items():
 uq,inv=np.unique(keys_,axis=0,return_inverse=True);inv=inv.ravel()
 vals=[np.bincount(inv,weights=np.where(mask[valid],a[valid],0.))for a,mask in zip(arrays,masks)]
 assert np.allclose([a.sum()for a in vals],expected,rtol=1e-10,atol=1e-6)
 rr=[]
 for i,k in enumerate(uq):
  row={'series':name,'unit_id':int(k[0]),'class':int(k[1]) if len(k)>1 else ''}
  for j,l in enumerate(labels):row[l]=float(vals[j][i]) if j<3 or vals[2][i]>0 else ''
  rr.append(row)
 savecsv(name+'_EN_increment_PRIVATE.csv',rr);checks.append({'series':name,'groups':len(rr),'conservation':True})
fn=out/'EN03_EN04_increment_PRIVATE.tif';dsout=gdal.GetDriverByName('GTiff').Create(str(fn),w,h,len(labels),gdal.GDT_Float64,options=['COMPRESS=DEFLATE','TILED=YES'])
dsout.SetGeoTransform(gt);dsout.SetProjection(d.GetProjection())
rasters=[np.where(mask,a,-9999.)for a,mask in zip(arrays,masks)]
for i,(a,l)in enumerate(zip(rasters,labels),1):
 b=dsout.GetRasterBand(i);b.SetNoDataValue(-9999.);b.SetDescription(l);b.WriteArray(a);b=None
dsout.FlushCache();dsout=None
rb=gdal.Open(str(fn));assert all(np.array_equal(rb.GetRasterBand(i).ReadAsArray(),a) for i,a in enumerate(rasters,1))
assert all(sha(v)==m['inputs'][k]['sha256'] for k,v in p.items())
summary={'labels':labels,'totals':expected,'groups':len(groups),'intersecting':len(group_rows),'edge_exact_intersections':edge,'max_cell_area_gap_m2':float(np.max(np.abs(cover[valid]-100))),'max_zone_delta_households':max_delta,'municipal_households':c['municipalities'],'geometry_repairs':invalid,'series_checks':checks,'raster_readback':True,'no_new_energy_reestimation':True,'all_fuel_CO2':None,'scientific_approval':False}
(out/'SUMMARY_PRIVATE.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2),flush=True)
