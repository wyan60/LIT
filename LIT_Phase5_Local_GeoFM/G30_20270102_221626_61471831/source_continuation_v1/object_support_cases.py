"""Resolve whole-geometry eligibility for raw positives absent from G7 links."""
import sys
from pathlib import Path
import csv
import numpy as np
import shapely
from scipy.ndimage import minimum_filter
from object_source_audit import stage,run,WS,G7,read,write,read_near

def main():
    g10=WS/'LIT_Phase5_G10_Runs/G10_20270102_095657_2c1bd9eb/safe'
    g12=WS/'LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01/safe'
    sys.path[:0]=[str(g10),str(g12)]
    from prepare_g10 import rectangle_ok
    from g12_common import geometric_masks
    _,held=geometric_masks('Q1')
    with np.load(run/'restricted/SOURCE_SUPPORT.npz',allow_pickle=False) as f:
        roi=f['nominal']
    safe=minimum_filter(roi&held,size=113,mode='constant',cval=0)
    with np.load(G7/'C11_Spectral2017_Final10m.npz',allow_pickle=False) as f:grid=f['transform']
    rows=[]
    with np.load(stage/'restricted/OBJECT_SUPPORT_AUDIT.npz',allow_pickle=False) as f:
        uid=f['uid']
        for key,source,other in [('h27','h27','fude'),('fude','fude2021','h27')]:
            selected=f[key+'_raw_positive'] & ~f[key+'_g7_link']
            ix=np.flatnonzero(selected)
            r,c=np.unravel_index(uid[ix],roi.shape)
            x=grid[0]+(c+.5)*grid[1];y=grid[3]+(r+.5)*grid[5]
            pts=shapely.points(x,y)
            b=(x.min()-31,y.min()-31,x.max()+31,y.max()+31)
            table=read(stage/'restricted/DISCOVERED_SOURCES.json')[source]
            allowed=np.zeros(len(ix),bool)
            for n in table.values():
                g=read_near(Path(n),b,[])
                geoms=g.geometry.to_numpy()
                valid=shapely.is_valid(geoms)&np.isin(shapely.get_type_id(geoms),[3,6])&(shapely.area(geoms)>0)
                geoms=geoms[valid]
                win=shapely.bounds(geoms)
                x0,x1=np.floor((win[:,0]-grid[0])/10).astype(int),np.floor((win[:,2]-grid[0])/10).astype(int)+1
                y0,y1=np.floor((grid[3]-win[:,3])/10).astype(int),np.floor((grid[3]-win[:,1])/10).astype(int)+1
                near,pid=shapely.STRtree(geoms).query(pts,predicate='dwithin',distance=30.)
                descriptive=rectangle_ok(roi,x0,y0,x1,y1)
                independent=rectangle_ok(held,x0,y0,x1,y1)
                yes=np.where(safe[r[near],c[near]],independent[pid],descriptive[pid])
                allowed[near[yes]]=True
            companion=f[other+'_used'][ix]
            for j,k in enumerate(ix):
                rows.append(dict(source=source,uid=int(uid[k]),whole_geometry_supported=bool(allowed[j]),other_existing_positive=bool(companion[j]),heldout_safe=bool(safe[r[j],c[j]])))
    private=stage/'restricted/OBJECT_NEW_LINK_CASES.csv'
    with private.open('x',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    stats={name:dict(raw_only=sum(r['source']==name for r in rows),
                     whole_geometry_supported=sum(r['source']==name and r['whole_geometry_supported'] for r in rows),
                     both_positive_with_unchanged_support=sum(r['source']==name and r['whole_geometry_supported'] and r['other_existing_positive'] for r in rows)) for name in ('h27','fude2021')}
    write(stage/'safe/OBJECT_LINK_CASES.json',dict(mission='MISSION_OPEN',results=stats,
          receipt='Whole-geometry Q1 or descriptive ROI gates measured prior to any object source admission.'))
    print(stats)

if __name__=='__main__':main()
