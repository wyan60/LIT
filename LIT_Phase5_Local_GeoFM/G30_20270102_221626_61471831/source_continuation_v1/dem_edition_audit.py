"""Test the newly located DEM5A edition only on the frozen acquisition footprint."""
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from rasterio.transform import from_origin
from rasterio.warp import reproject, Resampling

stage=Path(__file__).resolve().parents[1]
run=stage.parent
sys.path.insert(0,str(run/'safe'))
from check_dem_candidates import read_tile
from reconstruct import read,sha,write

def main():
    staged=run/'restricted/DEM_SOURCE_GAPS.npz'
    with np.load(staged,allow_pickle=False) as f:
        needed=f['required']; observed=f['archive_valid']; extent=f['archive_extent']
    sys.path.insert(0,str(run/'safe'))
    from check_dem_candidates import target
    required,ref,coverage,tf,bounds=target()
    assert np.array_equal(required,needed) and np.array_equal(coverage,extent)
    assert np.array_equal(np.isfinite(ref),observed)
    cand=Path(read(stage/'restricted/DISCOVERED_SOURCES.json')['dem5a_variant'])
    data=[]
    dates=Counter()
    with ZipFile(cand) as z:
        for member in z.namelist():
            if not (member.endswith('.xml') and 'DEM5A' in member):continue
            parts=Path(member).name.split('-')
            mesh=parts[2]+parts[3]; index=parts[4]
            lat=int(mesh[:2])/1.5+int(mesh[4])/12+int(index[0])/120
            lon=int(mesh[2:4])+100+int(mesh[5])/8+int(index[1])/80
            if lon+1/80<bounds[0] or lon>bounds[2] or lat+1/120<bounds[1] or lat>bounds[3]:continue
            dates[parts[-1][:8]]+=1
            data.append(read_tile(z.read(member)))
    ymin=min(d[0][0] for d in data);ymax=max(d[1][0] for d in data)
    xmin=min(d[0][1] for d in data);xmax=max(d[1][1] for d in data)
    increment=1/18000
    mosaic=np.full((round((ymax-ymin)/increment),round((xmax-xmin)/increment)),np.nan,np.float32)
    for lo,hi,m in data:
        i,j=round((ymax-hi[0])/increment),round((lo[1]-xmin)/increment)
        mosaic[i:i+150,j:j+225]=m
    patch=np.full_like(ref,np.nan)
    reproject(mosaic,patch,src_transform=from_origin(xmin,ymax,increment,increment),src_crs='EPSG:6668',
              src_nodata=np.nan,dst_transform=tf,dst_crs='EPSG:32654',dst_nodata=np.nan,resampling=Resampling.bilinear)
    candidate=np.isfinite(patch)
    test=required & observed & candidate
    delta=patch[test].astype(np.float64)-ref[test]
    new=required & ~observed & candidate
    receipt=dict(mission='MISSION_OPEN',state='HOLD_NONMATCHING_DEM_EDITION',source_archive_sha256=sha(cand),
        selected_gml_members=len(data),member_filename_dates=dict(dates),overlap=int(test.sum()),
        exactly_equal=int((delta==0).sum()),rmse_m=float(np.sqrt(np.mean(delta**2))),max_abs_m=float(np.max(abs(delta))),
        median_m=float(np.median(delta)),potential_missing_cells_covered=int(new.sum()),admitted_source_pixels=0,
        reason='Candidate edition does not establish a compatible vertical datum and does not meet original overlap parity. Preserve C11 DEM, T1b and T4b.')
    np.savez_compressed(stage/'restricted/DEM_ALTERNATE_SUPPORT.npz',compared=test,potential_fill=new,transform=tf.to_gdal())
    write(stage/'safe/DEM_EDITION_AUDIT.json',receipt)
    print({k:receipt[k] for k in ('member_filename_dates','overlap','rmse_m','potential_missing_cells_covered')})

if __name__=='__main__':main()
