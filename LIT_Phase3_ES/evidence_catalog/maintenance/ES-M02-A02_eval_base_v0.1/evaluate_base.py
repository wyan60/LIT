"""ES-M02-A02 diagnostic 16-category area and price-proxy evaluation.

No road/mosaic/OCR recomputation. Exact projected intersection of recovered
candidate footprints with existing 10m grid. Fractional allocation and hard
classification candidates kept separate; all economic values conditional.
"""
from pathlib import Path
import sys,json,csv,zipfile,hashlib,math,collections
from osgeo import gdal,ogr,osr
import numpy as np
from scipy import ndimage
gdal.UseExceptions();ogr.UseExceptions()
cfg=Path(sys.argv[1]); c=json.loads(cfg.read_text())
manifest=json.loads((cfg.parent/'INPUT_MANIFEST.json').read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
for k,r in manifest['inputs'].items():
 if k!='gh_member': assert sha(c[k])==r['sha256'],k
assert sha(cfg)==manifest['config']['sha256'] and sha(Path(__file__))==manifest['code']['sha256']
out=Path(c['output']);out.mkdir(exist_ok=False)
def writejson(name,x): (out/name).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def writecsv(name,rows):
 with (out/name).open('x',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
ld=gdal.Open(c['landscape']); zd=gdal.Open(c['zones']); sd=gdal.Open(c['frozen_surface'])
gt=ld.GetGeoTransform(); w,h=ld.RasterXSize,ld.RasterYSize
srs=ld.GetSpatialRef().Clone();srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
assert gt[1:3]==(10.,0.) and gt[4:]==(0.,-10.) and srs.GetAuthorityCode(None)=='32654'
for d in (zd,sd):
 assert (d.RasterXSize,d.RasterYSize,d.GetGeoTransform())==(w,h,gt)
 assert d.GetSpatialRef().GetAuthorityCode(None)=='32654'
fine=ld.GetRasterBand(3).ReadAsArray();zone=zd.GetRasterBand(1).ReadAsArray()
raw,dist,seg,src,mun=sd.ReadAsArray().astype(np.float64)
valid=fine!=65535
assert int(valid.sum())==167245
assert np.array_equal(valid,raw!=-9999)
assert np.all(np.isfinite(raw[valid])) and np.all(dist[valid]>=0) and np.all(np.isin(src[valid],[1,2]))
codes=sorted(map(int,np.unique(fine[valid]))); assert len(codes)==15
labels={int(r['fine15_code']):r['c12_landscape_label'] for r in csv.DictReader(open(c['crosswalk'],encoding='utf-8-sig'))}
assert set(labels)==set(codes); ghcode=c['gh_code_diagnostic'];assert ghcode not in codes
labels[ghcode]='施設農業（候補）'
allcodes=codes+[ghcode]
base=list(csv.DictReader(open(c['coefficient_register'],encoding='utf-8-sig')))
rent=[r for r in base if r['value_id']=='VAL-LEGACY-EC-RENT-RATE'];assert len(rent)==1 and float(rent[0]['value'])==.05 and rent[0]['unit']=='1/year'
x0,y0=gt[0],gt[3]
def rect(xl,yl,xr,yr):
 ring=ogr.Geometry(ogr.wkbLinearRing)
 for x,y in [(xl,yl),(xr,yl),(xr,yr),(xl,yr),(xl,yl)]:ring.AddPoint_2D(x,y)
 p=ogr.Geometry(ogr.wkbPolygon);p.AddGeometry(ring);return p
def polys(g):
 t=ogr.GT_Flatten(g.GetGeometryType())
 if t==ogr.wkbPolygon:
  if not g.IsEmpty() and g.GetArea()>0: yield g.Clone()
 elif t in (ogr.wkbMultiPolygon,ogr.wkbGeometryCollection):
  for i in range(g.GetGeometryCount()):yield from polys(g.GetGeometryRef(i))
def union(parts):
 m=ogr.Geometry(ogr.wkbMultiPolygon)
 for p in parts:m.AddGeometry(p)
 return m.UnionCascaded() if len(parts)>1 else m
with zipfile.ZipFile(c['gh_archive']) as z: gh=json.loads(z.read(c['gh_member']))
assert gh['type']=='FeatureCollection' and len(gh['features'])==315 and gh.get('crs') is None
earth=osr.SpatialReference();earth.ImportFromEPSG(4326);earth.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
tr=osr.CoordinateTransformation(earth,srs)
groups=collections.Counter();repair=0;collections_n=0
bycell=collections.defaultdict(list);allparts=[];abparts=[];ids=set()
for f in gh['features']:
 p=f['properties'];group=p['gh_group'];groups[group]+=1
 ident=(p['source'],str(p['source_id']));assert ident not in ids;ids.add(ident)
 g=ogr.CreateGeometryFromJson(json.dumps(f['geometry']))
 if ogr.GT_Flatten(g.GetGeometryType())==ogr.wkbGeometryCollection:collections_n+=1
 assert g.Transform(tr)==0
 for a in polys(g):
  if not a.IsValid(): repair+=1;parts=list(polys(a.MakeValid()))
  else:parts=[a]
  for a in parts:
   allparts.append(a.Clone());isab=group in ('GH-A','GH-B')
   if isab:abparts.append(a.Clone())
   xmin,xmax,ymin,ymax=a.GetEnvelope()
   for rr in range(max(0,math.floor((y0-ymax)/10)),min(h,math.ceil((y0-ymin)/10))):
    for cc in range(max(0,math.floor((xmin-x0)/10)),min(w,math.ceil((xmax-x0)/10))):
     cell=rect(x0+10*cc,y0-10*(rr+1),x0+10*(cc+1),y0-10*rr)
     if a.Intersects(cell):
      clip=a.Intersection(cell)
      for p2 in polys(clip):bycell[(rr,cc)].append((isab,p2))
assert dict(groups)=={'GH-A':218,'GH-B':68,'GH-C_provisional':29} or groups==collections.Counter({'GH-A':218,'GH-B':68,'GH-C_provisional':29})
ab=np.zeros((h,w));abc=np.zeros((h,w))
for (r,k),ps in bycell.items():
 parts=[p for _,p in ps]; abp=[p for a,p in ps if a]
 abc[r,k]=union(parts).GetArea()
 if abp:ab[r,k]=union(abp).GetArea()
assert np.all(abc>=ab-1e-6) and float(abc.max())<=100+1e-5
assert np.all(ab>=-1e-6);ab=np.clip(ab,0,100);abc=np.clip(abc,ab,100)
full=union(allparts).GetArea();abfull=union(abparts).GetArea()
gridrect=rect(x0,y0-h*10,x0+w*10,y0)
grid_union=union(allparts).Intersection(gridrect).GetArea()
assert abs(grid_union-abc.sum())<.01,(grid_union,abc.sum())
print('GH geometry counts',dict(groups),'repairs',repair,'collection',collections_n,'union area',full,'valid overlap',abc[valid].sum(),flush=True)
def tif(name,bands,descs,typ,nodata):
 d=gdal.GetDriverByName('GTiff').Create(str(out/name),w,h,len(bands),typ,options=['COMPRESS=DEFLATE','TILED=YES'])
 d.SetGeoTransform(gt);d.SetProjection(srs.ExportToWkt())
 for i,(arr,desc) in enumerate(zip(bands,descs),1):
  b=d.GetRasterBand(i);b.SetNoDataValue(nodata);b.SetDescription(desc);b.WriteArray(arr)
 d.FlushCache();d=None
tif('GH_fractional_area_m2_PRIVATE.tif',[np.where(valid,ab,-9999),np.where(valid,abc,-9999),np.where(valid,abc-ab,-9999)],
 ['GH_AB_projected_area_m2','GH_ABC_projected_area_m2','GH_C_increment_m2'],gdal.GDT_Float64,-9999)
roi_mean=float(raw[valid].mean())
def agg(mask,weights):
 ww=weights[mask]; area=float(ww.sum()); r=raw[mask];dd=dist[mask];ss=src[mask]
 total=float(np.dot(ww,r));row={'area_m2':area,'contributing_cells':int(np.count_nonzero(ww>0)),'raw_price_area_weighted_mean':total/area if area else None,'raw_relative_ROI100':100*total/area/roi_mean if area else None,'raw_times_m2':total,'official_area_m2':float(ww[ss==1].sum()),'image_area_m2':float(ww[ss==2].sum()),'within50m_area_m2':float(ww[dd<=50].sum()),'within100m_area_m2':float(ww[dd<=100].sum()),'distance_area_weighted_mean_m':float(np.dot(ww,dd)/area) if area else None}
 row['conditional_JPY_stock_if_raw_JPY_m2']=total;row.update({f'conditional_JPY_year_rent_{int(rate*100)}pct':total*rate for rate in c['rent_scenarios']})
 return row
rows=[];classrows=[];zone_ids=list(range(1,33))
for z in zone_ids:
 zm=valid&(zone==z)
 for cc in allcodes:
  weights=abc if cc==ghcode else 100-abc
  m=zm if cc==ghcode else zm&(fine==cc)
  if float(weights[m].sum())<=1e-8:continue
  rows.append({'zone_id':z,'class_code':cc,'class_label':labels[cc],**agg(m,weights),'status':'DIAGNOSTIC_CONDITIONAL_NOT_APPROVED'})
for cc in allcodes:
 m=valid if cc==ghcode else valid&(fine==cc)
 weights=abc if cc==ghcode else 100-abc
 row={'class_code':cc,'class_label':labels[cc],**agg(m,weights)}
 row['AB_sensitivity_area_m2']=float((ab if cc==ghcode else 100-ab)[m].sum());classrows.append(row)
zonerows=[]
for z in zone_ids:
 m=valid&(zone==z)
 zonerows.append({'zone_id':z,**agg(m,np.full(raw.shape,100.)),'GH_ABC_area_m2':float(abc[m].sum()),'status':'DIAGNOSTIC_CONDITIONAL_NOT_APPROVED' if m.any() else 'NO_VALID_CELLS'})
roi=agg(valid,np.full(raw.shape,100.))
for rr in (rows,classrows,zonerows):
 assert abs(sum(r['area_m2'] for r in rr)-roi['area_m2'])<1e-3
 assert abs(sum(r['raw_times_m2'] for r in rr)-roi['raw_times_m2'])<.05
 assert abs(sum(r['official_area_m2']+r['image_area_m2'] for r in rr)-roi['area_m2'])<.001
writecsv('Z03_class16_fractional_PRIVATE.csv',rows);writecsv('class16_fractional_PRIVATE.csv',classrows);writecsv('Z03_totals_PRIVATE.csv',zonerows)
writecsv('class_legend_DIAGNOSTIC.csv',[{'diagnostic_code':k,'label':labels[k],'origin':'GH footprint candidates' if k==ghcode else 'C12 Fine15 retained','approval':'UNAPPROVED_16_CLASS'} for k in allcodes])
gpkg=ogr.GetDriverByName('GPKG').CreateDataSource(str(out/'homogeneous_polygons_candidates_PRIVATE.gpkg'))
raster_masks=[];pid_bands=[];stats=[];fields=[('pid',ogr.OFTInteger),('class_code',ogr.OFTInteger),('cells',ogr.OFTInteger),('area_m2',ogr.OFTReal),('raw_mean',ogr.OFTReal),('raw_index',ogr.OFTReal),('cond_jpy',ogr.OFTReal),('rent5_jpy_y',ogr.OFTReal),('official_pct',ogr.OFTReal),('within50_pct',ogr.OFTReal),('within100_pct',ogr.OFTReal),('mean_dist_m',ogr.OFTReal)]
conn4=ndimage.generate_binary_structure(2,1);conn8=ndimage.generate_binary_structure(2,2)
for th in c['class_threshold_scenarios']:
 name=f'gh{int(th*100)}'
 hard=np.where(valid,np.where(abc>=100*th,ghcode,fine),65535).astype(np.uint16)
 pids=np.zeros((h,w),np.int32);cls=[0];pnum=0;n8=0
 for k in allcodes:
  mm=valid&(hard==k);arr,n=ndimage.label(mm,structure=conn4);n8+=ndimage.label(mm,structure=conn8)[1]
  pids[mm]=arr[mm]+pnum;cls.extend([k]*n);pnum+=n
 assert pnum==int(pids.max()) and np.array_equal(pids>0,valid)
 raster_masks.append(hard);pid_bands.append(pids)
 idx=pids[valid]; cnt=np.bincount(idx,minlength=pnum+1);vsum=np.bincount(idx,weights=raw[valid]*100,minlength=pnum+1)
 official=np.bincount(idx,weights=(src[valid]==1)*100,minlength=pnum+1)
 n50=np.bincount(idx,weights=(dist[valid]<=50)*100,minlength=pnum+1);n100=np.bincount(idx,weights=(dist[valid]<=100)*100,minlength=pnum+1);dsum=np.bincount(idx,weights=dist[valid]*100,minlength=pnum+1)
 mem=gdal.GetDriverByName('MEM').Create('',w,h,2,gdal.GDT_Int32);mem.SetGeoTransform(gt);mem.SetProjection(srs.ExportToWkt())
 mem.GetRasterBand(1).WriteArray(pids);mem.GetRasterBand(2).WriteArray(valid.astype(np.int32))
 tmp=ogr.GetDriverByName('Memory').CreateDataSource('');ly=tmp.CreateLayer('tmp',srs=srs,geom_type=ogr.wkbPolygon);ly.CreateField(ogr.FieldDefn('pid',ogr.OFTInteger))
 gdal.Polygonize(mem.GetRasterBand(1),mem.GetRasterBand(2),ly,0,[],callback=None)
 layers=gpkg.CreateLayer(name,srs=srs,geom_type=ogr.wkbMultiPolygon)
 for fld,t in fields:layers.CreateField(ogr.FieldDefn(fld,t))
 seen=set();invalid=0;maxerr=0.;layers.StartTransaction()
 for f in ly:
  pid=f.GetFieldAsInteger('pid');assert pid not in seen and 1<=pid<=pnum;seen.add(pid)
  g=f.GetGeometryRef().Clone()
  if not g.IsValid():invalid+=1;g=g.MakeValid()
  mp=ogr.Geometry(ogr.wkbMultiPolygon)
  for q in polys(g):mp.AddGeometry(q)
  area=int(cnt[pid])*100;err=abs(mp.GetArea()-area);maxerr=max(maxerr,err)
  assert err<.01 and mp.IsValid(),(pid,err)
  ff=ogr.Feature(layers.GetLayerDefn());ff.SetGeometry(mp)
  vals=[pid,cls[pid],int(cnt[pid]),area,float(vsum[pid]/area),float(100*vsum[pid]/area/roi_mean),float(vsum[pid]),float(vsum[pid]*.05),float(100*official[pid]/area),float(100*n50[pid]/area),float(100*n100[pid]/area),float(dsum[pid]/area)]
  for (k,_),v in zip(fields,vals):ff.SetField(k,v)
  layers.CreateFeature(ff)
 layers.CommitTransaction();assert len(seen)==pnum and int(cnt.sum())==int(valid.sum())
 assert np.isclose(vsum.sum(),roi['raw_times_m2'],atol=.05,rtol=0)
 nh=int(np.count_nonzero(hard==ghcode));aa=float(abc[valid].sum())
 stats.append({'scenario':name,'threshold':th,'GH_hard_cells':nh,'GH_hard_area_m2':nh*100,'GH_fractional_area_m2':aa,'GH_hard_minus_fractional_m2':nh*100-aa,'GH_AB_hard_cells':int(np.count_nonzero(valid&(ab>=100*th))),'polygons_4neighbor':pnum,'polygons_8neighbor_count_only':n8,'polygon_repairs':invalid,'max_polygon_area_error_m2':maxerr,'total_cells':int(cnt.sum()),'GH_polygons_4neighbor':int(sum(int(k==ghcode) for k in cls)),'roi_conditional_raw_times_area_equal':True})
 print(name,'GH cells',nh,'polygons 4/8',pnum,n8,'geometry repairs',invalid,flush=True)
gpkg=None
tif('candidate_landscape16_GH50_GH75_PRIVATE.tif',raster_masks,['GH50_diagnostic','GH75_diagnostic'],gdal.GDT_UInt16,65535)
tif('candidate_polygon_ids_GH50_GH75_PRIVATE.tif',pid_bands,['GH50_4neighbor_pid','GH75_4neighbor_pid'],gdal.GDT_Int32,0)
writecsv('classification_sensitivity.csv',stats)
summary={'stage':'ES-M02-A02','version':'0.1-diagnostic','frozen_source_preserved':sha(c['frozen_surface'])==manifest['inputs']['frozen_surface']['sha256'],'cell_count':int(valid.sum()),'area_m2':roi['area_m2'],'valid_zones':int(len(np.unique(zone[valid]))),'empty_zones':[z for z in zone_ids if not np.any(valid&(zone==z))],'candidate_counts':dict(groups),'input_geometry_collections':collections_n,'input_polygon_repairs':repair,'GH_AB_union_total_m2':abfull,'GH_ABC_union_total_m2':full,'GH_ABC_union_rect_m2':grid_union,'GH_AB_valid_m2':float(ab[valid].sum()),'GH_ABC_valid_m2':float(abc[valid].sum()),'GH_ABC_other_m2':float(abc[~valid].sum()),'GH_ABC_nonzero_valid_cells':int(np.count_nonzero(valid&(abc>0))),'GH_AB_nonzero_valid_cells':int(np.count_nonzero(valid&(ab>0))),'fractional_rows':len(rows),'scenarios':stats,'roi':roi,'currency_status':c['unit_status'],'economic_status':'conditional fixed asset road proxy only; no market-price adjustment, property valuation, net rent, payment, or formal use; age difference 2015/2017/2026','classification_status':'fractional diagnostic and both hard alternatives only; do not rename code160 as approved official code','source_scope':'roof candidates, not verified GH cultivated extent; fraction is footprint area, not production floor area','provenance':'no reprocessing of price; existing source 1/2 and distance maintained','unit_legacy_value_id':rent[0]['value_id'],'unit_scenarios':c['rent_scenarios'],'no_double_count':'fractional allocation plus totals conserve area and raw-times-area; polygon series separate not additive'}
writejson('summary_PRIVATE.json',summary)
assert sha(c['frozen_surface'])==manifest['inputs']['frozen_surface']['sha256']
print('PASS',json.dumps({k:summary[k] for k in ['cell_count','area_m2','fractional_rows','GH_AB_valid_m2','GH_ABC_valid_m2','GH_ABC_nonzero_valid_cells','empty_zones']},ensure_ascii=False))
