#!/usr/bin/env python3
"""G18-1 read-only cross-fold spatial support feasibility (no torch, no inference).

Uses previously validated G7 derived masks and G16C selected window. Computes
purely geometric upper bounds and source-valid candidate counts for Q2/Q3.
Never chooses a model or sites, never changes G18 frozen preregistration.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import time
from pathlib import Path
import numpy as np
from scipy.ndimage import minimum_filter
from numpy.lib.stride_tricks import sliding_window_view

RUN_G7 = 'G7_20270101_233230_51608616'
RUN_G16C = 'G16C_20270102_143329_cd6c9900'
RUN_G12 = 'G12_20270102_113825_748f0c01'
RUN_G18_0 = 'G18_20270102_154306_770af4a0'
SHAPE=(402,431)
OFFSETS=((0,0),(-9,0),(9,0),(0,-9),(0,9))

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def read(path): return json.loads(path.read_text())

def whole(mask,r):
    return minimum_filter(mask.astype(np.uint8), size=(2*r+1), mode='constant',cval=0).astype(bool)

def shift(mask,dr,dc):
    h,w=mask.shape; o=np.zeros_like(mask)
    r0,r1=max(0,-dr),min(h,h-dr)
    c0,c1=max(0,-dc),min(w,w-dc)
    if r1>r0 and c1>c0: o[r0:r1,c0:c1]=mask[r0+dr:r1+dr,c0+dc:c1+dc]
    return o

def count_windows(mask):
    return int(sliding_window_view(mask,(8,8)).all(axis=(-1,-2)).sum())

def geographic_mask(fold):
    y,x=np.indices(SHAPE)
    if fold=='Q2': return (y>=201)&(x<215)
    if fold=='Q3': return (y>=201)&(x>=215)
    raise ValueError('Allowed Q2,Q3 only')

def main():
    started=time.perf_counter()
    began=dt.datetime.now().astimezone().isoformat(timespec='milliseconds')
    os.umask(0o077)
    parser=argparse.ArgumentParser()
    parser.add_argument('--home',default=str(Path.home()/'LIT'))
    parser.add_argument('--out',default=None,help='Optional new output dir; never overwrite')
    args=parser.parse_args(); root=Path(args.home).resolve()
    g7=root/'LIT_Phase5_G7_Runs'/RUN_G7/'restricted'
    g16=root/'LIT_Phase5_G16_Runs'/RUN_G16C/'restricted'
    sp=g16/'TILE_SELECTION.json'
    sel=read(sp)
    assert sel['fold']=='Q1' and sel['union_cells']==96 and sel['overlap_cells']==32
    old=read(root/'LIT_Phase5_G18_Runs'/RUN_G18_0/'safe/G18_RUN_MANIFEST.json')
    assert old['selection_state']=='HOLD_NO_SEPARATED_TILE' and old['g17_location_sha256']==sha(sp)
    assert sel['shape_a']==sel['shape_b']==[8,8] and sel['terrain_halo_cells']==56 and sel['crs']==32654
    r,c=sel['window_a_rc']
    assert sel['window_b_rc']==[r,c+4]
    rr,cc=np.indices(SHAPE)
    dr=np.maximum(np.maximum(r-rr,rr-(r+7)),0)
    dc=np.maximum(np.maximum(c-cc,cc-(c+11)),0)
    prior_halo=np.maximum(dr,dc)<=56
    prior_centers=(dr==0)&(dc==0)
    assert prior_centers.sum()==96
    g12=root/'LIT_Phase5_G12_Runs'/RUN_G12
    registry=read(g7/'G7_RESTRICTED_OUTPUT_MANIFEST.json')['artifacts']
    sources=('terrain_folds.npz','C11_Terrain_Physical13_Final10m.npz','C11_Spectral2017_Final10m.npz')
    source_pins={}
    for name in sources:
        item=g7/name
        assert item.is_file() and not item.is_symlink() and item.stat().st_mode & 0o077 == 0
        assert item.stat().st_size==registry[name]['bytes']
        source_pins[name]=registry[name]['sha256']
    with np.load(g7/'terrain_folds.npz',allow_pickle=False) as data:
        splits=data['splits']
    with np.load(g7/'C11_Terrain_Physical13_Final10m.npz',allow_pickle=False) as data:
        terrain=data['valid'].all(0);grid=data['transform']
    with np.load(g7/'C11_Spectral2017_Final10m.npz',allow_pickle=False) as data:
        spectral=data['valid'].all(0)
        assert np.array_equal(grid,data['transform'])
    assert terrain.shape==spectral.shape==SHAPE
    assert np.array_equal(grid,np.asarray(sel['affine_gdal'])) and np.array_equal(grid[[1,2,4,5]],[10,0,0,-10])
    assert splits.shape==(4,3,*SHAPE)
    overlap_train=int((splits[2,0]&splits[3,0]).sum())
    train_union=int((splits[2,0]|splits[3,0]).sum())
    output={'status':'GEOMETRY_PREFLIGHT_ONLY_NOT_A_MODEL_EVALUATION',
        'start':began,'prior_g18_0_status':old['selection_state'],
        'historical_g7_source_pins':source_pins,'q2_q3_train_overlap_cells':overlap_train,
        'q2_q3_train_union_cells':train_union,
        'reference':{'g17_g16c_selection_sha256':sha(sp),'g17_support_radius_cells':56,
                     'native_s2_contributors':'NONBLOCKING_LINEAGE_LIMITATION'},
        'folds':{},'zero_training_updates':0,'zero_model_inferences':0,
        'limitations':['Q2 and Q3 are separate trained folds; their models are not the Q1 checkpoint.',
        'Geographical separation from G17 does not imply independence from training geometry or object support.',
        'Overlapping sliding windows are not independent replicates.',
        'No candidate chosen based on parcel associations or latent features.']}
    for fold in ('Q2','Q3'):
        idx=int(fold[-1]);geo=geographic_mask(fold)
        train,held,purge=splits[idx]
        binding=read(g12/'restricted'/fold/'G12_FOLD_BINDING.json')
        assert binding['fold']==fold and binding['status']=='PASS_INPUT_READY'
        assert all(binding['prior_prepared_source_sha256'][k]==v for k,v in source_pins.items())
        assert hashlib.sha256(splits[idx].tobytes()).hexdigest()==binding['original_fold_sha256']
        assert np.array_equal(held,geo&terrain),f'{fold} G7 heldout mask mismatch'
        assert not (held&train).any() and not (held&purge).any()
        geom=whole(geo,56)
        terrain_only=whole(held&terrain,56)
        valid=terrain_only.copy()
        spec=whole(held&spectral,4)
        for dx,dy in OFFSETS:
            valid &= shift(spec,dx,dy)
        vals={
            'geographic_support_upper_bound_centers':int(geom.sum()),
            'geographic_support_upper_bound_complete_8x8':count_windows(geom),
            'geographic_support_outside_G17_halo_centers':int((geom&~prior_halo).sum()),
            'geographic_support_outside_G17_halo_complete_8x8':count_windows(geom&~prior_halo),
            'terrain_support_centers':int(terrain_only.sum()),
            'terrain_support_complete_8x8':count_windows(terrain_only),
            'terrain_support_outside_G17_halo_centers':int((terrain_only&~prior_halo).sum()),
            'terrain_support_outside_G17_halo_complete_8x8':count_windows(terrain_only&~prior_halo),
            'source_valid_centers':int(valid.sum()),
            'source_valid_complete_8x8':count_windows(valid),
            'source_valid_outside_G17_halo_centers':int((valid&~prior_halo).sum()),
            'source_valid_outside_G17_halo_complete_8x8':count_windows(valid&~prior_halo),
            'g17_centers_in_this_fold_train':int((prior_centers&train).sum()),
            'g17_centers_in_this_fold_heldout':int((prior_centers&held).sum()),
            'g17_centers_in_this_fold_purge':int((prior_centers&purge).sum()),
            'g17_centers_outside_this_fold_valid_mask':int((prior_centers&~(train|held|purge)).sum()),
            'q12_original_fold_sha256':binding['original_fold_sha256'],
            'minimum_eligible_center_distance_from_g17_m':
                int(np.maximum(dr,dc)[valid&~prior_halo].min())*10 if (valid&~prior_halo).any() else None,
            'objects_checked':False,'embeddings_read':False,'model_inference':False,
            'comparison_model':'Q'+str(idx)+' existing fold model, subject to separate preregistration'
        }
        output['folds'][fold]=vals
        print(fold, 'separated geographic 8x8=',vals['geographic_support_outside_G17_halo_complete_8x8'],
              'separated source-valid 8x8=',vals['source_valid_outside_G17_halo_complete_8x8'])
    output['status']='SUPPORT_POSSIBLE_PREREG_REQUIRED' if any(v['source_valid_outside_G17_halo_complete_8x8']>0 for v in output['folds'].values()) else 'HOLD_NO_SEPARATED_SUPPORT_IN_Q2_Q3'
    output['end']=dt.datetime.now().astimezone().isoformat(timespec='milliseconds')
    output['seconds']=round(time.perf_counter()-started,6)
    output['zero_checkpoint_loads']=0
    output['zero_knowledge_core_matches']=0
    print('G18_1',output['status'])
    if args.out:
        dest=Path(args.out).expanduser().resolve();dest.mkdir(parents=True,exist_ok=False,mode=0o700)
        out=dest/'G18_1_PREFLIGHT.json';out.write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n');os.chmod(out,0o600)
        print('EVIDENCE:',out)
    return output
if __name__=='__main__': main()
