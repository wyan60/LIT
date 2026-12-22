"""Chigasaki diagnostic parcel comparison. Nearest parcel-to-valued-line is NOT verified frontage."""
from pathlib import Path
import json,sys,collections
from osgeo import ogr,gdal,osr
import numpy as np
gdal.UseExceptions();ogr.UseExceptions();gdal.SetConfigOption('SHAPE_ENCODING','CP932')
c=json.loads(Path(sys.argv[1]).read_text());out=Path(c['output']);N=-9999.;base=gdal.Open(str(out/'landprice_surface_10m_v080_DIAGNOSTIC_PRIVATE.tif'));data=base.ReadAsArray();gt=base.GetGeoTransform();w,h=base.RasterXSize,base.RasterYSize;srs=base.GetSpatialRef().Clone();srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);roi=data[4]==14207
ps=osr.SpatialReference();ps.ImportFromEPSG(c['parcel_crs_hypothesis']);ps.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);tx=osr.CoordinateTransformation(ps,srs);back=osr.CoordinateTransformation(srs,ps)
# Polygonize exact existing 10m Chigasaki mask to select whole parcels that intersect the study area.
r=gdal.GetDriverByName('MEM').Create('',w,h,1,gdal.GDT_Byte);r.SetGeoTransform(gt);r.SetProjection(base.GetProjection());rb=r.GetRasterBand(1);rb.WriteArray(roi.astype('uint8'))
mem=ogr.GetDriverByName('Memory').CreateDataSource('');ml=mem.CreateLayer('mask',srs,ogr.wkbPolygon);gdal.Polygonize(rb,rb,ml,-1,[])
mp=ogr.Geometry(ogr.wkbMultiPolygon)
for f in ml:mp.AddGeometry(f.GetGeometryRef())
rg=mp.UnionCascaded()
# Use source index envelope and exact ROI intersection, not full archive processing.
xmin,xmax,ymin,ymax=rg.GetEnvelope();corners=[back.TransformPoint(x,y) for x in (xmin,xmax) for y in (ymin,ymax)]
pd=ogr.Open(c['parcel_polygon']);pl=pd.GetLayer();pl.SetSpatialFilterRect(min(p[0] for p in corners)-50,min(p[1] for p in corners)-50,max(p[0] for p in corners)+50,max(p[1] for p in corners)+50)
rd=ogr.Open(str(out/'integrated_road_segments_v080_DIAGNOSTIC_PRIVATE.gpkg'));rl=rd.GetLayer();rl.SetAttributeFilter('muni=14207')
roads=[(f['seg_idx'],f['raw_val'],f.GetGeometryRef().Clone()) for f in rl];assert len(roads)==240
env=np.array([g.GetEnvelope() for _,_,g in roads])
def exact_nearest(g):
 # Axis-aligned envelope is a lower bound on exact polygon-line distance.
 x0,x1,y0,y1=g.GetEnvelope();dx=np.maximum(0,np.maximum(env[:,0]-x1,x0-env[:,1]));dy=np.maximum(0,np.maximum(env[:,2]-y1,y0-env[:,3]));lower=np.hypot(dx,dy)
 order=np.argsort(lower,kind='stable');best={};n=0
 for j in order:
  if len(best)>=2:
   candidates=sorted(best.values())
   if lower[j]>candidates[1][0]+1e-9:break
  i,v,line=roads[j];d=g.Distance(line);assert d>=0
  rec=(d,i,v);n+=1
  if v not in best or rec<best[v]:best[v]=rec
 cand=sorted(best.values());return cand[0],cand[1] if len(cand)>1 else None,n
def polygonal(g):
 if g is None or g.IsEmpty():return []
 if g.GetGeometryName()=='POLYGON':return [g.Clone()]
 return [p for j in range(g.GetGeometryCount()) for p in polygonal(g.GetGeometryRef(j))]
