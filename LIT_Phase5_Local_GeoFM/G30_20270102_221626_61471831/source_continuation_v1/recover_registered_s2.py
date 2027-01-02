"""Read only the registered C11 S2 asset on the fixed source-recovery grid."""
from pathlib import Path
import os
import subprocess
import sys
import json

import numpy as np
import rasterio
from affine import Affine

stage=Path(__file__).resolve().parents[1]
run=stage.parent
sys.path.insert(0,str(run/'safe'))
from reconstruct import sha,write

ASSET='projects/japan-landscape/assets/C11_Spectral2017_Final10m'
BANDS='B2 B3 B4 B5 B6 B7 B8 B8A B11 B12'.split()
REFERENCE='https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/spectral/C11_Spectral2017_technical_report.md'

def params(transform,width,height):
    return dict(dimensions=dict(width=width,height=height),crsCode='EPSG:32654',
        affineTransform=dict(scaleX=transform.a,shearX=transform.b,translateX=transform.c,
                             shearY=transform.d,scaleY=transform.e,translateY=transform.f))

def main():
    os.umask(0o077)
    status=stage/'safe/S2_GEE_REQUEST.json'
    target=run/'followon_support/private/S2_TARGET_AND_QA_10M.tif'
    receipt=json.loads((run/'followon_support/safe/NEXT_SOURCE_RECEIPT.json').read_text())
    if sha(target)!=receipt['private_target_sha256']:
        raise ValueError('Target grid SHA changed')
    with rasterio.open(target) as f:
        need,reference,acq=f.read().astype(bool)
        tr,profile=f.transform,f.profile
        if f.crs.to_epsg()!=32654 or not np.array_equal(acq,need|reference):
            raise ValueError('Target grid and support identity')
    import ee
    try:
        ee.Initialize(project='japan-landscape')
    except Exception as e:
        if not status.exists():
            write(status,dict(mission='MISSION_OPEN',state='NOT_ACCESSIBLE',asset=ASSET,stage='EE_INITIALIZE',
                  exception_type=type(e).__name__,dns_failure='resolve' in str(e).lower(),new_s2_pixels=0,new_centers=0))
        print('S2_GEE_NOT_ACCESSIBLE',type(e).__name__,flush=True)
        return 78
    ident=ee.data.getAsset(ASSET)
    img=ee.Image(ASSET)
    band_ids=img.bandNames().getInfo()
    if band_ids[:10]!=BANDS:
        raise ValueError('No unambiguous spectral band identity in registered asset')
    proj=img.select(BANDS[0]).projection().getInfo()
    native=Affine(*proj['transform'])
    local=~native*(tr.c,tr.f)
    if (proj['crs']!='EPSG:32654' or tuple(native)[:2]!=(10.0,0.0) or native.d!=0 or native.e!=-10
        or not np.allclose(local,np.rint(local),rtol=0,atol=1e-8)):
        raise ValueError('Original input grid differs; no resampling allowed')
    # Only return tiles that intersect the previously fixed acquisition mask.
    # Existing GEE asset values and explicit nodata are carried through intact.
    out=np.full((10,*acq.shape),-9999,np.float32)
    image=img.select(BANDS).unmask(-9999,sameFootprint=False)
    calls=0
    for r in range(0,acq.shape[0],48):
        for c in range(0,acq.shape[1],48):
            use=acq[r:r+48,c:c+48]
            if not use.any():
                continue
            h,w=use.shape
            data=ee.data.computePixels(dict(expression=image,fileFormat='NUMPY_NDARRAY',
                bandIds=BANDS,grid=params(tr*Affine.translation(c,r),w,h)))
            if data.shape!=use.shape or data.dtype.names!=tuple(BANDS):
                raise ValueError('Earth Engine response band or tile mismatch')
            dest=out[:,r:r+h,c:c+w]
            for j,band in enumerate(BANDS):
                dest[j,use]=data[band][use]
            calls+=1
    h,w=np.where(np.all(np.isfinite(out)&(out!=-9999),axis=0)&need)
    folder=stage/'restricted/gee_readback'
    folder.mkdir(mode=0o700)
    candidate=folder/'C11_REGISTERED_S2_TARGET.tif'
    with rasterio.open(candidate,'w',**dict(profile,count=10,dtype='float32',nodata=-9999)) as f:
        f.write(out)
        f.descriptions=tuple(BANDS)
    provenance=folder/'PROVENANCE.json'
    write(provenance,dict(candidate_sha256=sha(candidate),year=2017,collection='COPERNICUS/S2_HARMONIZED',
        cloud_collection='GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED',band_order=BANDS,units='TOA_REFLECTANCE',
        native_grid_and_recipe_reviewed=True,lineage_evidence_uri=REFERENCE,asset=ASSET,asset_update_time=ident.get('updateTime'),
        policy='existing registered C11 product only; numerical overlap required before use',tiles=calls))
    if not len(h):
        write(folder/'RESULT.json',dict(state='READBACK_NO_ADDITIONAL_OBSERVED_PIXELS',new_s2_pixels=0,new_centers=0,calls=calls))
        print('S2_REGISTERED_ASSET_NO_NEW_OBSERVATIONS')
        return 0
    gate=run/'followon_support/safe/admit_s2_candidate.py'
    subprocess.run([sys.executable,'-B',str(gate),str(candidate),str(provenance),'--out',str(folder/'admitted')],check=True)
    print('S2_SOURCE_CHECK_COMPLETE',flush=True)
    return 0

if __name__=='__main__':
    raise SystemExit(main())
