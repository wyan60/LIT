"""Incremental v0.8.0: reuse v0.5.1 official grid and segment IDs; update only non-Fujisawa."""
from pathlib import Path
import sys,json,collections,math,csv,hashlib
from osgeo import ogr,gdal,osr
import numpy as np
from scipy.spatial import cKDTree
gdal.UseExceptions();ogr.UseExceptions()
c=json.loads(Path(sys.argv[1]).read_text());out=Path(c['output']);out.mkdir(exist_ok=True)
N=-9999.;old=gdal.Open(c['prior_surface']);a=old.ReadAsArray();gt=old.GetGeoTransform();srs=old.GetSpatialRef().Clone();srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);w,h=old.RasterXSize,old.RasterYSize
valid=a[4]!=N;municipal=a[4];official=valid&(municipal==14205)
assert int(valid.sum())==167245 and int(official.sum())==115833
def parts(g):
 if g is None or g.IsEmpty():return
 if g.GetGeometryName()=='LINESTRING':
  if g.GetPointCount()>1 and g.Length()>0:yield g
 else:
  for j in range(g.GetGeometryCount()):yield from parts(g.GetGeometryRef(j))
def as_multi(g):
 m=ogr.Geometry(ogr.wkbMultiLineString)
 for l in parts(g):m.AddGeometry(l)
 return m
bd=ogr.Open('/vsizip/'+str(Path(c['boundary']).resolve())+'/N03-20260101_14.shp');bl=bd.GetLayer();bs=bl.GetSpatialRef().Clone();bs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);tx=osr.CoordinateTransformation(bs,srs)
mun_parts=collections.defaultdict(list)
for f in bl:
 k=f['N03_007']
 if k not in ('14205','14207','14215','14321'):continue
 g=f.GetGeometryRef().Clone();g.Transform(tx)
 if not g.IsValid():g=g.MakeValid()
 if g.GetGeometryName()=='POLYGON':mun_parts[int(k)].append(g)
 elif g.GetGeometryName()=='MULTIPOLYGON':mun_parts[int(k)].extend(g.GetGeometryRef(i).Clone() for i in range(g.GetGeometryCount()))
mun={}
for k,gs in mun_parts.items():
 m=ogr.Geometry(ogr.wkbMultiPolygon)
 for g in gs:m.AddGeometry(g)
 mun[k]=m.UnionCascaded()
# Same municipal assignment as earlier, verified bit-for-bit.
mem=ogr.GetDriverByName('Memory').CreateDataSource('');ly=mem.CreateLayer('municipal',srs,ogr.wkbUnknown);ly.CreateField(ogr.FieldDefn('code',ogr.OFTInteger))
for k,g in mun.items():
 ft=ogr.Feature(ly.GetLayerDefn());ft.SetGeometry(g);ft['code']=k;ly.CreateFeature(ft)
r=gdal.GetDriverByName('MEM').Create('',w,h,1,gdal.GDT_Int32);r.SetGeoTransform(gt);r.SetProjection(old.GetProjection());gdal.RasterizeLayer(r,[1],ly,options=['ATTRIBUTE=code'])
assert np.array_equal(r.ReadAsArray()[valid],municipal[valid])
# New vector: original official features including original IDs; new accepted-for-diagnostic proposals only.
base=ogr.Open(c['prior_roads']);basely=base.GetLayer();p=out/'integrated_road_segments_v080_DIAGNOSTIC_PRIVATE.gpkg';assert not p.exists()
ds=ogr.GetDriverByName('GPKG').CreateDataSource(str(p));l=ds.CreateLayer('valued_segments',srs,ogr.wkbMultiLineString)
fields=[('seg_idx',ogr.OFTInteger),('source',ogr.OFTString),('src_id',ogr.OFTString),('raw_val',ogr.OFTReal),('muni',ogr.OFTInteger),('status',ogr.OFTString),('label_ids',ogr.OFTString),('rosen_n',ogr.OFTString)]
for name,t in fields:l.CreateField(ogr.FieldDefn(name,t))
def write(g,**d):
 f=ogr.Feature(l.GetLayerDefn());f.SetGeometry(as_multi(g))
 for k,v in d.items():f[k]=v
 l.CreateFeature(f)
official_vals={};l.StartTransaction()
for f in basely:
 if f['source']!='official_R8':continue
 i=f['seg_idx'];v=f['raw_val'];official_vals[i]=v
 write(f.GetGeometryRef(),seg_idx=i,source='official_R8',src_id=f['src_id'],raw_val=v,muni=14205,status='official_raw_unit_unapproved',rosen_n=f['rosen_n'])
