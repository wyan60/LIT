#!/usr/bin/env python3
"""ES-M02-A01 v0.1.1: exact polyline nearest diagnostic, no price adoption."""
import csv, hashlib, json, math, pathlib, sys, zipfile, time
from collections import Counter
import numpy as np
from osgeo import gdal, ogr, osr
import pyproj
from pyproj import Transformer
from pyproj.transformer import TransformerGroup, AreaOfInterest
from scipy import ndimage
from scipy.spatial import cKDTree
gdal.UseExceptions(); ogr.UseExceptions()
C=json.load(open(sys.argv[1])); PUB=pathlib.Path(sys.argv[2]); PRIV=pathlib.Path(sys.argv[3])
PUB.mkdir(exist_ok=True); PRIV.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def vsizip(p,n):return '/vsizip/'+str(pathlib.Path(p).resolve())+'/'+n
def stats(a):
    a=np.asarray(a); a=a[np.isfinite(a)]
    if not len(a):return {'n':0}
    return {'n':int(len(a)),**{k:round(float(v),3) for k,v in zip(['min','p25','median','p75','p90','p95','max'],np.percentile(a,[0,25,50,75,90,95,100]))},'mean':round(float(a.mean()),3)}
def paths(g):
    if g.GetGeometryName()=='LINESTRING': yield np.array(g.GetPoints())[:,:2]
    else:
        for i in range(g.GetGeometryCount()):yield from paths(g.GetGeometryRef(i))
def index_segments(lines):
    # Split only for acceleration: exact distances to union unchanged.
    aa=[];bb=[];ids=[]
    for fid,q in lines:
        for a,b in zip(q[:-1],q[1:]):
            n=max(1,math.ceil(np.linalg.norm(b-a)/C['search_subsegment_max_m']))
            v=np.linspace(a,b,n+1);aa.extend(v[:-1]);bb.extend(v[1:]);ids.extend([fid]*n)
    A=np.array(aa);B=np.array(bb);I=np.array(ids);mid=(A+B)/2
    return A,B,I,cKDTree(mid),float(np.max(np.linalg.norm(B-A,axis=1))/2)
def nearest(index,Q):
    A,B,I,T,R=index
    def distance(p,i):
        v=B[i]-A[i];w=p-A[i];den=np.sum(v*v,axis=-1)
        t=np.divide(np.sum(w*v,axis=-1),den,out=np.zeros_like(den),where=den>0)
        return np.linalg.norm(w-np.clip(t,0,1)[...,None]*v,axis=-1)
    _,i=T.query(Q);upper=distance(Q,i)
    D=np.empty(len(Q)); F=np.empty(len(Q),np.int64); ties=0
    for off in range(0,len(Q),5000):
        q=Q[off:off+5000]; near=T.query_ball_point(q,upper[off:off+5000]+R+1e-8)
        for k,ns in enumerate(near):
            ns=np.array(ns);ds=distance(q[k],ns);d=ds.min();tie=I[ns[np.isclose(ds,d,rtol=0,atol=1e-7)]]
            ties+=int(len(set(tie))>1);D[off+k]=d;F[off+k]=tie.min()
    return D,F,ties
def validation(index,Q,computed):
    A,B,I,T,R=index; idx=np.linspace(0,len(Q)-1,min(40,len(Q)),dtype=int); errors=[]
    v=B-A;den=np.sum(v*v,axis=1)
    for i in idx:
        w=Q[i]-A;t=np.divide(np.sum(w*v,axis=1),den,out=np.zeros_like(den),where=den>0)
        ref=np.linalg.norm(w-np.clip(t,0,1)[:,None]*v,axis=1).min();errors.append(abs(ref-computed[i]))
    return {'n':len(idx),'max_abs_error_m':float(max(errors)),'pass':max(errors)<1e-7}
