"""New-input extraction only, previous masks read for comparison, never recomputed."""
import numpy as np,json,sys,hashlib,time
from pathlib import Path
from scipy import ndimage as ndi
from osgeo import gdal,ogr
gdal.UseExceptions()
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for x in iter(lambda:f.read(2**20),b''):h.update(x)
 return dict(name=Path(p).name,sha256=h.hexdigest(),bytes=Path(p).stat().st_size)
def raster(path,a,ds):
 d=gdal.GetDriverByName('GTiff').Create(str(path),ds.RasterXSize,ds.RasterYSize,1,gdal.GDT_Byte,options=['COMPRESS=DEFLATE','TILED=YES'])
 d.SetGeoTransform(ds.GetGeoTransform());d.SetProjection(ds.GetProjection());d.GetRasterBand(1).SetNoDataValue(0);d.GetRasterBand(1).WriteArray(a.astype(np.uint8));d=None
def thin(a):
 a=np.pad(a,1)
 passes=0
 while True:
  removed=0
  for step in (0,1):
   c=a[1:-1,1:-1];p=[a[:-2,1:-1],a[:-2,2:],a[1:-1,2:],a[2:,2:],a[2:,1:-1],a[2:,:-2],a[1:-1,:-2],a[:-2,:-2]]
   n=p[0].astype(np.uint8);t=(~p[7]&p[0]).astype(np.uint8)
   for i in range(1,8):n+=p[i];t+=~p[i-1]&p[i]
   if step==0:cond=~(p[0]&p[2]&p[4]) & ~(p[2]&p[4]&p[6])
   else:cond=~(p[0]&p[2]&p[6]) & ~(p[0]&p[4]&p[6])
   m=c&(n>=2)&(n<=6)&(t==1)&cond
   k=int(m.sum());removed+=k;c[m]=False
  passes+=1
  if not removed:break
  if passes>1000:raise RuntimeError('thinning nonconvergence')
 return a[1:-1,1:-1],passes
