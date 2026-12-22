import json,sys,collections,math
from pathlib import Path
import numpy as np
from osgeo import gdal,ogr,osr
from scipy import ndimage
gdal.UseExceptions();ogr.UseExceptions()
c=json.loads(Path(sys.argv[1]).read_text());out=Path(c['private_out']);out.mkdir(exist_ok=False)
src=ogr.Open(c['official']);roads=src.GetLayer(0);srs=roads.GetSpatialRef().Clone();srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
bd=ogr.Open('/vsizip/'+str(Path(c['boundary']).resolve())+'/'+c['boundary_layer']);bl=bd.GetLayer();bs=bl.GetSpatialRef().Clone();bs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);tx=osr.CoordinateTransformation(bs,srs)
parts=collections.defaultdict(list)
for f in bl:
 co=f['N03_007']
 if co not in c['target_codes']:continue
 g=f.GetGeometryRef().Clone();g.Transform(tx)
 if not g.IsValid():g=g.MakeValid()
 parts[co].append(g)
municipal={}
for co,gs in parts.items():
 u=ogr.Geometry(ogr.wkbMultiPolygon)
 for g in gs:
  if g.GetGeometryName()=='POLYGON':u.AddGeometry(g)
  elif g.GetGeometryName()=='MULTIPOLYGON':
   for i in range(g.GetGeometryCount()):u.AddGeometry(g.GetGeometryRef(i))
 municipal[co]=u.UnionCascaded()
 assert municipal[co] is not None and not municipal[co].IsEmpty()
# Count by actual road length, rather than selecting a centroid only.
fuj=municipal['14205'];total=inside=0.;fully=partial=outside=0
for f in roads:
 g=f.GetGeometryRef();L=g.Length();total+=L
 v=g.Intersection(fuj).Length() if g.Intersects(fuj) else 0.;inside+=v
 if v<=1e-7:outside+=1
 elif v>=L-1e-7:fully+=1
 else:partial+=1
print('Municipal overlap test',fully,partial,outside,total,inside,flush=True)
m=gdal.Open(c['mosaic']);gt=m.GetGeoTransform();tiles=json.loads(Path(c['tiles']).read_text());tile_res=[]
for t in tiles:
 x,y=t['offset_px'];w,h=t['width'],t['height'];poly=ogr.Geometry(ogr.wkbPolygon);ring=ogr.Geometry(ogr.wkbLinearRing)
 for dx,dy in [(0,0),(w,0),(w,h),(0,h),(0,0)]:
  a,b=gdal.ApplyGeoTransform(gt,x+dx,y+dy);ring.AddPoint_2D(a,b)
 poly.AddGeometry(ring);a=poly.GetArea()
 r={'tile_id':t['tile_id'],'municipality_area_percent':{co:100*poly.Intersection(g).GetArea()/a if poly.Intersects(g) else 0 for co,g in municipal.items()}}
 # Check raster line projection against geometry samples (pixel centres +/- rasterization quantization).
 tile=np.load(Path(c['tiles']).parent/f"tile_{t['tile_id']:02d}_PRIVATE.npz");dist=ndimage.distance_transform_edt(~tile['official']);inv=gdal.InvGeoTransform(gt)
 roads.SetSpatialFilter(poly);roads.ResetReading();dd=[]
 def segs(g):
  if g.GetGeometryName()=='LINESTRING':yield np.array(g.GetPoints())[:,:2]
  else:
   for i in range(g.GetGeometryCount()):yield from segs(g.GetGeometryRef(i))
 for f in roads:
  for v in segs(f.GetGeometryRef()):
   for one,two in zip(v[:-1],v[1:]):
    n=max(1,int(math.ceil(np.linalg.norm(two-one)/2)))
    for a,b in np.linspace(one,two,n+1):
     xx,yy=gdal.ApplyGeoTransform(inv,float(a),float(b));cx=int(math.floor(xx-x));cy=int(math.floor(yy-y))
     if 1<=cx<w-1 and 1<=cy<h-1:dd.append(float(dist[cy,cx]))
 roads.SetSpatialFilter(None)
 r['geometry_sample_n']=len(dd);r['max_raster_pixel_distance']=max(dd) if dd else None;r['p95_raster_pixel_distance']=float(np.quantile(dd,.95)) if dd else None;tile_res.append(r)
(out/'tiles_boundary_geometry_PRIVATE.json').write_text(json.dumps(tile_res,indent=2)+'\n')
summary={'version':c['version'],'official_features':fully+partial+outside,'line_length_inside_fujisawa_pct':100*inside/total,'fully_inside_features':fully,'partly_inside_features':partial,'outside_features':outside,'tile_municipality_area_percent_anonymous':[{'tile':r['tile_id'],'proportions':r['municipality_area_percent']} for r in tile_res],'affine_raster_geometry_sample_count':sum(r['geometry_sample_n'] for r in tile_res),'max_raster_pixel_distance':max(r['max_raster_pixel_distance'] for r in tile_res if r['max_raster_pixel_distance'] is not None),'notes':'Geometric rasterization compared to actual projected geometry; supports internal projection/raster consistency but not field accuracy or independent image registration. N03 2026 attribution MLIT, processed for boundary test.'}
Path(c['public_out'],'source_boundary_summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
