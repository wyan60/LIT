#!/usr/bin/env python3
"""Private diagnostic overlays for MapLibre ImageSource. No approved prices."""
import csv,sys,json,pathlib,hashlib
import numpy as np
from osgeo import gdal
from pyproj import Transformer
from PIL import Image
gdal.UseExceptions()
baseline=pathlib.Path(sys.argv[1]);margin=pathlib.Path(sys.argv[2]);scenarios=pathlib.Path(sys.argv[3]);out=pathlib.Path(sys.argv[4]);out.mkdir(parents=True,exist_ok=True)
a=gdal.Open(str(baseline));b=gdal.Open(str(margin));assert a.GetGeoTransform()==b.GetGeoTransform() and a.GetSpatialRef().IsSame(b.GetSpatialRef())
g=a.GetGeoTransform();w,h=a.RasterXSize,a.RasterYSize
_,d,_,_,s=a.ReadAsArray();vm=b.GetRasterBand(4).ReadAsArray().astype(float);ok=s==1;valid=s!=-9999
r,c=np.mgrid[:h,:w];x=g[0]+(c+.5)*g[1];y=g[3]+(r+.5)*g[5]
# Four geographic image corners, top-left, top-right, bottom-right, bottom-left.
corn=np.array([[g[0],g[3]],[g[0]+w*g[1],g[3]],[g[0]+w*g[1],g[3]+h*g[5]],[g[0],g[3]+h*g[5]]])
t=Transformer.from_crs(32654,4326,always_xy=True);lon,lat=t.transform(corn[:,0],corn[:,1]);coords=np.c_[lon,lat]
m=Transformer.from_crs(32654,3857,always_xy=True);xx,yy=m.transform(corn[:,0],corn[:,1]);mc=np.c_[xx,yy]
u=(c+.5)/w;v=(r+.5)/h;actual=np.stack(m.transform(x,y),axis=-1)
# Image source rendered as quad triangulated. Evaluate both diagonal interpolations, conservative max.
p=np.where((u+v<=1)[...,None],mc[0]+u[...,None]*(mc[1]-mc[0])+v[...,None]*(mc[3]-mc[0]),mc[2]+(1-u)[...,None]*(mc[3]-mc[2])+(1-v)[...,None]*(mc[1]-mc[2]))
p2=np.where((u>=v)[...,None],mc[0]+u[...,None]*(mc[1]-mc[0])+v[...,None]*(mc[2]-mc[1]),mc[0]+u[...,None]*(mc[2]-mc[3])+v[...,None]*(mc[3]-mc[0]))
err=np.maximum(np.linalg.norm(actual-p,axis=-1),np.linalg.norm(actual-p2,axis=-1))
rows=list(csv.DictReader(open(scenarios)));manifest=[]
for row in rows:
 t0=float(row['scenario_distance_m']);e=float(row['hypothetical_query_shift_m'])
 nominal=ok&(d<=t0);guard=ok&(d+e<=t0)&(vm>2*e+1e-7)
 # margin float32 storage can alter exact classification at floating-point boundary; require agreement before output.
 assert int(nominal.sum())==int(row['nominal_proximity_cells'])
 assert int(guard.sum())==int(row['distance_and_value_margin_cells']), (row,int(guard.sum()))
 rgba=np.zeros((h,w,4),np.uint8)
 rgba[valid&~ok]=(120,125,133,100);rgba[ok]=(170,95,62,138);rgba[nominal]=(245,173,56,180);rgba[guard]=(22,142,123,210)
 name=f"diagnostic_t{int(t0):03d}_e{int(e):02d}.png";Image.fromarray(rgba,'RGBA').save(out/name,optimize=True)
 manifest.append({"distance_m":int(t0),"shift_m":int(e),"file":name,"nominal":int(nominal.sum()),"guarded":int(guard.sum()),"inside":int(ok.sum()),"sha256":hashlib.sha256((out/name).read_bytes()).hexdigest()})
meta={"version":"0.2.1","label":"diagnostic only / not production price","coordinates":coords.tolist(),"scenario_assets":manifest}
(out/"overlay_manifest_PRIVATE.json").write_text(json.dumps(meta,indent=2))
result={"shape":[h,w],"overlay_count":len(manifest),"scenario_count_agreement":True,"quad_interpolation_error_webmercator_m":{"max":float(err.max()),"p95":float(np.percentile(err,95)),"median":float(np.median(err))},"notes":"Web Mercator planar distance compared at cell centers, both triangulations. This is image-overlay reprojection approximation only, not source position accuracy. MapLibre live display untested."}
print(json.dumps(result,indent=2))
