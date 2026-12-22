#!/usr/bin/env python3
import json,math,hashlib,pathlib,sys,csv
import numpy as np
from osgeo import gdal,ogr,osr
from scipy.spatial import cKDTree
gdal.UseExceptions();ogr.UseExceptions()
C=json.load(open(sys.argv[1]));P=pathlib.Path(sys.argv[2]);V=pathlib.Path(sys.argv[3]);P.mkdir(exist_ok=True,parents=True);V.mkdir(exist_ok=True,parents=True)
def dig(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
inputs={k:{"name":pathlib.Path(C[k]).name,"sha256":dig(C[k]),"bytes":pathlib.Path(C[k]).stat().st_size} for k in ["source","boundary","baseline","landscape","z03"]}
ds=gdal.Open(C["baseline"]);la=gdal.Open(C["landscape"]);zo=gdal.Open(C["z03"]);g=ds.GetGeoTransform();w,h=ds.RasterXSize,ds.RasterYSize
assert g==la.GetGeoTransform()==zo.GetGeoTransform() and all(ds.GetSpatialRef().IsSame(x.GetSpatialRef()) for x in (la,zo))
raw0,d0,cand,fid0,status0=ds.ReadAsArray();valid=status0!=-9999;old=status0==1
r,c=np.nonzero(valid);Q=np.c_[g[0]+(c+.5)*g[1],g[3]+(r+.5)*g[5]]
roads=ogr.Open(C["source"]);layer=roads.GetLayer();assert layer.GetSpatialRef().IsSame(ds.GetSpatialRef())
aa=[];bb=[];ff=[];vals={}
def parts(g):
 if g.GetGeometryName()=='LINESTRING':yield np.array(g.GetPoints())[:,:2]
 else:
  for i in range(g.GetGeometryCount()):yield from parts(g.GetGeometryRef(i))
for f in layer:
 fid=int(f[C["source_field"]]);raw=float(f[C["raw_field"]]);assert raw>0 and fid not in vals;vals[fid]=raw
 for p in parts(f.GetGeometryRef()):
  for a,b in zip(p[:-1],p[1:]):
   n=max(1,math.ceil(np.linalg.norm(b-a)/C["search_subsegment_max_m"]));v=np.linspace(a,b,n+1);aa.extend(v[:-1]);bb.extend(v[1:]);ff.extend([fid]*n)
A=np.array(aa);B=np.array(bb);F=np.array(ff);M=(A+B)/2;T=cKDTree(M);H=float(np.max(np.linalg.norm(B-A,axis=1))/2)
def dist(q,ii):
 v=B[ii]-A[ii];w=q-A[ii];den=np.sum(v*v,axis=-1);s=np.divide(np.sum(v*w,axis=-1),den,out=np.zeros_like(den),where=den>0);return np.linalg.norm(w-np.clip(s,0,1)[...,None]*v,axis=-1)
nd=np.empty(len(Q));nf=np.empty(len(Q),int);ties=0
for start in range(0,len(Q),3000):
 stop=min(start+3000,len(Q));q=Q[start:stop];_,ii=T.query(q);upper=dist(q,ii);near=T.query_ball_point(q,upper+H+1e-8)
 for j,ids in enumerate(near):
  ids=np.array(ids);dd=dist(q[j],ids);m=dd.min();t=F[ids[np.isclose(dd,m,atol=1e-7,rtol=0)]];nf[start+j]=t.min();nd[start+j]=m;ties+=int(len(set(t))>1)
 print(f"{stop}/{len(Q)}",flush=True)
errs=[]
for i in np.linspace(0,len(Q)-1,80,dtype=int):
 d=dist(Q[i],np.arange(len(A)));errs.append(abs(d.min()-nd[i]))
assert max(errs)<1e-6
# Rasterize current N03 2026 municipal polygons on exact same 10m grid.
boundary=ogr.Open('/vsizip/'+str(pathlib.Path(C["boundary"]).resolve())+'/'+C["boundary_layer"]);bl=boundary.GetLayer();bl.SetAttributeFilter("N03_007 = '"+C["boundary_code"]+"'")
src=bl.GetSpatialRef().Clone();src.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);dst=ds.GetSpatialRef().Clone();dst.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);ct=osr.CoordinateTransformation(src,dst)
mem=ogr.GetDriverByName('Memory').CreateDataSource('boundary');ml=mem.CreateLayer('municipality',dst,ogr.wkbUnknown)
for f in bl:
 geom=f.GetGeometryRef().Clone();geom.Transform(ct);of=ogr.Feature(ml.GetLayerDefn());of.SetGeometry(geom);ml.CreateFeature(of)
