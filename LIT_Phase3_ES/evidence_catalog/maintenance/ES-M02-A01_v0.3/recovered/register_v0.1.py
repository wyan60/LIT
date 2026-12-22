import argparse,json,hashlib
from pathlib import Path
import geopandas as g
import numpy as np,cv2
from PIL import Image
from pyproj import Transformer
from shapely.geometry import box
from scipy.ndimage import distance_transform_edt
from scipy.signal import fftconvolve
p=argparse.ArgumentParser();p.add_argument('image');p.add_argument('roads');p.add_argument('--center',required=True);p.add_argument('--roads-crs');p.add_argument('--work-crs',default='EPSG:30169');p.add_argument('--scale-pixels',type=float,required=True);p.add_argument('--scale-metres',type=float,default=30);p.add_argument('--radius',type=float,default=900);p.add_argument('--share-url',default='');p.add_argument('--out',required=True);a=p.parse_args()
if min(a.scale_pixels,a.scale_metres,a.radius)<=0: p.error('positive scale and radius required')
r=json.loads(Path(a.center).read_text()); x,y=Transformer.from_crs(4326,a.work_crs,always_xy=True).transform(r['longitude'],r['latitude']); s=a.scale_metres/a.scale_pixels
im=np.array(Image.open(a.image).convert('RGB')); h,w=im.shape[:2]; pad=int(np.ceil(a.radius/s)); H=h+2*pad; W=w+2*pad
if H*W>35_000_000: p.error('search raster too large; reduce radius')
gdf=g.read_file(a.roads); gdf=gdf.set_crs(a.roads_crs,allow_override=True) if a.roads_crs else gdf
if gdf.crs is None: p.error('roads CRS missing; specify --roads-crs')
gdf=gdf.to_crs(a.work_crs);gdf=gdf[gdf.intersects(box(x-W*s/2,y-H*s/2,x+W*s/2,y+H*s/2))]
canvas=np.zeros((H,W),np.uint8)
for geom in gdf.geometry:
 if geom is None or geom.is_empty: continue
 for line in (geom.geoms if geom.geom_type=='MultiLineString' else [geom]):
  if line.geom_type!='LineString': continue
  c=np.array(line.coords); pts=np.round(np.c_[(c[:,0]-x)/s+W/2,(y-c[:,1])/s+H/2]).astype('int32');cv2.polylines(canvas,[pts],False,1,1)
red,green,blue=im.astype(int).transpose(2,0,1); mask=((blue-red>65)&(blue-green>35))|((red-blue>85)&(red-green>65));mask[:80,:80]=False;mask[-45:,-75:]=False
if not mask.any() or not canvas.any(): p.error('no candidate lines')
D=distance_transform_edt(~mask); score=np.exp(-D**2/(2*4**2)).astype('float32'); c=canvas.astype('float32'); f=fftconvolve(c,score[::-1,::-1],mode='valid');n=fftconvolve(c,np.ones((h,w),np.float32),mode='valid');q=f/np.maximum(n,1);q[n<500]=-1
j,i=np.unravel_index(q.argmax(),q.shape)
if q[j,i]<0: p.error('insufficient reference pixels')
out=Path(a.out);out.mkdir(parents=True,exist_ok=True);m=canvas[j:j+h,i:i+w]>0;overlay=im.copy();overlay[m]=[255,0,255];Image.fromarray(overlay).save(out/'overlay.png');Image.fromarray(im).save(out/'registered.png');dx=(i-pad)*s;dy=-(j-pad)*s;cx=x+dx;cy=y+dy
(out/'registered.pgw').write_text('\n'.join(map(str,[s,0,0,-s,cx-(w-1)*s/2,cy+(h-1)*s/2]))+'\n');from pyproj import CRS
(out/'registered.prj').write_text(CRS.from_user_input(a.work_crs).to_wkt());result={'status':'REVIEW_REQUIRED','center_record':r,'share_url':a.share_url,'image_sha256':hashlib.sha256(Path(a.image).read_bytes()).hexdigest(),'roads':a.roads,'work_crs':a.work_crs,'scale_m_per_pixel':s,'rotation':0,'dx_m':dx,'dy_m':dy,'median_m':float(np.median(D[m])*s),'within_5m':float(np.mean(D[m]*s<=5)),'score':float(q[j,i]),'edge_candidate':bool(min(i,j,2*pad-i,2*pad-j)*s<30),'center_xy':[cx,cy]};(out/'audit.json').write_text(json.dumps(result,indent=2,ensure_ascii=False));print(json.dumps(result,indent=2))
