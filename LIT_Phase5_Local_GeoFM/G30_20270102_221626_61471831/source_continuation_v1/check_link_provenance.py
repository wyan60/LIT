"""Trace raw-only link candidates to C11 archived geometries and raw feature IDs."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
import shapely
import pyarrow.parquet as pq
from object_source_audit import stage,run,WS,G7,read,write,read_near

def main():
    g10=WS/'LIT_Phase5_G10_Runs/G10_20270102_095657_2c1bd9eb/safe'
    g12=WS/'LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01/safe'
    sys.path[:0]=[str(g10),str(g12)]
    from prepare_g10 import rectangle_ok
    from g12_common import geometric_masks
    from scipy.ndimage import minimum_filter
    _,held=geometric_masks('Q1')
    with np.load(run/'restricted/SOURCE_SUPPORT.npz',allow_pickle=False) as f:roi=f['nominal']
    safe=minimum_filter(roi&held,size=113,mode='constant',cval=0)
    with np.load(G7/'C11_Spectral2017_Final10m.npz',allow_pickle=False) as f:grid=f['transform']
    with (stage/'restricted/OBJECT_NEW_LINK_CASES.csv').open() as f:
        wanted=[a for a in csv.DictReader(f) if a['whole_geometry_supported']=='True' and a['other_existing_positive']=='True']
    oldsource={'h27':'C11_H27_HOUSE2015_4cities_ROI','fude2021':'C11_Fude2021_4cities_ROI'}
    cfg=read(stage/'restricted/DISCOVERED_SOURCES.json')
    details=[]
    for source,slug in oldsource.items():
        uid=np.array([int(a['uid']) for a in wanted if a['source']==source])
        r,c=np.unravel_index(uid,roi.shape)
        x=grid[0]+(c+.5)*grid[1];y=grid[3]+(r+.5)*grid[5]
        pts=shapely.points(x,y)
        bbox=(x.min()-31,y.min()-31,x.max()+31,y.max()+31)
        ref=pq.read_table(G7/(slug+'_candidate.parquet'),columns=['original_id','polygon_wkb','valid','feature_uid'])
        good=ref['valid'].to_numpy()
        original=np.array(ref['original_id'].to_pylist(),object)[good]
        prev=shapely.from_wkb(np.array(ref['polygon_wkb'].to_pylist(),object)[good])
        tree=shapely.STRtree(prev)
        for city,n in cfg[source].items():
            geo=read_near(Path(n),bbox,['id'] if source=='fude2021' else [])
            gs=geo.geometry.to_numpy()
            valid=shapely.is_valid(gs)&np.isin(shapely.get_type_id(gs),[3,6])&(shapely.area(gs)>0)
            gs=gs[valid]; raw_fid=geo.index.to_numpy()[valid]
            raw_id=geo['id'].astype(str).to_numpy()[valid] if 'id' in geo else raw_fid.astype(str)
            bounds=shapely.bounds(gs)
            x0,x1=np.floor((bounds[:,0]-grid[0])/10).astype(int),np.floor((bounds[:,2]-grid[0])/10).astype(int)+1
            y0,y1=np.floor((grid[3]-bounds[:,3])/10).astype(int),np.floor((grid[3]-bounds[:,1])/10).astype(int)+1
            descriptive=rectangle_ok(roi,x0,y0,x1,y1)
            independent=rectangle_ok(held,x0,y0,x1,y1)
            a,j=shapely.STRtree(gs).query(pts,predicate='dwithin',distance=30.)
            take=np.where(safe[r[a],c[a]],independent[j],descriptive[j])
            for k,gidx in zip(a[take],j[take]):
                obj=gs[gidx]
                neigh=tree.query(obj,predicate='intersects')
                haus=shapely.hausdorff_distance(obj,prev[neigh])
                dist=shapely.distance(pts[k],obj)
                nearest_ref=tree.query_nearest(pts[k])
                ref_dist=shapely.distance(pts[k],prev[nearest_ref]).min() if len(nearest_ref) else None
                ident=np.flatnonzero(original==raw_id[gidx]) if source=='fude2021' else np.array([],int)
                identity_dist=float(shapely.hausdorff_distance(obj,prev[ident]).min()) if len(ident) else None
                area=shapely.area(obj)
                max_inter=float(shapely.area(shapely.intersection(obj,prev[neigh])).max()/area) if len(neigh) else 0.
                details.append(dict(source=source,city_code=city,uid=int(uid[k]),raw_fid=int(raw_fid[gidx]),
                    raw_id=str(raw_id[gidx]),distance_m=float(dist),nearest_g7_distance_m=float(ref_dist) if ref_dist is not None else None,
                    exact_shape_match=bool((haus<=.02).any()),old_match_same_id_count=len(ident),
                    old_same_id_hausdorff_m=identity_dist,maximum_fraction_overlapping_old_shape=max_inter))
    with (stage/'restricted/OBJECT_PROVENANCE_CASES.json').open('x') as f:json.dump(details,f,indent=2);f.write('\n')
    stats={}
    for source in oldsource:
        d=[a for a in details if a['source']==source]
        stats[source]=dict(affected_centers=len({a['uid'] for a in d}),raw_features=len({(a['city_code'],a['raw_id']) for a in d}),
            exact_shape_pairs=sum(a['exact_shape_match'] for a in d),same_id_existing_pairs=sum(a['old_match_same_id_count']>0 for a in d),
            overlapping_shape_pairs=sum(a['maximum_fraction_overlapping_old_shape']>.05 for a in d),
            max_d_m=max(a['distance_m'] for a in d),
            nearest_archived_g7_min_m=min(a['nearest_g7_distance_m'] for a in d),
            city_codes=sorted({a['city_code'] for a in d}))
    write(stage/'safe/OBJECT_LINK_PROVENANCE.json',dict(results=stats,values_private=True))
    print(stats)

if __name__=='__main__':main()