assert ml.GetFeatureCount()>0
mask=gdal.GetDriverByName('MEM').Create('',w,h,1,gdal.GDT_Byte);mask.SetGeoTransform(g);mask.SetProjection(ds.GetProjection());gdal.RasterizeLayer(mask,[1],ml,burn_values=[1]);modern=valid&(mask.ReadAsArray()>0)
D=np.full((h,w),-9999.,float);D[r,c]=nd
Fid=np.full((h,w),-9999.,float);Fid[r,c]=nf
raw=np.full((h,w),-9999.,float);rr,cc=np.nonzero(modern);raw[modern]=[vals[int(x)] for x in Fid[modern]]
Fid[~modern]=-9999
st=np.full((h,w),-9999.,float);st[valid]=3;st[modern]=1
common=old&modern
assert np.all(raw[modern]>0) and np.all(raw[~modern]==-9999) and np.all(Fid[~modern]==-9999)
def stats(a):return {k:round(float(x),5) for k,x in zip(['min','p25','p50','p75','p90','p95','max'],np.percentile(a,[0,25,50,75,90,95,100]))}
data={"version":C["version"],"inputs":inputs,"source_feature_count":len(vals),"boundary_parts":ml.GetFeatureCount(),"valid_cells":int(valid.sum()),"old_2015_inside":int(old.sum()),"new_2026_inside":int(modern.sum()),"inside_both":int(common.sum()),"newly_inside":int((modern&~old).sum()),"newly_outside":int((old&~modern).sum()),"distance_abs_change_common_m":stats(np.abs(D[common]-d0[common])),"nearest_fid_changed_common":int((Fid[common]!=fid0[common]).sum()),"nearest_raw_changed_common":int((raw[common]!=raw0[common]).sum()),"raw_same_common":int((raw[common]==raw0[common]).sum()),"modern_distance_m":stats(D[modern]),"new_tie_cells_all_roi":ties,"exact_check":{"n":len(errs),"max_abs_error_m":float(max(errs)),"pass":True},"proximity_counts":[{"scenario_m":x,"old_2015_count":int((old&(d0<=x)).sum()),"new_2026_count":int((modern&(D<=x)).sum())} for x in C["distance_scenarios_m"]],"boundary_no_raw_leak":True,"production_price_count":0,"decision":C["decision"]}
o=gdal.GetDriverByName('GTiff').Create(str(V/"diagnostic_10m_v021.tif"),w,h,5,gdal.GDT_Float64,options=["COMPRESS=DEFLATE"]);o.SetGeoTransform(g);o.SetProjection(ds.GetProjection())
for i,(ar,name) in enumerate([(raw,'ROSEN_K_raw_unapproved'),(D,'official_nearest_distance_m_grid_transform'),(cand,'unverified_image_candidate_distance_unchanged'),(Fid,'official_source_fid_diagnostic'),(st,'diagnostic_status_1_raw_3_current_boundary_outside')],1):
 band=o.GetRasterBand(i);band.SetNoDataValue(-9999);band.SetDescription(name);band.WriteArray(ar)
o.SetMetadata({"PRICE_UNIT":"UNVERIFIED","PRODUCTION_ASSIGNMENT":"NONE","SOURCE_YEAR":"2026","BOUNDARY_YEAR":"2026","METHOD_VERSION":"0.2.1","DISTANCE_LIMIT":"UNAPPROVED"});o=None
# Private raw diagnostics for review, no public values.
rows=[]
for typ,ar in [('Z03',zo.ReadAsArray()),('Fine15',la.GetRasterBand(3).ReadAsArray())]:
 for key in np.unique(ar[valid]):
  z=valid&(ar==key);m=z&modern
  rows.append({"axis":typ,"id":int(key),"cell_count":int(z.sum()),"diagnostic_inside":int(m.sum()),"missing":int((z&~modern).sum()),"raw_mean_unapproved":float(raw[m].mean()) if m.any() else None,"distance_mean_m":float(D[m].mean()) if m.any() else None})
with open(V/"z03_fine15_diagnostic_private.csv","w",newline="") as f:
 wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
json.dump(data,open(P/"modern_grid_result.json","w"),indent=2);print(json.dumps(data,indent=2),flush=True)