p=out/'chigasaki_parcel_proxy_v080_DIAGNOSTIC_PRIVATE.gpkg';assert not p.exists()
ds=ogr.GetDriverByName('GPKG').CreateDataSource(str(p));l=ds.CreateLayer('parcel_proxy',srs,ogr.wkbMultiPolygon)
for name,t in [('parcel_idx',ogr.OFTInteger),('src_fid',ogr.OFTInteger64),('raw_val',ogr.OFTReal),('seg_idx',ogr.OFTInteger),('dist_m',ogr.OFTReal),('alt_val',ogr.OFTReal),('alt_seg',ogr.OFTInteger),('alt_dist_m',ogr.OFTReal),('margin_m',ogr.OFTReal),('intersect',ogr.OFTInteger),('scenario10',ogr.OFTInteger),('area_m2',ogr.OFTReal),('roi_area_m2',ogr.OFTReal),('geom_repair',ogr.OFTInteger)]:
 l.CreateField(ogr.FieldDefn(name,t))
count=collections.Counter();rows=[];checks=0;idx=0;ops=0;l.StartTransaction()
for f in pl:
 count['bbox_features']+=1;g=f.GetGeometryRef().Clone();g.Transform(tx)
 repair=not g.IsValid()
 if repair:g=g.MakeValid();count['repaired_in_bbox']+=1
 pp=polygonal(g)
 if not pp:count['empty_after_repair']+=1;continue
 g=ogr.Geometry(ogr.wkbMultiPolygon)
 for pg in pp:g.AddGeometry(pg)
 if not g.IsValid():g=g.UnionCascaded()
 if not g.IsValid():count['invalid_after_repair']+=1;continue
 if not g.Intersects(rg):continue
 ia=g.Intersection(rg).GetArea()
 if ia<=0:continue
 idx+=1;nearest,alt,n=exact_nearest(g);ops+=n
 d,i,v=nearest;ad,ai,av=alt if alt else (float('inf'),0,N)
 inter=int(d<=1e-8);scenario=int(d<=10 and ad>10 and not inter)
 # Independently brute force every 100th output; both first and second distinct raw price.
 if idx%100==1:
  vals={}
  for j,rv,ln in roads:
   candidate=(g.Distance(ln),j,rv)
   if rv not in vals or candidate<vals[rv]:vals[rv]=candidate
  direct=sorted(vals.values());assert abs(direct[0][0]-d)<1e-7 and direct[0][1:]==(i,v) and abs(direct[1][0]-ad)<1e-7 and direct[1][1:]==(ai,av);checks+=1
 gp=ogr.Geometry(ogr.wkbMultiPolygon)
 for a in polygonal(g):gp.AddGeometry(a)
 ft=ogr.Feature(l.GetLayerDefn());ft.SetGeometry(gp)
 dct={'parcel_idx':idx,'src_fid':f.GetFID(),'raw_val':v,'seg_idx':i,'dist_m':d,'alt_val':av,'alt_seg':ai,'alt_dist_m':ad,'margin_m':ad-d,'intersect':inter,'scenario10':scenario,'area_m2':gp.GetArea(),'roi_area_m2':ia,'geom_repair':int(repair)}
 for k,val in dct.items():ft[k]=val
 l.CreateFeature(ft);rows.append(dct)
 if idx%2000==0:print('Parcels',idx,'exact checks',checks,flush=True)
l.CommitTransaction();assert l.GetFeatureCount()==idx
# Assign only unambiguous polygon coverage at 10m cell centre; overlap is explicit HOLD.
def memr():
 r=gdal.GetDriverByName('MEM').Create('',w,h,1,gdal.GDT_Int32);r.SetGeoTransform(gt);r.SetProjection(base.GetProjection());return r