def graph(sk):
 h,w=sk.shape;y,x=np.where(sk);nodes=set((y*w+x).tolist())
 def nei(v):
  yy,xx=divmod(v,w);r=[]
  for dy,dx in [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]:
   if not (0<=xx+dx<w and 0<=yy+dy<h):continue
   u=v+dy*w+dx
   if u in nodes and not (dy and dx and ((v+dy*w in nodes) or (v+dx in nodes))):r.append(u)
  return r
 adj={v:nei(v) for v in nodes};edge_count=sum(map(len,adj.values()))//2;seen=set();paths=[]
 for v in sorted(nodes,key=lambda u:(len(adj[u])==2,u)):
  for u in adj[v]:
   e=(min(v,u),max(v,u))
   if e in seen:continue
   seen.add(e);path=[v,u];prev,cur=v,u
   while len(adj[cur])==2:
    nxt=next(k for k in adj[cur] if k!=prev);e=(min(cur,nxt),max(cur,nxt))
    if e in seen:break
    seen.add(e);path.append(nxt);prev,cur=cur,nxt
   paths.append(path)
 assert len(seen)==edge_count and sum(len(p)-1 for p in paths)==edge_count
 return paths,edge_count,sum(not a for a in adj.values())
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(cfg['private_out']);out.mkdir(parents=True,exist_ok=False)
 m=gdal.Open(cfg['mosaic']);s=gdal.Open(cfg['support']);old={c:gdal.Open(cfg['old_'+c]) for c in ('blue','red')}
 for d in [s,*old.values()]:
  assert d.RasterXSize==m.RasterXSize and d.RasterYSize==m.RasterYSize and np.allclose(d.GetGeoTransform(),m.GetGeoTransform(),rtol=0,atol=1e-10) and d.GetSpatialRef().IsSame(m.GetSpatialRef())
 gt=m.GetGeoTransform();h,w=m.RasterYSize,m.RasterXSize
 support=s.ReadAsArray()>0
 a=np.zeros((h,w),bool);b=np.zeros_like(a);th=cfg['thresholds']
 for y in range(0,h,256):
  n=min(256,h-y);r,g,bl=m.ReadAsArray(0,y,w,n).astype(np.int16)
  a[y:y+n]=((bl-r>th['blue_minus_red_gt'])&(bl-g>th['blue_minus_green_gt']))&support[y:y+n]
  b[y:y+n]=((r-bl>th['red_minus_blue_gt'])&(r-g>th['red_minus_green_gt']))&support[y:y+n]
 assert not np.any(a&b)
 gp=ogr.GetDriverByName('GPKG').CreateDataSource(str(out/'road_candidates_PRIVATE.gpkg'));ly=gp.CreateLayer('candidate_lines',m.GetSpatialRef(),ogr.wkbLineString)
 for name,tp in [('candidate_id',ogr.OFTString),('color',ogr.OFTString),('length_m',ogr.OFTReal),('raw_value',ogr.OFTReal),('status',ogr.OFTString)]:
  ly.CreateField(ogr.FieldDefn(name,tp))
 result={};prior=json.loads(Path(cfg['old_audit']).read_text())
 # Synthetic self-check crosses and cycles; no historical data reprocessing.
 z=np.zeros((9,9),bool);z[2:7,3:6]=True;t,it=thin(z);assert t.any() and not (t&~z).any();graph(t)
 for color,mask in [('blue',a),('red',b)]:
  t0=time.time();previous=(old[color].ReadAsArray()>0);common=previous&support
  intersection=int((mask&common).sum());union=int((mask|common).sum())
  lab,k=ndi.label(mask,structure=np.ones((3,3),bool));sizes=np.bincount(lab.ravel());keep=sizes>=cfg['component_min_pixels'];keep[0]=False;filtered=keep[lab];del lab
  closed=ndi.binary_closing(filtered,structure=np.ones((cfg['closing_size'],cfg['closing_size']),bool))&support
  sk,npass=thin(closed);assert not (sk&~closed).any()
  raster(out/(color+'_mask_PRIVATE.tif'),mask,m);raster(out/(color+'_skeleton_PRIVATE.tif'),sk,m)
  paths,edges,isolated=graph(sk);count=0;total=0.;dropped=0
  ly.StartTransaction()
  for path in paths:
   line=ogr.Geometry(ogr.wkbLineString)
   for v in path:
    y,x=divmod(v,w);xx,yy=gdal.ApplyGeoTransform(gt,x+.5,y+.5);line.AddPoint_2D(xx,yy)
   simple=line.Simplify(cfg['line_simplify_m'])
   if simple is None or simple.GetPointCount()<2 or simple.Length()<cfg['line_min_m']:dropped+=1;continue
   L=simple.Length();count+=1;total+=L;feat=ogr.Feature(ly.GetLayerDefn());feat.SetField('candidate_id',f'{color}_{count:05d}');feat.SetField('color',color);feat.SetField('length_m',L);feat.SetField('status','unverified_candidate');feat.SetGeometry(simple);assert ly.CreateFeature(feat)==0
  ly.CommitTransaction()
  result[color]={'new_mask_pixels':int(mask.sum()),'old_mask_total_pixels':int(previous.sum()),'old_mask_supported_pixels':int(common.sum()),'intersection':intersection,'union':union,'mask_iou_within_new_support':intersection/union if union else None,'old_reported_skeleton_pixels':prior['colors'][color]['skeleton_nonzero_pixels'],'old_reported_segments':prior['colors'][color]['candidate_segments'],'components_before_filter':int(k),'components_kept':int(keep.sum()),'filtered_pixels':int(filtered.sum()),'closed_pixels':int(closed.sum()),'new_skeleton_pixels':int(sk.sum()),'thinning_passes':npass,'graph_edges':edges,'graph_paths':len(paths),'isolated_skeleton_pixels':isolated,'short_paths_dropped':dropped,'new_candidate_segments':count,'candidate_length_m':round(total,3),'geom_status':'unverified','elapsed_s':round(time.time()-t0,2)}
  print(color,result[color],flush=True)
 gp=None;check=ogr.Open(str(out/'road_candidates_PRIVATE.gpkg'));l=check.GetLayer(0);n=l.GetFeatureCount();null=sum(1 for f in l if f.GetField('raw_value') is None);assert n==sum(v['new_candidate_segments'] for v in result.values())==null
 summary={'version':cfg['version'],'input_manifest':[digest(cfg[k]) for k in ('mosaic','support','old_blue','old_red','old_audit')],'supported_pixels':int(support.sum()),'colors':result,'candidate_feature_count':n,'raw_value_null_features':null,'price_adopted':0,'notes':'new RGB candidate extraction with historic single-image diagnostic thresholds; original old mosaic mask extraction config not recovered. IoU confounds changed source and method. Morphology port uses Zhang-Suen; no road classification accuracy claim. All private geometry/rasters stored separately.'}
 Path(cfg['public_out'],'color_vector_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 print('PASS new candidate vector feature count and null raw invariant',n)
if __name__=='__main__':main()
