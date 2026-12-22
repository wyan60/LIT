import json,sys
from pathlib import Path
from collections import Counter
import numpy as np
from osgeo import ogr,osr,gdal
from pyproj import Transformer
c=json.load(open(sys.argv[1])); dst=Path(c['private_out']);pub=Path(c['public_out'])
r=json.load(open(c['manifest'])); grid=json.load(open(c['grid']))
ds=gdal.Open(c['georef']);gt=ds.GetGeoTransform()
def xy(px,py):return [gt[0]+gt[1]*px+gt[2]*py,gt[3]+gt[4]*px+gt[5]*py]
s=osr.SpatialReference();s.ImportFromEPSG(4326);s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
d=osr.SpatialReference();d.ImportFromEPSG(32654);d.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
t=osr.CoordinateTransformation(s,d);tr=Transformer.from_crs(4326,32654,always_xy=True)
def gg(f):
 g=ogr.CreateGeometryFromJson(json.dumps(f['geometry']));g.Transform(t);return g
grid_utm=[gg(f) for f in grid['features']]
grid_centers=np.array([tr.transform(f['properties']['lon'],f['properties']['lat']) for f in grid['features']])
def poly(corners): return ogr.CreateGeometryFromJson(json.dumps({'type':'Polygon','coordinates':[corners+[corners[0]]]}))
polys=[]
for a in r:
 if not a['relative_diagnostic_agreement']:continue
 x,y=a['candidate_mosaic_top_left_px'];w,h=a['shape'];p=poly([xy(x,y),xy(x+w,y),xy(x+w,y+h),xy(x,y+h)])
 dist=np.linalg.norm(np.array(a['candidate_center_utm'])-grid_centers,axis=1);i=int(np.argmin(dist)); a['nearest_grid_id_diagnostic']=grid['features'][i]['properties']['id'];a['nearest_grid_center_distance_m']=float(dist[i]);a['candidate_footprint_geojson_utm']=json.loads(p.ExportToJson());polys.append((a,p))
def union(rr):
 p=rr[0].Clone()
 for x in rr[1:]:p=p.Union(x)
 return p
orig=union([p for a,p in polys if a['source_type']=='archive_png']);allp=union([p for a,p in polys])
privacy_rows=[]
for f,g in zip(grid['features'],grid_utm):
 area=g.GetArea();pc=g.Intersection(orig).GetArea()/area*100;tc=g.Intersection(allp).GetArea()/area*100
 privacy_rows.append({'id':f['properties']['id'],'grid_area_m2':area,'prior_percent':f['properties']['coverage_percent'],'matched_png_potential_pct':pc,'matched_png_plus_named_potential_pct':tc})
def status(p):return 'full' if p>=99.99 else ('none' if p<=.01 else 'partial')
def summary(col):
 return {'status':dict(Counter(status(q[col]) for q in privacy_rows)),'area_weighted_coverage_percent':sum(q[col]*q['grid_area_m2'] for q in privacy_rows)/sum(q['grid_area_m2'] for q in privacy_rows),'unweighted_median_grid_percent':float(np.median([q[col] for q in privacy_rows]))}
off=np.array([np.array(a['candidate_center_utm'])-np.array(a['prior_footprint_center_utm']) for a,p in polys if a['source_type']=='archive_png'])
out={'version':'0.2.1','grid_count':len(privacy_rows),'coverage_potential_old':summary('prior_percent'),'coverage_potential_matched_png':summary('matched_png_potential_pct'),'coverage_potential_matched_png_plus_9_named':summary('matched_png_plus_named_potential_pct'),'offset_vector_median_dx_dy_m':list(np.median(off,axis=0)),'offset_min_dx_dy_m':list(off.min(axis=0)),'offset_max_dx_dy_m':list(off.max(axis=0)),'named_nearest_grid_id_match_count':sum(a['filename_grid_id']==a['nearest_grid_id_diagnostic'] for a,p in polys if a['source_type']=='grid_named_webp'),'unique_nearest_grid_count_original':len(set(a['nearest_grid_id_diagnostic'] for a,p in polys if a['source_type']=='archive_png')),'unique_nearest_grid_count_all':len(set(a['nearest_grid_id_diagnostic'] for a,p in polys)),'nearest_grid_count_note':'nearest center is not acquisition grid ID; for diagnostics only','notes':c['notes']}
json.dump(r,open(dst/'matched_footprints_manifest_PRIVATE.json','w'),indent=2,ensure_ascii=False)
json.dump(privacy_rows,open(dst/'matched_coverage_PRIVATE.json','w'),indent=2,ensure_ascii=False)
json.dump(out,open(pub/'matched_coverage_summary.json','w'),indent=2,ensure_ascii=False);print(json.dumps(out,indent=2,ensure_ascii=False))
