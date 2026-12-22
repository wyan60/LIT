#!/usr/bin/env python3
"""Diagnostic TKY2JGD interpolation from verified-coverage mirror rows.
Never adopt these outputs as official: GSI original bytes have not been compared.
"""
import sys,json,pathlib,hashlib,math
import numpy as np
from osgeo import ogr,osr
from pyproj import Transformer
from pyproj.transformer import TransformerGroup,AreaOfInterest
ogr.UseExceptions()
def stats(a):
    a=np.asarray(a)
    return {'n':int(len(a)),**{k:round(float(v),4) for k,v in zip(['min','p25','median','p75','p95','max'],np.percentile(a,[0,25,50,75,95,100]))},'mean':round(float(a.mean()),4)}
def code(i,j):
    P,rem=divmod(i,80); U,V=divmod(rem,10)
    Q,rem=divmod(j,80); W,X=divmod(rem,10)
    return f'{P:02}{Q:02}{U}{W}{V}{X}'
def from_par(path):
    rows={}
    for l in pathlib.Path(path).read_text().splitlines():
        s=l.split()
        if len(s)==3 and s[0].isdigit():
            if s[0] in rows:raise ValueError("duplicate mesh")
            rows[s[0]]=(float(s[1]),float(s[2]))
    return rows
def shifts(lon,lat,rows):
    ll=np.asarray(lat)*120.; jj=(np.asarray(lon)-100)*80.
    il=np.floor(ll).astype(int); jl=np.floor(jj).astype(int); v=ll-il;u=jj-jl
    # Bilinear shifts in arcseconds; values keyed at mesh southwestern nodes.
    p00=np.array([rows[code(i,j)] for i,j in zip(il,jl)])
    p10=np.array([rows[code(i,j+1)] for i,j in zip(il,jl)])
    p01=np.array([rows[code(i+1,j)] for i,j in zip(il,jl)])
    p11=np.array([rows[code(i+1,j+1)] for i,j in zip(il,jl)])
    s=p00*(1-u[:,None])*(1-v[:,None])+p10*u[:,None]*(1-v[:,None])+p01*(1-u[:,None])*v[:,None]+p11*u[:,None]*v[:,None]
    return np.asarray(lon)+s[:,1]/3600.,np.asarray(lat)+s[:,0]/3600.
def paths(g):
    if g.GetGeometryName()=='LINESTRING':yield np.asarray(g.GetPoints())[:,:2]
    else:
        for i in range(g.GetGeometryCount()):yield from paths(g.GetGeometryRef(i))
def main():
    source,par,req,pub,priv=map(pathlib.Path,sys.argv[1:6]); pub.mkdir(exist_ok=True);priv.mkdir(exist_ok=True)
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    required=set(json.loads(req.read_text())['required_mesh_codes']); rows=from_par(par)
    assert set(rows)==required
    t1=Transformer.from_crs(30169,4301,always_xy=True)
    t2=Transformer.from_crs(4612,32654,always_xy=True)
    tr=TransformerGroup(30169,32654,always_xy=True,area_of_interest=AreaOfInterest(139.35,35.25,139.55,35.5)).transformers[0]
    # Lattice identity tests: grid values at each SW node and synthetic center.
    synthetic={'52390000':(0.,0.),'52390001':(2.,4.),'52390010':(6.,8.),'52390011':(8.,12.)}
    slon,slat=shifts(np.array([139+0.5/80]),np.array([52*80/120+0.5/120]),synthetic)
    assert abs((slat[0]-(52*80/120+0.5/120))*3600-4)<1e-7
    assert abs((slon[0]-(139+0.5/80))*3600-6)<1e-7
    raw=ogr.Open('/vsizip/'+str(source.resolve())+'/ROSN_LIN.SHP'); layer=raw.GetLayer()
    dest=ogr.GetDriverByName('GPKG').CreateDataSource(str(priv/'official_lines_tkygrid_diagnostic.gpkg'))
    srs=osr.SpatialReference();srs.ImportFromEPSG(32654);srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    out=dest.CreateLayer('official_lines_diagnostic',srs,ogr.wkbMultiLineString)
    out.CreateField(ogr.FieldDefn('source_fid',ogr.OFTInteger64))
    out.CreateField(ogr.FieldDefn('ROSEN_K',ogr.OFTReal))
    displacements=[];dx=[];dy=[];length_delta=[];n=0
    for f in layer:
        g=ogr.Geometry(ogr.wkbMultiLineString);old_length=0.;new_length=0.
        for xy in paths(f.GetGeometryRef()):
            lon,lat=t1.transform(xy[:,0],xy[:,1]);jl,jb=shifts(lon,lat,rows)
            xx,yy=t2.transform(jl,jb);ox,oy=tr.transform(xy[:,0],xy[:,1])
            xx=np.asarray(xx);yy=np.asarray(yy);ox=np.asarray(ox);oy=np.asarray(oy)
            displacements.extend(np.hypot(xx-ox,yy-oy));dx.extend(xx-ox);dy.extend(yy-oy)
            old_length+=np.hypot(np.diff(ox),np.diff(oy)).sum();new_length+=np.hypot(np.diff(xx),np.diff(yy)).sum()
            part=ogr.Geometry(ogr.wkbLineString)
            for x,y in zip(xx,yy):part.AddPoint_2D(float(x),float(y))
            g.AddGeometry(part)
        z=ogr.Feature(out.GetLayerDefn());z.SetField('source_fid',f.GetFID());z.SetField('ROSEN_K',float(f['ROSEN_K']));z.SetGeometry(g);out.CreateFeature(z);length_delta.append(new_length-old_length);n+=1
    count=out.GetFeatureCount();dest=None
    assert count==n==layer.GetFeatureCount()
    summary={'status':'diagnostic_complete_no_formal_adoption','input_manifest':{'source_sha256':sha(source),'subset_par_sha256':sha(par),'mesh_requirements_sha256':sha(req),'mirror_git_blob_sha1':'cd131f6f2f91cb5bacb0356c56d9dfc772d8c092'},'rows_required':len(required),'rows_found':len(rows),'missing_rows':len(required-set(rows)),'line_feature_count':n,'vertex_count':len(displacements),'synthetic_bilinear_center_assertion':'PASS','comparison_magnitude_m':stats(displacements),'axis_easting_change_m':stats(dx),'axis_northing_change_m':stats(dy),'line_length_change_m':stats(length_delta),'old_pipeline':tr.definition,'grid_pipeline':'EPSG:30169 inverse projection to EPSG:4301; 30 arcsec lat × 45 arcsec lon bilinear TKY2JGD v2.1.1 shifts; EPSG:4612 projected WGS84 UTM54','jgd2000_to_utm_transform':t2.description,'jgd2000_to_utm_accuracy_m':t2.accuracy,'accuracy_caveat':'difference between transformations, NOT absolute accuracy; GSI original equivalence unproven; JGD2000→WGS84 approximation, no geodetic independent checkpoints; screenshot pilot registered in TKY so circular','private_gpkg_sha256':sha(priv/'official_lines_tkygrid_diagnostic.gpkg'),'price_unit':None,'formal_accepted_count':0}
    (pub/'tky_grid_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False))
    print(json.dumps(summary,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
