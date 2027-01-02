"""Prioritize unsupported G30 centers without new inference or changes to frozen inputs."""
import csv
import importlib
import json
from pathlib import Path
import sys
import numpy as np
from scipy.ndimage import maximum_filter, minimum_filter
from affine import Affine
import rasterio

here=Path(__file__).resolve()
stage=here.parents[1]
run=stage.parent
public=stage/'public'
private=stage/'private'
sys.path.insert(0,str(run/'safe'))
from reconstruct import WS,G7,P,sha,read,write

def csvout(name, rows):
    with (public/name).open('x',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def main():
    prep=read(run/'safe/G30_INPUT_ACCEPTANCE.json')
    assert sha(P/'SOURCE_SUPPORT.npz')==prep['source_support_sha256']
    assert sha(P/'NATIVE_INPUT.npz')==prep['native_input_sha256']
    with np.load(P/'SOURCE_SUPPORT.npz',allow_pickle=False) as gate:
        masks={k:gate[k] for k in ('nominal','strict','prospects','terrain_supported','spectral','geometric')}
    roi=masks['nominal']
    h,w=roi.shape
    with np.load(P/'NATIVE_INPUT.npz',allow_pickle=False) as d:
        add=np.zeros(roi.size,bool)
        add[d['uid']]=True
        add=add.reshape(roi.shape); why=d['reason']
    assert np.array_equal(roi,why>0) and np.array_equal(add,why==2)
    left=roi & ~masks['strict'] & ~add
    natural_ready=left & masks['terrain_supported'] & masks['spectral']
    terrain_only_candidate=left & ~masks['terrain_supported'] & masks['spectral']
    spec_only_candidate=left & masks['terrain_supported'] & ~masks['spectral']
    both_natural=left & ~masks['terrain_supported'] & ~masks['spectral']

    # Geometric G10 object tokens are evaluated only in the remaining unknown
    # population, without reassembling G28/G30 accepted inputs.
    g10=WS/'LIT_Phase5_G10_Runs/G10_20270102_095657_2c1bd9eb/safe'
    g12=WS/'LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01/safe'
    sys.path[:0]=[str(g10),str(g12)]
    g10mod=importlib.import_module('prepare_g10')
    common=importlib.import_module('g12_common')
    assert Path(g10mod.__file__).resolve()==g10/'prepare_g10.py'
    train,held=common.geometric_masks('Q1')
    held_safe=minimum_filter(roi&held,size=113,mode='constant',cval=0)
    assert not (held_safe&maximum_filter(train,size=113,mode='constant',cval=0)).any()
    interior=minimum_filter(roi,size=7,mode='constant',cval=0)
    candidates=left&interior
    spec_path=G7/'C11_Spectral2017_Final10m.npz'
    source_manifest=read(G7/'G7_RESTRICTED_OUTPUT_MANIFEST.json')['artifacts']
    assert sha(spec_path)==source_manifest[spec_path.name]['sha256']
    with np.load(spec_path,allow_pickle=False) as spec:
        raw_valid=spec['valid'].all(0)&np.isfinite(spec['values']).all(0)
        grid=spec['transform']
    object_state=[]
    object_pins={}
    for source in (g10mod.BUILDING,g10mod.PARCEL):
        positive=np.zeros_like(roi)
        for stem in ('_candidate.parquet','_anchor_context.parquet','_anchor_area.parquet'):
            f=G7/(source+stem)
            object_pins[f.name]=sha(f)
            assert object_pins[f.name]==source_manifest[f.name]['sha256']
        for sub,regions in ((candidates&held_safe,[train,held]),(candidates&~held_safe,[roi,np.zeros_like(roi)])):
            xy=np.argwhere(sub)
            if len(xy):
                _,m,_=g10mod.features(source,G7,regions,xy,xy[:,0]*w+xy[:,1],grid)
                positive[sub]=m.any(1)
        object_state.append(positive)
    building,parcel=object_state
    assert not (natural_ready&building&parcel).any()
    open_sets=[('NATURAL_READY',natural_ready),('TERRAIN_MISSING_S2_OK',terrain_only_candidate),
               ('S2_MISSING_TERRAIN_OK',spec_only_candidate),('TERRAIN_AND_S2_MISSING',both_natural)]
    rows=[]
    for name,m in open_sets:
        counts=dict(n=int(m.sum()),h27_and_fude=int((m&building&parcel).sum()),
                    h27_only=int((m&building&~parcel).sum()),fude_only=int((m&~building&parcel).sum()),
                    neither_positive_interior=int((m&interior&~building&~parcel).sum()),
                    object_boundary_untested=int((m&~interior).sum()))
        assert counts['n']==sum(v for k,v in counts.items() if k!='n')
        rows.append(dict(natural_support=name,**counts))
    csvout('JOINT_SOURCE_SUPPORT.csv',rows)

    # The five S2 offsets and each radius-4 window are needed; keep their union
    # on a grid that includes all requested exterior pixels.
    centers=spec_only_candidate & building & parcel
    s2_pad=13
    padded=np.pad(centers,s2_pad)
    expanded=np.zeros_like(padded)
    for dy,dx in [(0,0),*(-g10mod.OFFSETS)]:
        expanded |= np.roll(padded,(int(dy),int(dx)),axis=(0,1))
    need=maximum_filter(expanded,size=9,mode='constant',cval=0).astype(bool)
    has=np.pad(raw_valid,s2_pad)
    exists=np.pad(np.ones_like(roi),s2_pad)
    miss=need&~has
    profile=dict(driver='GTiff',height=miss.shape[0],width=miss.shape[1],count=3,dtype='uint8',
                 crs='EPSG:32654',transform=Affine.from_gdal(*grid)*Affine.translation(-s2_pad,-s2_pad),
                 compress='deflate',nodata=0)
    dest=private/'S2_NEEDED_SUPPORT_10M.tif'
    with rasterio.open(dest,'w',**profile) as f:
        f.write(np.stack([need,miss&exists,miss&~exists]).astype(np.uint8))
        f.descriptions=('required_footprint','missing_inside_G7_grid','missing_outside_G7_grid')
    np.savez_compressed(private/'JOINT_SOURCE_SUPPORT.npz',pending_mps=add,already_inferred=masks['strict'],
                        h27_positive=building,fude_positive=parcel,object_boundary_untested=left&~interior,
                        unsupported=left,terrain_ok=masks['terrain_supported'],s2_ok=masks['spectral'])
    receipt=P/'native/RESULT.json'
    state=dict(mission='MISSION_OPEN',current_run=run.name,roi=int(roi.sum()),historical_inferred=int(masks['strict'].sum()),
        ready_for_mac_mps=int(add.sum()),native_receipt_observed=receipt.exists(),unready=int(left.sum()),
        s2_only_candidates_with_positive_objects=int(centers.sum()),missing_s2_10m_pixels=int(miss.sum()),
        missing_inside_grid=int((miss&exists).sum()),missing_outside_grid=int((miss&~exists).sum()),
        h27_and_fude_requires_positive_or_verified_observation_footprint=True,
        original_objects_sha256=object_pins,private_s2_need_sha256=sha(dest),
        method='G10 frozen geometry/30m context. No inference, and link absence does not establish object absence.')
    write(public/'CONTINUATION_RESULT.json',state)
    print(state['ready_for_mac_mps'],state['unready'],state['s2_only_candidates_with_positive_objects'],state['missing_s2_10m_pixels'])

if __name__=='__main__':
    main()
