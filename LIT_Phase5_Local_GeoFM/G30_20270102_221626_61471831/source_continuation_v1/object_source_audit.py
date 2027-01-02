"""Observe source-polygon presence separately from survey-domain evidence."""
import json
import sys
from pathlib import Path
import warnings
import numpy as np
import geopandas as gpd
import pandas as pd
import pyogrio
from pyproj import CRS, Transformer
import shapely
from scipy.ndimage import minimum_filter
import pyarrow.parquet as pq

stage=Path(__file__).resolve().parents[1]
run=stage.parent
sys.path.insert(0,str(run/'safe'))
from reconstruct import WS,G7,sha,read,write

def query(points, geoms):
    found=np.zeros(len(points),bool)
    if len(geoms):
        a,_=shapely.STRtree(geoms).query(points,predicate='dwithin',distance=30.)
        found[a]=True
    return found

def geom_files(path):
    use={}
    for suffix in ('.shp','.shx','.dbf','.prj','.shp.xml'):
        f=path.with_suffix(suffix)
        if f.is_file():use[suffix]=sha(f)
    return use

def read_near(path,bounds,fields=None):
    info=pyogrio.read_info(path)
    transform=Transformer.from_crs(32654,CRS.from_user_input(info['crs']),always_xy=True)
    clipped=transform.transform_bounds(*bounds,densify_pts=21)
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='.*duplicate field.*')
        g=pyogrio.read_dataframe(path,bbox=clipped,columns=fields,fid_as_index=True)
    return g.to_crs(32654)

def crosswalk(src,ref,raw_key,ref_key):
    out=pd.DataFrame({'keys':src[raw_key].astype('string').to_numpy(),'i':np.arange(len(src))})
    orig=pd.DataFrame({'keys':ref[ref_key].astype('string').to_numpy(),'j':np.arange(len(ref))})
    ref_missing=int(orig['keys'].isna().sum())
    raw_missing=int(out['keys'].isna().sum())
    aa=out.dropna().drop_duplicates('keys',keep=False).merge(
        orig.dropna().drop_duplicates('keys',keep=False),on='keys',validate='one_to_one')
    incoming=src.geometry.to_numpy()
    saved=ref.geometry.to_numpy()
    planar_ok=shapely.is_valid(incoming)
    incoming_good=incoming[planar_ok]
    if len(saved) and len(incoming_good):
        ii,jj=shapely.STRtree(incoming_good).query(saved,predicate='intersects')
        distance=shapely.hausdorff_distance(saved[ii],incoming_good[jj])
        matched=int(np.unique(ii[np.isfinite(distance)&(distance<=.02)]).size)
    else:
        matched=0
    distances=shapely.hausdorff_distance(incoming[aa['i']],saved[aa['j']])
    qs=distances[np.isfinite(distances)]
    return dict(overlap_ids=len(aa),fully_matched=int((distances<=.02).sum()),
                saved_in_scope=len(saved),saved_geometry_matched_within_2cm=matched,
                reference_missing_ids=ref_missing,raw_missing_ids=raw_missing,
                hausdorff_max_m=float(qs.max()) if len(qs) else None,hausdorff_p99_m=float(np.quantile(qs,.99)) if len(qs) else None)

def linked(anchors,path):
    t=pq.read_table(path,columns=['anchor_id','center_distance_m'])
    a=t['anchor_id'].to_numpy()
    d=t['center_distance_m'].to_numpy()
    return np.isin(anchors,a[np.isfinite(d)&(d<=30.)])

