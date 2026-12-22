import json,sys,math,collections
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt
from osgeo import gdal,ogr,osr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
gdal.UseExceptions();ogr.UseExceptions()
c=json.loads(Path(sys.argv[1]).read_text());out=Path(c['private_out']);out.mkdir(exist_ok=False);m=gdal.Open(c['mosaic']);gt=m.GetGeoTransform();inv=gdal.InvGeoTransform(gt);px=math.hypot(gt[1],gt[4]);py=math.hypot(gt[2],gt[5]);ref=ogr.Open(c['official']);roads=ref.GetLayer();assert roads.GetSpatialRef().IsSame(m.GetSpatialRef())
bd=ogr.Open('/vsizip/'+str(Path(c['boundary']).resolve())+'/'+c['boundary_layer']);bl=bd.GetLayer();srs=roads.GetSpatialRef().Clone();srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);bs=bl.GetSpatialRef().Clone();bs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);tx=osr.CoordinateTransformation(bs,srs)
parts=collections.defaultdict(list)
for f in bl:
 code=f['N03_007']
 if code not in c['target_codes']:continue
 g=f.GetGeometryRef().Clone();g.Transform(tx)
 if not g.IsValid():g=g.MakeValid()
 parts[code].append(g)
municipal={}
for code,gs in parts.items():
 u=ogr.Geometry(ogr.wkbMultiPolygon)
 for g in gs:
  if g.GetGeometryName()=='POLYGON':u.AddGeometry(g)
  elif g.GetGeometryName()=='MULTIPOLYGON':
   for j in range(g.GetGeometryCount()):u.AddGeometry(g.GetGeometryRef(j))
 municipal[code]=u.UnionCascaded()
fuj=municipal['14205'];mem=ogr.GetDriverByName('Memory').CreateDataSource('');ml=mem.CreateLayer('fuj',srs,ogr.wkbMultiPolygon);f=ogr.Feature(ml.GetLayerDefn());f.SetGeometry(fuj);ml.CreateFeature(f)
b=gdal.Open(c['blue']);r=gdal.Open(c['red']);fixed_dy,fixed_dx=map(int,np.load(c['fixed_transfer'])['shift_candidate_to_reference_row_col_px']);loc={x['tile_id']:x for x in json.loads(Path(c['local_results']).read_text())};margin=c['margin_px'];res=[]
def polygon(x,y,w,h):
 p=ogr.Geometry(ogr.wkbPolygon);ring=ogr.Geometry(ogr.wkbLinearRing)
 for a,b in [(0,0),(w,0),(w,h),(0,h),(0,0)]:ring.AddPoint_2D(*gdal.ApplyGeoTransform(gt,x+a,y+b))
 p.AddGeometry(ring);return p
def segments(g):
 name=g.GetGeometryName()
 if name in ('LINESTRING','LINEARRING'):yield g.GetPoints()
 else:
  for j in range(g.GetGeometryCount()):yield from segments(g.GetGeometryRef(j))
def xy_segments(g,x,y):
 return [np.array([gdal.ApplyGeoTransform(inv,*p[:2]) for p in seg])-[x+.5,y+.5] for seg in segments(g) if seg and len(seg)>1]
def dataset(x,y,w,h):
 z=gdal.GetDriverByName('MEM').Create('',w,h,1,gdal.GDT_Byte);origin=gdal.ApplyGeoTransform(gt,x,y);z.SetGeoTransform((origin[0],gt[1],gt[2],origin[1],gt[4],gt[5]));z.SetProjection(m.GetProjection());return z
