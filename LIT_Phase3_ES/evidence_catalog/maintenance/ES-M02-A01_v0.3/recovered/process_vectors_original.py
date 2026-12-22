import rasterio,cv2,numpy as np,json,os
from skimage.morphology import skeletonize
from shapely.geometry import LineString,mapping
from pyproj import Transformer
from PIL import Image
p='/mnt/data/'; out=p+'M02_vectors/'; features=[]; stats={}; tr=Transformer.from_crs(32654,4326,always_xy=True)
for color in ['blue','red']:
 with rasterio.open(p+'ES-M02_'+color+'_candidate.tif') as d:
  a=d.read(1)>0; profile=d.profile; t=d.transform
 # remove only tiny components, preserve short roads; close small gaps
 n,l,s,c=cv2.connectedComponentsWithStats(a.astype('uint8'),8); keep=s[:,4]>=12; keep[0]=False; b=keep[l]; del l
 b=cv2.morphologyEx(b.astype('uint8'),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); sk=skeletonize(b>0); del b
 profile.update(dtype='uint8',compress='deflate',nodata=0)
 with rasterio.open(out+color+'_skeleton.tif','w',**profile) as d:d.write(sk.astype('uint8'),1)
 ys,xs=np.where(sk); w=sk.shape[1]; nodes=set((ys*w+xs).tolist()); offsets=[-w-1,-w,-w+1,-1,1,w-1,w,w+1]
 def neighbors(v):
  y,x=divmod(v,w); r=[]
  for dy,dx in [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]:
   if not 0<=x+dx<w:continue
   u=v+dy*w+dx
   if u in nodes and not (dy and dx and (v+dy*w in nodes or v+dx in nodes)):r.append(u)
  return r
 adj={v:neighbors(v) for v in nodes}; visited=set(); count=0; length=0
 for v in sorted(nodes,key=lambda v:len(adj[v])==2):
  for u in adj[v]:
   edge=(min(v,u),max(v,u))
   if edge in visited:continue
   visited.add(edge); path=[v,u]; prev=v; cur=u
   while len(adj[cur])==2:
    nxt=next(q for q in adj[cur] if q!=prev); e=(min(cur,nxt),max(cur,nxt))
    if e in visited:break
    visited.add(e); path.append(nxt);prev,cur=cur,nxt
   if len(path)<2:continue
   xy=[t*(q%w+.5,q//w+.5) for q in path]; line=LineString(xy).simplify(.35); L=line.length
   if L<2:continue
   count+=1;length+=L; lonlat=[tr.transform(*q) for q in line.coords]; features.append({'type':'Feature','geometry':mapping(LineString(lonlat)),'properties':{'id':color+'_'+str(count),'color':color,'length_m':round(L,2),'price_yen_m2':None,'status':'unverified_candidate'}})
 stats[color]={'input_pixels':int(a.sum()),'skeleton_pixels':int(sk.sum()),'segments':count,'length_m':round(length,1)}
 print(color,stats[color],flush=True)
json.dump({'type':'FeatureCollection','features':features},open(out+'road_candidates.geojson','w'));json.dump(stats,open(out+'audit.json','w'),indent=2)
with rasterio.open(out+'blue_skeleton.tif') as d:b=d.read(1)>0
with rasterio.open(out+'red_skeleton.tif') as d:r=d.read(1)>0
im=np.full((*b.shape,3),255,np.uint8);im[cv2.dilate(b.astype('uint8'),np.ones((3,3),np.uint8))>0]=[20,65,210];im[cv2.dilate(r.astype('uint8'),np.ones((3,3),np.uint8))>0]=[220,30,30]; Image.fromarray(im).resize((1448,1611),Image.Resampling.LANCZOS).save(out+'preview.png')
