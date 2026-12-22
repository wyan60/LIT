#!/usr/bin/env python3
"""Recompute TKY2JGD roads from original GSI subset, preserve source IDs and fields."""
import sys,json,hashlib,pathlib
from osgeo import ogr,osr
from pyproj import Transformer
from tky_grid_diagnostic import from_par,shifts,paths
import numpy as np
ogr.UseExceptions()
p=pathlib.Path
raw,par,req,prior,out,summary=map(p,sys.argv[1:7])
for x in (out,summary):
    if x.exists(): raise FileExistsError(x)
rows=from_par(par)
assert set(rows)==set(json.loads(req.read_text())['required_mesh_codes'])
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
src=ogr.Open('/vsizip/'+str(raw.resolve())+'/ROSN_LIN.SHP');ly=src.GetLayer()
prev=ogr.Open(str(prior));pl=prev.GetLayer()
previous={f['source_fid']:f.GetGeometryRef().Clone() for f in pl}
d=ogr.GetDriverByName('GPKG').CreateDataSource(str(out))
srs=osr.SpatialReference();srs.ImportFromEPSG(32654);srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
l=d.CreateLayer('official_lines_verified',srs,ogr.wkbMultiLineString)
ld=ly.GetLayerDefn()
l.CreateField(ogr.FieldDefn('source_fid',ogr.OFTInteger64))
for key in ['ROSEN_N','ROSEN_K']:
    l.CreateField(ld.GetFieldDefn(ld.GetFieldIndex(key)))
t1=Transformer.from_crs(30169,4301,always_xy=True)
t2=Transformer.from_crs(4612,32654,always_xy=True)
cnt,vertices,identical=0,0,0
l.StartTransaction()
for f in ly:
    g=ogr.Geometry(ogr.wkbMultiLineString)
    for xy in paths(f.GetGeometryRef()):
        lon,lat=t1.transform(xy[:,0],xy[:,1])
        jl,jb=shifts(lon,lat,rows)
        xx,yy=t2.transform(jl,jb)
        seg=ogr.Geometry(ogr.wkbLineString)
        for a,b in zip(xx,yy):seg.AddPoint_2D(float(a),float(b));vertices+=1
        g.AddGeometry(seg)
    assert f.GetFID() in previous
    identical+=int(bytes(g.ExportToWkb())==bytes(previous[f.GetFID()].ExportToWkb()))
    z=ogr.Feature(l.GetLayerDefn())
    z.SetField('source_fid',f.GetFID())
    for key in ['ROSEN_N','ROSEN_K']:
        if f.IsFieldSetAndNotNull(key):z.SetField(key,f[key])
    z.SetGeometry(g);l.CreateFeature(z);cnt+=1
l.CommitTransaction()
assert l.GetFeatureCount()==cnt==len(previous)==ly.GetFeatureCount()
assert identical==cnt
d=None
result={'input_original_sha256':sha(raw),'official_subset_sha256':sha(par),'required_nodes':len(rows),'features':cnt,'vertices':vertices,'prior_geometry_WKB_exact_matches':identical,'prior_gpkg_sha256':sha(prior),'output_gpkg_sha256':sha(out),'output_basename':out.name,'layer':'official_lines_verified','crs':'EPSG:32654','original_preserved':['source_fid','ROSEN_N','ROSEN_K'],'price_unit':None,'status':'verified_grid_parameters_geometry_diagnostic_not_independently_validated'}
summary.write_text(json.dumps(result,indent=2)); print(json.dumps(result,indent=2))
