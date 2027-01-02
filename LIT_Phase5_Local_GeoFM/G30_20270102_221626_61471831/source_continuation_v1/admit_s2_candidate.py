"""Compare a source-certified S2 patch on the G7 grid, then admit missing pixels only."""
from argparse import ArgumentParser
from pathlib import Path
import json
import math
import numpy as np
import rasterio
from rasterio.windows import from_bounds
from scipy.ndimage import distance_transform_edt, minimum_filter
from prepare_s2_acquisition import BANDS, g7, here, private, put, run, sha

def main():
    p=ArgumentParser()
    p.add_argument('candidate',type=Path)
    p.add_argument('lineage_receipt',type=Path)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    proof=json.loads(a.lineage_receipt.read_text())
    required={'candidate_sha256':sha(a.candidate),'year':2017,
              'collection':'COPERNICUS/S2_HARMONIZED','cloud_collection':'GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED',
              'band_order':BANDS,'units':'TOA_REFLECTANCE','native_grid_and_recipe_reviewed':True}
    if any(proof.get(k)!=value for k,value in required.items()) or not proof.get('lineage_evidence_uri'):
        raise ValueError('Candidate lineage receipt is missing, incompatible or does not match the actual bytes')
    if a.out.exists():
        raise FileExistsError(a.out)
    pending=run/'continuation_v0_2/private/JOINT_SOURCE_SUPPORT.npz'
    with np.load(pending,allow_pickle=False) as s:
        targets=s['unsupported']&s['terrain_ok']&~s['s2_ok']&s['h27_positive']&s['fude_positive']
    original=g7/'C11_Spectral2017_Final10m.npz'
    pins=json.loads((g7/'G7_RESTRICTED_OUTPUT_MANIFEST.json').read_text())['artifacts'][original.name]
    if sha(original)!=pins['sha256']:
        raise ValueError('G7 original source fingerprint')
    with np.load(original,allow_pickle=False) as f:
        values=f['values']
        valid=f['valid'].all(0)&np.isfinite(values).all(0)
        transform=f['transform']
    mask_path=private/'S2_TARGET_AND_QA_10M.tif'
    with rasterio.open(mask_path) as f:
        dst_transform,crs,hw,bbox=f.transform,f.crs,f.shape,f.bounds
        missing,reference,_=f.read().astype(bool)
    with rasterio.open(a.candidate) as f:
        if f.count!=10 or f.crs!=crs or not np.allclose([f.transform.a,f.transform.b,f.transform.d,f.transform.e],[10,0,0,-10],rtol=0,atol=1e-10):
            raise ValueError('Expected named ten-band EPSG:32654 native 10m product')
        if tuple(f.descriptions)!=tuple(BANDS):
            raise ValueError('Band order must be explicit in GeoTIFF')
        window=from_bounds(*bbox,transform=f.transform)
        if not all(abs(v-round(v))<1e-7 for v in window.flatten()):
            raise ValueError('Raster requires a subpixel shift or warp')
        window=window.round_offsets().round_lengths()
        patch=f.read(window=window,boundless=True,masked=True).astype(np.float32)
    if patch.shape!=(10,*hw):
        raise ValueError('Patch shape')
    fresh=patch.filled(np.nan)
    fresh_valid=np.isfinite(fresh).all(0)
    o_col,o_row=(~dst_transform)*(transform[0],transform[3])
    c,r=round(o_col),round(o_row)
    if not math.isclose(o_col,c,abs_tol=1e-8) or not math.isclose(o_row,r,abs_tol=1e-8):
        raise ValueError('Reference unaligned')
    ref=np.full((10,*hw),np.nan,np.float32)
    h,w=valid.shape
    ref[:,r:r+h,c:c+w]=np.where(valid[None],values,np.nan)
    witnessed=reference&fresh_valid&np.isfinite(ref).all(0)
    if not witnessed.any():
        raise ValueError('No overlapping historical valid pixels')
    diff=np.abs(fresh[:,witnessed].astype(float)-ref[:,witnessed])
    # Float32 drift only. A shift, changed source mosaic, or candidate filled
    # values must not be admitted to the same experimental support.
    if not np.allclose(fresh[:,witnessed],ref[:,witnessed],rtol=1e-6,atol=5e-7):
        raise ValueError('Historical overlap does not match all ten bands')
    admit=missing&fresh_valid&(distance_transform_edt(~witnessed)<=5)
    combined=ref.copy()
    combined[:,admit]=fresh[:,admit]
    ok=np.isfinite(combined).all(0)
    local=minimum_filter(ok,size=9,mode='constant',cval=0).astype(bool)
    full=local.copy()
    for dr,dc in [(-9,0),(9,0),(0,-9),(0,9)]:
        moved=np.roll(local,(-dr,-dc),(0,1))
        if dr<0:moved[:-dr]=False
        if dr>0:moved[-dr:]=False
        if dc<0:moved[:,:-dc]=False
        if dc>0:moved[:,-dc:]=False
        full &= moved
    meets=targets&full[r:r+h,c:c+w]
    a.out.mkdir(mode=0o700)
    dest=a.out/'ADMITTED_S2_ONLY.npz'
    np.savez_compressed(dest,patch=combined,admitted_missing=admit,target_centers=meets,transform=dst_transform.to_gdal())
    put(a.out/'ADMISSION_RECEIPT.json',dict(mission='MISSION_OPEN',source_sha256=sha(a.candidate),lineage_sha256=sha(a.lineage_receipt),
        known_overlap_pixels=int(witnessed.sum()),band_max_abs=diff.max(1).tolist(),new_observed_pixels=int(admit.sum()),
        centers_pass_s2_gate=int(meets.sum()),new_inference_calls=0,private_output_sha256=sha(dest)))

if __name__=='__main__':
    main()