manifest={k:{'name':pathlib.Path(v).name,'sha256':sha(v),'bytes':pathlib.Path(v).stat().st_size} for k,v in C.items() if isinstance(v,str) and pathlib.Path(v).is_file()}
assert manifest['raw_source']['sha256']==C['raw_expected_sha256'],'Unexpected source digest'
for p in sorted(pathlib.Path('private_inputs').glob('r8rosenka*.zip')):
    manifest['copy_'+p.name]={'name':p.name,'sha256':sha(p),'same_as_master':sha(p)==C['raw_expected_sha256']}
l=gdal.Open(C['landscape']); z=gdal.Open(C['z03']); gt=l.GetGeoTransform(); shape=(l.RasterYSize,l.RasterXSize)
assert gt==z.GetGeoTransform() and shape==(z.RasterYSize,z.RasterXSize) and l.GetSpatialRef().IsSame(z.GetSpatialRef())
a=l.GetRasterBand(3).ReadAsArray(); nodata=l.GetRasterBand(3).GetNoDataValue(); valid=a!=nodata; zz=z.ReadAsArray()
assert gt[1]==10 and gt[5]==-10 and gt[2]==gt[4]==0
r,c=np.nonzero(valid);Q=np.c_[gt[0]+(c+.5)*gt[1],gt[3]+(r+.5)*gt[5]]
# CRS and field audit; archive contains no PRJ.
raw=ogr.Open(vsizip(C['raw_source'],'ROSN_LIN.SHP')); lyr=raw.GetLayer()
grp=TransformerGroup(C['crs_input'],C['crs_grid'],always_xy=True,area_of_interest=AreaOfInterest(139.35,35.25,139.55,35.5))
tr=grp.transformers[0]; lines=[]; values={}; geom_length=0; invalid=0
for f in lyr:
    fid=f.GetFID(); g=f.GetGeometryRef(); val=str(f[C['price_field']]).strip()
    try:values[fid]=float(val)
    except ValueError:values[fid]=np.nan
    if g is None:invalid+=1;continue
    for xy in paths(g):
        xx,yy=tr.transform(xy[:,0],xy[:,1]);q=np.c_[xx,yy];lines.append((fid,q));geom_length+=np.linalg.norm(np.diff(q,axis=0),axis=1).sum()
print('source',len(values),'lines',len(lines),'transform accuracy',tr.accuracy,flush=True)
idx=index_segments(lines); d,fid,ties=nearest(idx,Q); brute=validation(idx,Q,d); assert brute['pass']
# Historic administrative boundary: use only for diagnosis, not modern boundary claim.
b=ogr.Open(vsizip(C['boundary'],'N03-20150101_14_GML/N03-15_14_150101.shp')); bl=b.GetLayer();bl.SetAttributeFilter("N03_007 = '"+C['boundary_code']+"'")
srs=bl.GetSpatialRef().Clone();srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
dst=l.GetSpatialRef().Clone();dst.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
ct=osr.CoordinateTransformation(srs,dst);mem=ogr.GetDriverByName('Memory').CreateDataSource('mask');ml=mem.CreateLayer('fujisawa',dst,ogr.wkbUnknown)
for f in bl:
    g=f.GetGeometryRef().Clone();g.Transform(ct);o=ogr.Feature(ml.GetLayerDefn());o.SetGeometry(g);ml.CreateFeature(o)
assert ml.GetFeatureCount()>0
mask=gdal.GetDriverByName('MEM').Create('',shape[1],shape[0],1,gdal.GDT_Byte);mask.SetGeoTransform(gt);mask.SetProjection(l.GetProjection());gdal.RasterizeLayer(mask,[1],ml,burn_values=[1])
inside=mask.ReadAsArray()[r,c]>0
raw_values=np.array([values[int(i)] for i in fid]);eligible=inside & np.isfinite(raw_values) & (raw_values>0)
# Existing image candidates, not accepted roads or priced segments.
cand=ogr.Open(vsizip(C['candidate'],'M02_vectors/road_candidates.geojson'));cl=cand.GetLayer();ctr=Transformer.from_crs(4326,32654,always_xy=True);clines=[];cc=Counter()
for f in cl:
    g=f.GetGeometryRef();cc[str(f['color'])]+=1
    for xy in paths(g):
        x,y=ctr.transform(xy[:,0],xy[:,1]);clines.append((f.GetFID(),np.c_[x,y]))
