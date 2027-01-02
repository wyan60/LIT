"""Summarize required GSI mesh coverage. Exact mesh listing stays Mac-only."""
import csv
from collections import Counter
import numpy as np
from pyproj import Transformer
from reconstruct import P,S,read,sha,write
from rasterio.transform import Affine

def main():
    f=np.load(P/'DEM_SOURCE_GAPS.npz',allow_pickle=False)
    need=f['required']&~f['archive_valid']
    r,c=np.where(need)
    t=Affine.from_gdal(*f['transform'])
    lon,lat=Transformer.from_crs(32654,6668,always_xy=True).transform(t.c+(c+.5)*t.a,t.f+(r+.5)*t.e)
    y=np.floor(lat*120+1e-8).astype(int)
    x=np.floor((lon-100)*80+1e-8).astype(int)
    d={}
    for i,(u,v) in enumerate(zip(y,x)):
        code=f'{u//80:02d}{v//80:02d}{u%80//10}{v%80//10}{u%10}{v%10}'
        count=d.setdefault(code,Counter())
        count['inside_archive_void' if f['archive_extent'][r[i],c[i]] else 'outside_archive']+=1
        count['older_archive_valid' if f['alternate_valid'][r[i],c[i]] else 'older_archive_invalid']+=1
    path=P/'DEM_REQUIRED_MESHES.csv'
    keys='inside_archive_void outside_archive older_archive_valid older_archive_invalid'.split()
    with path.open('x',newline='') as stream:
        w=csv.writer(stream);w.writerow(['gsi_third_mesh',*keys])
        for k in sorted(d):w.writerow([k,*[d[k][q] for q in keys]])
    write(S/'DEM_ACQUISITION_SCOPE.json',dict(selected_third_meshes=len(d),sha256_of_private_list=sha(path),
        exact_same_edition_local_status='NOT_FOUND_IN_REVIEWED_EXISTING_RAW',gee_status='NOT_ACCESSIBLE_IN_AGENT_NETWORK',official_status='CURRENT_EDITION_ONLY_IN_STANDARD_SERVICE',
        target='C11 source edition marked 2025-06-20 or independently verified equivalent DEM5A height reference. Obtain only listed deficient mesh portions; preserve old observed cells and re-run overlap and band-mask parity.',
        official_help='https://service.gsi.go.jp/kiban/app/faq/',legacy_alternate_state=read(S/'DEM_SOURCE_GAP_QA.json')['state']))
    print('G30 source request',len(d),'needed mesh IDs')

if __name__=='__main__':
    main()