def main():
    inputs=read(stage/'restricted/DISCOVERED_SOURCES.json')
    prev=run/'continuation_v0_2/private/JOINT_SOURCE_SUPPORT.npz'
    with np.load(prev,allow_pickle=False) as f:
        target=f['unsupported']&f['terrain_ok']&f['s2_ok']
        h_prev=f['h27_positive'][target]
        f_prev=f['fude_positive'][target]
    assert target.sum()==8813
    with np.load(G7/'C11_Spectral2017_Final10m.npz',allow_pickle=False) as f:
        grid=f['transform']
    rr,cc=np.nonzero(target)
    uid=(rr*target.shape[1]+cc).astype(np.int32)
    x=grid[0]+(cc+.5)*grid[1]
    y=grid[3]+(rr+.5)*grid[5]
    points=shapely.points(x,y)
    b=(float(x.min()-60),float(y.min()-60),float(x.max()+60),float(y.max()+60))
    # Broad source checks are independent of model feature assembly and only
    # read four-city features intersecting the new 30 m diagnostic windows.
    arc=next(Path.home().glob('Library/CloudStorage/GoogleDrive-*/*/GeoAI Platform/C_series/C11_C12_Research_Archive/C11_C12_Research_Archive_完全版'))/'06_Shared_Inputs'
    hr=read_near(arc/'C11_H27_HOUSE2015_4cities_ROI.gpkg',b,['city_cd','orig_fid'])
    fr=read_near(arc/'C11_Fude2021_4cities_ROI.gpkg',b,['id','muni_code'])
    raw_yes={}
    checks=[]
    raw_hashes={}
    for key,reference,sid in [('h27',hr,'orig_fid'),('fude2021',fr,'id')]:
        raw_yes[key]=np.zeros(len(uid),bool)
        for city,n in inputs[key].items():
            path=Path(n)
            src=read_near(path,b,['id'] if key=='fude2021' else [])
            if key=='h27':
                old=reference[reference.city_cd.astype(str)==city]
                src=src.assign(raw_fid=src.index)
                j='raw_fid'
            else:
                old=reference[reference.muni_code.astype(str)=='14'+city]
                j='id'
            cont=src.geometry.to_numpy()
            raw_yes[key]|=query(points,cont[shapely.is_valid(cont)])
            audit=crosswalk(src,old,j,sid)
            attr=pyogrio.read_info(path)
            raw_hashes[f'{key}_{city}']=geom_files(path)
            checks.append(dict(source=key,city_code=city,n_raw_in_diagnostic_extent=len(src),source_crs=attr['crs'],**audit))
    survey=np.zeros(len(uid),bool)
    for city,n in inputs['land2015'].items():
        path=Path(n)
        g=read_near(path,b,[])
        polys=g.geometry.to_numpy()
        polys=polys[shapely.is_valid(polys)]
        union=shapely.union_all(polys)
        # A 30 m circle is conservatively tested via inward buffer against the
        # companion mapped land-use support, which is not a completeness proof.
        survey|=shapely.contains_xy(shapely.buffer(union,-30),x,y)
        raw_hashes[f'land2015_{city}']=geom_files(path)
    hn=linked(uid,G7/'C11_H27_HOUSE2015_4cities_ROI_anchor_context.parquet')
    fn=linked(uid,G7/'C11_Fude2021_4cities_ROI_anchor_context.parquet')
    report=dict(mission='MISSION_OPEN',n=int(len(uid)),scope='Natural-ready, object-unresolved centers only',
                admitted_positive_counts=dict(h27=int(h_prev.sum()),fude2021=int(f_prev.sum())),
                raw_sources=checks,source_sidecar_sha256=raw_hashes,results={},
                independent_domain='H27 companion mapped land-use polygon union is survey-domain evidence, not building enumeration completeness. Fude release domain is municipal file scope, not field-by-field observation.',
                unknown_not_true_absence=True,new_input_eligible=0,inference_calls=0)
    for key,used,g7link in [('h27',h_prev,hn),('fude2021',f_prev,fn)]:
        obs=raw_yes[key]
        report['results'][key]=dict(missing_admitted_slot=int((~used).sum()),raw_positive=int(obs.sum()),
            g7_link_present_but_no_admitted_slot=int((g7link&~used).sum()),
            raw_positive_without_g7_link=int((obs&~g7link).sum()),raw_positive_without_admitted_slot=int((obs&~used).sum()),
            missing_slot_without_raw_positive=int((~used&~obs).sum()))
    report['results']['h27']['h27_no_raw_link_within_companion_domain']=int((~raw_yes['h27']&survey).sum())
    report['results']['h27']['h27_no_raw_link_outside_companion_domain']=int((~raw_yes['h27']&~survey).sum())
    np.savez_compressed(stage/'restricted/OBJECT_SUPPORT_AUDIT.npz',uid=uid,h27_used=h_prev,fude_used=f_prev,h27_g7_link=hn,fude_g7_link=fn,
                        h27_raw_positive=raw_yes['h27'],fude_raw_positive=raw_yes['fude2021'],land2015_domain_covers_30m=survey)
    write(stage/'safe/OBJECT_SOURCE_AUDIT.json',report)
    print({k:v for k,v in report['results'].items()})

if __name__=='__main__':main()