assert len(official_vals)==13882
ed=ogr.Open(c['extracted_roads']);labels={f['label_id']:f.items() for f in ed.GetLayerByName('text_points')}
idx=max(official_vals);records=collections.defaultdict(list);excluded=collections.Counter();prov=[]
for f in ed.GetLayerByName('combined_road_proposals'):
 flag=f['quality_flag']
 if flag!='corroborated_numeric_proposal':excluded[flag]+=1;continue
 ids=f['label_ids'].split(',');ls=[labels[i] for i in ids];ms={x['muni'] for x in ls};vs={x['raw_value'] for x in ls}
 assert len(ms)==1 and f['raw_value'] in vs and all(x['stroke']=='blue' for x in ls)
 k=ms.pop();assert k in mun and k!=14205
 raw=float(f['raw_value']);assert raw>0
 g=f.GetGeometryRef();clip=as_multi(g.Intersection(mun[k]))
 if clip.IsEmpty():excluded['outside_municipal_boundary']+=1;continue
 idx+=1;write(clip,seg_idx=idx,source='image_v072',src_id=f['candidate_id'],raw_val=raw,muni=k,status='corroborated_proposal_unapproved',label_ids=f['label_ids'])
 records[k].append((idx,raw,clip));prov.append({'seg_idx':idx,'candidate_id':f['candidate_id'],'label_ids':ids,'muni':k,'raw_value':raw,'input_length_m':g.Length(),'clipped_length_m':clip.Length()})
l.CommitTransaction();ds=None
# Export requested shapefile; no ID reassignment.
shp=out/'integrated_road_segments_v080_DIAGNOSTIC_PRIVATE.shp'
gdal.VectorTranslate(str(shp),str(p),format='ESRI Shapefile',layerName=shp.stem,layerCreationOptions=['ENCODING=UTF-8'])
price=np.full((h,w),N);dist=price.copy();sid=price.copy();method=price.copy()
for target,i in [(price,0),(dist,1),(sid,2),(method,3)]:target[official]=a[i,official]
assert all(official_vals[int(i)]==v for i,v in zip(sid[official],price[official]))
checks=0
for k,z in records.items():
 rr,cc=np.where(valid&(municipal==k));Q=np.c_[gt[0]+(cc+.5)*gt[1],gt[3]+(rr+.5)*gt[5]]
 A=[];B=[];ids=[];vs=[]
 for i,v,g in z:
  for line in parts(g):
   pts=np.asarray(line.GetPoints())[:,:2]
   for aa,bb in zip(pts[:-1],pts[1:]):
    n=max(1,math.ceil(np.linalg.norm(bb-aa)/c['subsegment_max_m']));vtx=np.linspace(aa,bb,n+1);A.extend(vtx[:-1]);B.extend(vtx[1:]);ids.extend([i]*n);vs.extend([v]*n)
 A=np.array(A);B=np.array(B);ids=np.array(ids);vs=np.array(vs);mid=(A+B)/2;half=np.max(np.linalg.norm(B-A,axis=1))/2;tree=cKDTree(mid);_,ix=tree.query(Q)
 def d(q,j):
  v=B[j]-A[j];delta=q-A[j];den=np.sum(v*v,axis=-1);t=np.divide(np.sum(v*delta,axis=-1),den,out=np.zeros_like(den),where=den>0);return np.linalg.norm(delta-np.clip(t,0,1)[...,None]*v,axis=-1)
 upper=d(Q,ix);near=tree.query_ball_point(Q,upper+half+1e-8);ii=np.empty(len(Q),int);D=np.empty(len(Q))
 for j,nn in enumerate(near):
  n=np.asarray(nn);dd=d(Q[j],n);dm=dd.min();tie=n[np.isclose(dd,dm,atol=1e-8,rtol=0)];ii[j]=tie[np.argmin(ids[tie])];D[j]=dm
 for j in np.linspace(0,len(Q)-1,min(50,len(Q)),dtype=int):
  assert abs(D[j]-d(Q[j],np.arange(len(A))).min())<1e-6;checks+=1
 price[rr,cc]=vs[ii];dist[rr,cc]=D;sid[rr,cc]=ids[ii];method[rr,cc]=2
 print('Municipality',k,'segments',len(z),'cells',len(Q),'median distance',np.median(D),flush=True)