for t in json.loads(Path(c['tiles']).read_text()):
 i=t['tile_id']
 if i not in c['tile_ids']:continue
 x,y=t['offset_px'];w,h=t['width'],t['height'];raw=np.load(Path(c['review_dir'],f'tile_{i:02d}_PRIVATE.npz'));mask=((b.ReadAsArray(x,y,w,h)>0)|(r.ReadAsArray(x,y,w,h)>0))&raw['support'];ls=loc[i]
 local_dx=round(ls['dx_pixel_axis_m']/px);local_dy=round(ls['dy_pixel_axis_m']/py)
 fig,axs=plt.subplots(1,3,figsize=(15.6,5.5),constrained_layout=True);rec={'tile_id':i,'placements':{},'fixed_minus_local_px':[fixed_dx-local_dx,fixed_dy-local_dy]}
 for ax,(key,dx,dy,title) in zip(axs,[('original',0,0,'Original'),('local',local_dx,local_dy,'Previous local peak (unapproved)'),('fixed',fixed_dx,fixed_dy,'Frozen common shift (unapproved)')]):
  xx,yy=x+dx,y+dy;poly=polygon(xx,yy,w,h);area=poly.GetArea()
  prop={co:float(100*poly.Intersection(g).GetArea()/area if poly.Intersects(g) else 0) for co,g in municipal.items()}
  z=dataset(xx-margin,yy-margin,w+2*margin,h+2*margin);assert gdal.RasterizeLayer(z,[1],roads,burn_values=[1])==0;line=z.ReadAsArray()>0
  zz=dataset(xx,yy,w,h);ml.ResetReading();assert gdal.RasterizeLayer(zz,[1],ml,burn_values=[1])==0;fm=zz.ReadAsArray()>0
  D=distance_transform_edt(~line,sampling=(py,px))[margin:margin+h,margin:margin+w] if line.any() else np.full((h,w),np.inf)
  def stats(which):
   n=int(which.sum());return {'n':n,'within3m':int((D[which]<=c['diagnostic_distance_m']).sum()),'within3m_pct':float((D[which]<=c['diagnostic_distance_m']).mean()*100) if n else None,'median_m':float(np.median(D[which])) if n and np.isfinite(D[which]).all() else None}
  rec['placements'][key]={'municipal_pct':prop,'native_reference_line_px':int(line[margin:margin+h,margin:margin+w].sum()),'all_skeleton':stats(mask),'inside_fujisawa_skeleton':stats(mask&fm),'outside_fujisawa_skeleton':stats(mask&~fm)}
  ax.imshow(raw['rgb']);ax.set_xlim(-.5,w-.5);ax.set_ylim(h-.5,-.5);ax.axis('off')
  roads.SetSpatialFilter(poly);roads.ResetReading();curves=[]
  for f in roads:curves.extend(xy_segments(f.GetGeometryRef(),xx,yy))
  roads.SetSpatialFilter(None);ax.add_collection(LineCollection(curves,colors='#dd008c',linewidths=1.05,alpha=.82))
  # Mark actual municipal boundary only where it crosses, no artificial tile-edge.
  edge=fuj.Boundary().Intersection(poly);ax.add_collection(LineCollection(xy_segments(edge,xx,yy),colors='#008944',linewidths=1.7,linestyles='dashed'))
  ax.set_title(title+'\nFujisawa footprint '+f"{prop['14205']:.1f}%",fontsize=10)
 fig.suptitle(f'PRIVATE Tile {i:02d} | Magenta: R8 Fujisawa reference; green dashed: 2026 municipal boundary',fontsize=13)
 fig.savefig(out/f'tile_{i:02d}_fixed_comparison_PRIVATE.png',dpi=145);plt.close(fig);res.append(rec)
(out/'comparison_PRIVATE.json').write_text(json.dumps(res,indent=2)+'\n')
public=[{k:v for k,v in t.items() if k!='fixed_minus_local_px'} for t in res]
p=Path(c['public_out'],'tile_review_summary.json');p.write_text(json.dumps({'version':c['version'],'tiles':public,'note':c['note'],'attribution':'MLIT National Land Numerical Information Administrative Area 2026, processed.'},indent=2)+'\n')
print(json.dumps(public,indent=2))