ri=memr();l.ResetReading();gdal.RasterizeLayer(ri,[1],l,options=['ATTRIBUTE=parcel_idx'])
rn=memr();l.ResetReading();gdal.RasterizeLayer(rn,[1],l,burn_values=[1],options=['MERGE_ALG=ADD'])
ids=ri.ReadAsArray();cnt=rn.ReadAsArray();unique=roi&(cnt==1);assert np.all(ids[unique]>0)
pmap={r['parcel_idx']:r for r in rows};ar={k:np.full((h,w),N) for k in ['raw_val','dist_m','alt_dist_m','seg_idx','parcel_idx','coverage','scenario10','delta']}
for key in ['raw_val','dist_m','alt_dist_m','seg_idx','parcel_idx']:
 ar[key][unique]=[pmap[int(i)][key] for i in ids[unique]]
ar['coverage'][roi]=np.minimum(cnt[roi],2)
ar['scenario10'][unique]=[pmap[int(i)]['scenario10'] for i in ids[unique]]
ar['delta'][unique]=ar['raw_val'][unique]-data[0,unique]
rp=out/'chigasaki_parcel_grid_10m_v080_DIAGNOSTIC_PRIVATE.tif';ras=gdal.GetDriverByName('GTiff').Create(str(rp),w,h,len(ar),gdal.GDT_Float64,options=['COMPRESS=DEFLATE','TILED=YES']);ras.SetGeoTransform(gt);ras.SetProjection(base.GetProjection())
for j,(key,a) in enumerate(ar.items(),1):
 b=ras.GetRasterBand(j);b.WriteArray(a);b.SetDescription(key);b.SetNoDataValue(N)
ras.SetMetadata({'METHOD':'nearest priced segment to whole parcel polygon; not proven frontage','CRS':'EPSG:6677 hypothesis; admin boundary check only','SCENARIO_10M':'d<=10m and different-price alternative >10m and no parcel-road intersection (diagnostic, not approved)','OVERLAP':'0 none, 1 unique, 2 overlapping; only unique assigned','UNIT':'raw display scale unapproved'});ras=None;ds=None
rback=gdal.Open(str(rp));assert np.array_equal(rback.ReadAsArray(),np.stack(list(ar.values())))
vds=ogr.Open(str(p));vl=vds.GetLayer();assert vl.GetFeatureCount()==idx and vl.GetSpatialRef().GetAuthorityCode(None)=='32654'
distance=np.array([r['dist_m'] for r in rows]);alternative=np.array([r['alt_dist_m'] for r in rows]);iv=np.array([r['intersect'] for r in rows],bool);v=np.array([r['raw_val'] for r in rows]);delta=ar['delta'][unique];scenario=unique&(ar['scenario10']==1)
summary={'selected_parcels':idx,'source_filter_counts':dict(count),'geom_repaired_selected':sum(r['geom_repair'] for r in rows),'exact_bruteforce_checks':checks,'exact_distance_calls':ops,'selected_parcel_distance_median_m':float(np.median(distance)),'selected_parcel_dist_p90_m':float(np.quantile(distance,.9)),'intersecting_road_parcels':int(iv.sum()),'scenarios':{},'roi_cells':int(roi.sum()),'unique_parcel_cells':int(unique.sum()),'overlapping_parcel_cells':int((roi&(cnt>1)).sum()),'no_parcel_cells':int((roi&(cnt==0)).sum()),'scenario10_cells':int(scenario.sum()),'same_raw_as_grid_cells':int((delta==0).sum()),'different_raw_as_grid_cells':int((delta!=0).sum()),'mean_abs_raw_difference':float(np.mean(np.abs(delta))), 'parcel_proxy_approved':False, 'note':'Neither nearest line nor proximity proves access/frontage; alternative is nearest DIFFERENT raw value, not a confirmed second street. No cutoff adopted.'}
for t in (5,10,20,25,50,100):
 summary['scenarios'][str(t)]={'near_parcels':int((distance<=t).sum()),'competing_different_price_parcels':int(((distance<=t)&(alternative<=t)).sum()),'screened_single_price_nonintersecting_parcels':int(((distance<=t)&(alternative>t)&~iv).sum()),'near_unique_grid_cells':int((unique&(ar['dist_m']<=t)).sum())}
(out/'parcel_summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