cidx=index_segments(clines); cd,cfid,cties=nearest(cidx,Q)
cb=validation(cidx,Q,cd);assert cb['pass']
# Distances from candidate vertices to official lines, inside administrative polygon only.
sample=np.concatenate([q for _,q in clines]);pixx=np.floor((sample[:,0]-gt[0])/gt[1]).astype(int);pixy=np.floor((sample[:,1]-gt[3])/gt[5]).astype(int)
good=(pixx>=0)&(pixx<shape[1])&(pixy>=0)&(pixy<shape[0]);gidx=np.flatnonzero(good)
sel=gidx[mask.ReadAsArray()[pixy[gidx],pixx[gidx]]>0];sel=sel[valid[pixy[sel],pixx[sel]]]
cross,_,_=nearest(idx,sample[sel]) if len(sel) else (np.array([]),None,None)
# Parallel aggregation: historical 32-zone Z03 vs unmodified Fine15 components (4 and 8 neighbors).
# Raw values only private, all reports public use distance/coverage stats only.
grid=np.full(shape,np.nan);grid[r,c]=d;imdist=np.full(shape,np.nan);imdist[r,c]=cd
valgrid=np.full(shape,np.nan);valgrid[r[eligible],c[eligible]]=raw_values[eligible]
def rows(labels,ids):
    result=[]
    for key in ids:
        m=labels==key; n=int(m.sum());covered=m&np.isfinite(valgrid)
        result.append({'id':int(key),'valid_cells':n,'diagnostic_raw_cells':int(covered.sum()),'missing_cells':n-int(covered.sum()),'distance_m_mean':float(np.nanmean(grid[m])),'diagnostic_raw_mean':float(np.nanmean(valgrid[covered])) if covered.any() else None})
    return result
def csvout(path,rs):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
zlabels=np.where(valid,zz,0);zrows=rows(zlabels,np.unique(zlabels[valid]));csvout(PRIV/'z03_diagnostic.csv',zrows)
pc={}
for connectivity in [4,8]:
    labels=np.zeros(shape,np.int32);offset=0
    for code in np.unique(a[valid]):
        la,n=ndimage.label(valid&(a==code),structure=ndimage.generate_binary_structure(2,1 if connectivity==4 else 2))
        labels[la>0]=la[la>0]+offset;offset+=n
    rr=rows(labels,np.arange(1,offset+1));csvout(PRIV/f'fine15_components_{connectivity}_diagnostic.csv',rr)
    pc[str(connectivity)]={'components':offset,'cell_count':sum(x['valid_cells'] for x in rr),'raw_diagnostic_cells':sum(x['diagnostic_raw_cells'] for x in rr)}
    # Actual polygon layer from connected components, stored private.
    ds=gdal.GetDriverByName('MEM').Create('',shape[1],shape[0],1,gdal.GDT_Int32);ds.SetGeoTransform(gt);ds.SetProjection(l.GetProjection());ds.GetRasterBand(1).WriteArray(labels)
    gm=gdal.GetDriverByName('MEM').Create('',shape[1],shape[0],1,gdal.GDT_Byte);gm.GetRasterBand(1).WriteArray(valid.astype(np.uint8))
    dest=ogr.GetDriverByName('GPKG').CreateDataSource(str(PRIV/f'fine15_components_{connectivity}.gpkg'));layer=dest.CreateLayer('components',dst,ogr.wkbPolygon);layer.CreateField(ogr.FieldDefn('component_id',ogr.OFTInteger))
    gdal.Polygonize(ds.GetRasterBand(1),gm.GetRasterBand(1),layer,0,options=['8CONNECTED=8'] if connectivity==8 else []);pc[str(connectivity)]['polygon_features']=layer.GetFeatureCount();dest=None