method[valid&(price==N)]=0
def raster(path,arrays,descs,meta):
 d=gdal.GetDriverByName('GTiff').Create(str(path),w,h,len(arrays),gdal.GDT_Float64,options=['COMPRESS=DEFLATE','TILED=YES']);d.SetGeoTransform(gt);d.SetProjection(old.GetProjection())
 for j,(arr,desc) in enumerate(zip(arrays,descs),1):
  b=d.GetRasterBand(j);b.WriteArray(arr);b.SetDescription(desc);b.SetNoDataValue(N)
 d.SetMetadata(meta);d=None
rpath=out/'landprice_surface_10m_v080_DIAGNOSTIC_PRIVATE.tif'
raster(rpath,[price,dist,sid,method,municipal],['raw_road_price_proxy_unapproved','distance_to_nearest_valued_segment_m','integrated_segment_index','source_status_1_official_2_image_0_no_source','municipality_code'],{'METHOD':'nearest valued segment conditioned on municipality; reuse official grid','UNIT':'RAW_DISPLAY_SCALE_NOT_FORMALLY_APPROVED','POSITION':'relative image alignment user accepted; absolute position not approved','DISTANCE_LIMIT':'none approved; distance band is required','STATUS':'DIAGNOSTIC_ONLY'})
read=gdal.Open(str(rpath)).ReadAsArray();assert np.array_equal(read,np.stack([price,dist,sid,method,municipal]));assert np.array_equal(read[:4,official],a[:4,official])
verify=ogr.Open(str(p));vly=verify.GetLayer();lookup={f['seg_idx']:(f['raw_val'],f['muni']) for f in vly}
assert all(lookup[int(i)]==(v,m) for i,v,m in zip(sid[price!=N],price[price!=N],municipal[price!=N]))
shpread=ogr.Open(str(shp));sl=shpread.GetLayer();assert sl.GetFeatureCount()==len(lookup) and all(lookup[f['seg_idx']]==(f['raw_val'],f['muni']) for f in sl)
def qs(x):return [round(float(y),3) for y in np.quantile(x,[0,.1,.5,.9,1])] if len(x) else []
summary={'version':c['version'],'roi_cells':int(valid.sum()),'official_cells_unchanged':int(official.sum()),'official_segments_reused':len(official_vals),'image_segments':len(prov),'excluded':dict(excluded),'integrated_segments':len(lookup),'exact_bruteforce_checks':checks,'municipal':{},'formal_price_approved_cells':0,'value_missing_cells':int((valid&(price==N)).sum())}
for k in sorted(set(municipal[valid])):
 m=valid&(municipal==k);z=m&(price!=N);v=price[z];d=dist[z];dold=a[1,m&(a[0]!=N)]
 summary['municipal'][str(int(k))]={'cells':int(m.sum()),'values':int(z.sum()),'segments':len(official_vals) if k==14205 else len(records[int(k)]),'value_quantiles_min_p10_median_p90_max':qs(v),'distance_quantiles_m_min_p10_median_p90_max':qs(d),'previous_distance_median_m':float(np.median(dold)) if len(dold) else None,'previous_distance_p90_m':float(np.quantile(dold,.9)) if len(dold) else None,'within_m':{str(t):int((d<=t).sum()) for t in c['distance_scenarios_m']}}
# Reuse Z03 and C11 original Fine15 on identical grid, no replacement by non-existent 16-class asset.
ld=gdal.Open(c['landscape']);zd=gdal.Open(c['zones']);assert ld.GetGeoTransform()==zd.GetGeoTransform()==gt
fine=ld.GetRasterBand(3).ReadAsArray();zid=zd.ReadAsArray();assert np.array_equal(fine!=65535,valid)
with (out/'zone_landscape_diagnostic_PRIVATE.csv').open('w') as f:
 writer=csv.writer(f);writer.writerow(['Z03','Fine15','cell_count','value_count','raw_mean','raw_median','distance_median_m','distance_p90_m','within_50m_count','within_100m_count','official_cell_count','image_cell_count'])
 for z in sorted(np.unique(zid[valid])):
  for fineid in sorted(np.unique(fine[valid&(zid==z)])):
   m=valid&(zid==z)&(fine==fineid);v=m&(price!=N);d=dist[v];q=price[v];writer.writerow([z,fineid,int(m.sum()),int(v.sum()),float(q.mean()) if len(q) else '',float(np.median(q)) if len(q) else '',float(np.median(d)) if len(d) else '',float(np.quantile(d,.9)) if len(d) else '',int((d<=50).sum()),int((d<=100).sum()),int((method[v]==1).sum()),int((method[v]==2).sum())])
(out/'image_segment_provenance_PRIVATE.json').write_text(json.dumps(prov,indent=2))
(out/'surface_summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