# Private GeoTIFF with diagnostic raw, official and candidate distances, source id, historical boundary status.
out=gdal.GetDriverByName('GTiff').Create(str(PRIV/'diagnostic_10m.tif'),shape[1],shape[0],5,gdal.GDT_Float64,options=['COMPRESS=DEFLATE']);out.SetGeoTransform(gt);out.SetProjection(l.GetProjection())
src=np.full(shape,np.nan);src[r[eligible],c[eligible]]=fid[eligible]
st=np.full(shape,np.nan);st[r,c]=np.where(eligible,1,np.where(inside,2,3))
for n,(band,name) in enumerate([(valgrid,'ROSEN_K_raw_diagnostic_no_unit'),(grid,'official_nearest_distance_m_unbounded'),(imdist,'unverified_image_candidate_distance_m'),(src,'official_source_fid_diagnostic'),(st,'diagnostic_status_1_raw_2_missing_3_outside_historical_boundary')],1):
    b=out.GetRasterBand(n);b.SetDescription(name);b.SetNoDataValue(-9999);b.WriteArray(np.where(np.isfinite(band),band,-9999))
out.SetMetadata({'PRICE_UNIT':'UNVERIFIED','PRODUCTION_ASSIGNMENT':'NONE','SOURCE_YEAR':'2026','BOUNDARY_YEAR':'2015','METHOD_VERSION':C['version'],'DISTANCE_LIMIT':'UNAPPROVED'});out=None
summary={'version':C['version'],'inputs':manifest,'source':{'feature_count':len(values),'invalid_geometries':invalid,'raw_numeric':sum(np.isfinite(list(values.values()))),'raw_positive':sum(np.asarray(list(values.values()))>0),'copy_hash_agreement':all(x['same_as_master'] for k,x in manifest.items() if k.startswith('copy_')),'prj_count':sum(n.lower().endswith('.prj') for n in zipfile.ZipFile(C['raw_source']).namelist()),'crs':C['crs_input'],'transform':tr.description,'transform_definition':tr.definition,'declared_accuracy_m':tr.accuracy,'best_available':grp.best_available,'price_unit':None},'grid':{'shape':list(shape),'valid':len(Q),'invalid':int((~valid).sum()),'z03_count':len(zrows),'fine15_classes':len(np.unique(a[valid])),'historic_boundary_inside':int(inside.sum()),'historic_boundary_outside':int((~inside).sum()),'raw_diagnostic_count':int(eligible.sum()),'production_price_count':0},'official_distance_inside_boundary_m':stats(d[inside]),'official_distance_all_roi_m':stats(d),'candidate_count_by_color':dict(cc),'candidate_distance_all_roi_m':stats(cd),'candidate_vertex_to_official_inside_boundary_m':stats(cross),'nearest_exact_check_official':brute,'nearest_exact_check_candidate':cb,'equal_distance_ties_official':ties,'equal_distance_ties_candidate':cties,'parallel_fine15_connectivity_sensitivity':pc,'z03_count_check':sum(x['valid_cells'] for x in zrows),'z03_raw_count_check':sum(x['diagnostic_raw_cells'] for x in zrows),'versions':{'gdal':gdal.VersionInfo(),'pyproj':pyproj.__version__,'proj':pyproj.proj_version_str,'numpy':np.__version__},'decision':'diagnostic only; no approved unit/cutoff; no production price; raw and spatial outputs private'}
json.dump(summary,open(PUB/'nearest_summary.json','w'),indent=2,ensure_ascii=False,default=lambda x:x.item());json.dump(manifest,open(PUB/'input_manifest.json','w'),indent=2,ensure_ascii=False)
print(json.dumps({k:v for k,v in summary.items() if k not in ['inputs']},ensure_ascii=False,indent=2,default=lambda x:x.item()))
