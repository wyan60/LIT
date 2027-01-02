"""Bind new G30 inputs to the frozen Q1 recipe without a model call."""
import importlib.util
import numpy as np
import rasterio
from scipy.ndimage import maximum_filter
from reconstruct import RUN,WS,S,P,G28,er,read,write,sha,check,savecsv

def g16_recipe():
    f=G28/'safe/g16d_pinned.py'
    q=importlib.util.spec_from_file_location('g30_pinned_g16',f)
    m=importlib.util.module_from_spec(q)
    q.loader.exec_module(m)
    return m

def main():
    import os
    os.umask(0o077)
    p=P/'SOURCE_SUPPORT.npz'
    t=P/'PHYSICAL13_EXPANDED.tif'
    state=read(S/'TERRAIN_RESULT.json')
    check(sha(p)==state['support_sha256'] and sha(t)==state['physical13_sha256'],'G30 terrain receipt')
    mod=g16_recipe()
    ctx=mod.setup(G28)
    prep=G28/'restricted/PREPARED.npz'
    old_info=read(G28/'safe/G28_PREPARED_MANIFEST.json')
    check(sha(prep)==old_info['prepared_sha256'] and sha(ctx['checkpoint'])==old_info['checkpoint_sha256'],'G28 Q1 lineage')
    q1_normalizer=read(ctx['g12']/'restricted/Q1/G12_FOLD_BINDING.json')['normalizer_sha256']
    check(q1_normalizer==old_info['normalizer_sha256'],'Q1 train-only normalizer fingerprint')
    old=dict(np.load(prep,allow_pickle=False))
    support=np.load(p,allow_pickle=False)
    roi=support['nominal']
    candidate=support['prospects']
    shape=roi.shape
    tr,held=ctx['foldmask']
    held_safe=er(roi & held,56)
    near_train=maximum_filter(tr,size=113,mode='constant',cval=0)
    check(not (near_train & held_safe).any(),'heldout QA')
    with rasterio.open(t) as f:
        pad=(f.height-shape[0])//2
        expanded=f.read(masked=True).filled(np.nan)
        ctx['terrain']=expanded[:,pad:pad+shape[0],pad:pad+shape[1]]
    require_ctx=er(roi,3)
    tested=candidate & require_ctx
    xy=np.argwhere(tested)
    dt,us=[],[]
    payload=np.zeros((len(xy),13,36),dtype=np.float32)
    presence=np.zeros((len(xy),13),dtype=bool)
    ix=tuple(xy.T)
    heldout=held_safe[ix]
    for subset,regions in [(heldout,ctx['foldmask']),(~heldout,[roi,np.zeros_like(roi)])]:
        if subset.any():
            payload[subset],presence[subset]=mod.assemble({**ctx,'foldmask':regions},xy[subset])
    keep=presence[:,5:8].any(1)&presence[:,8:11].any(1)
    ids=np.ravel_multi_index(ix,shape).astype(np.int32)
    common_mask=ctx['train_g12'].slot_mask(presence,2,np.ones(len(xy),int))
    check(common_mask[:,0].all() and not common_mask[:,1:5].any() and not common_mask[:,11:].any(),'GEO spectral/text feature leakage')
    check(np.intersect1d(ids[keep],old['uid']).size==0 and np.unique(ids).size==len(ids),'additional UID set')
    tile=ctx['c']/'restricted/G16D_derived_product_tile_v01/PRIVATE_INPUT_TILES.npz'
    with np.load(tile,allow_pickle=False) as ref:
        for name,key in [('a','A'),('b','B'),('union','union')]:
            inds=old['parity_'+key]
            points=np.transpose(np.unravel_index(old['uid'][inds],shape))
            x,m=mod.assemble({**ctx,'foldmask':ctx['foldmask']},points)
            check(np.array_equal(x,old['x'][inds]) and np.array_equal(m,old['use'][inds]) and
                  np.array_equal(x,ref[name+'_x']) and np.array_equal(m,ref[name+'_mask']),'G28 and G16D exact private tile parity')
    both=presence[:,5:8].any(1)&presence[:,8:11].any(1)
    check(np.array_equal(both,keep),'paired object contract')
    keep_grid=np.zeros(roi.size,bool)
    keep_grid[ids[keep]]=True
    keep_grid=keep_grid.reshape(shape)
    causes=[
        ('G28_REUSED',support['strict']),
        ('ADD_ELIGIBLE',keep_grid),
        ('DEM_GEOMETRY_500M_PLUS_560M',roi & ~support['geometric']),
        ('PHYSICAL13_FROZEN_MASK_OR_HALO_INVALID',roi & ~support['terrain_supported']),
        ('S2_NATIVE_PRODUCT_CONTEXT_UNAVAILABLE',roi & ~support['spectral']),
        ('OBJECT_30M_ROI_BOUNDARY',roi & ~require_ctx),
        ('POSITIVE_BOTH_OBJECT_SUPPORT_NOT_ESTABLISHED',roi & ~keep_grid),
    ]
    rem=roi.copy()
    reason=np.zeros(shape,np.int16)
    stats=[]
    for j,(name,flag) in enumerate(causes,1):
        take=rem & flag
        stats.append(dict(state=name,exclusive=int(take.sum()),overlap=int((flag&roi).sum())))
        reason[take]=j
        rem &= ~take
    check(not rem.any(),'unclassified coverage')
    new=P/'NATIVE_INPUT.npz'
    np.savez_compressed(new,uid=ids[keep],x=payload[keep],use=presence[keep],geo=common_mask[keep],types=old['types'],
                        heldout_safe=heldout[keep],train_overlap=near_train[ix][keep],fold_tag=old['fold_tag'].ravel()[ids[keep]],reason=reason)
    savecsv('COVERAGE_REASONS.csv',stats)
    state=dict(run_id=RUN.name,state='READY_FOR_NATIVE_MPS' if keep.any() else 'NOT_RUN_NO_NEW_ELIGIBLE',additional=int(keep.sum()),
        g28_reused=len(old['uid']),candidate_before_object=int(candidate.sum()),object_30m_support=int(tested.sum()),
        h27_with_positive_admitted_slot=int(presence[:,5:8].any(1).sum()),fude_with_positive_admitted_slot=int(presence[:,8:11].any(1).sum()),
        added_heldout_safe=int((keep&heldout).sum()),added_train_context_overlap=int((keep&near_train[ix]).sum()),
        still_outside_input_support=int(roi.sum()-len(old['uid'])-keep.sum()),
        q1_normalizer_sha256=q1_normalizer,checkpoint_sha256=old_info['checkpoint_sha256'],native_input_sha256=sha(new),
        source_support_sha256=sha(p),expanded_terrain_sha256=sha(t),protocol_sha256=sha(S/'PROTOCOL.json'),g28_prepared_sha256=sha(prep),
        g28_frozen_latent_sha256=sha(G28/'restricted/native_maps/PRIVATE_64D.npz'),g28_tiles_exact=96,g16d_overlap_exact=32,
        optimizer_updates=0,expected_dense_calls=int(np.ceil(keep.sum()/128)),private_location='restricted')
    write(S/'G30_INPUT_ACCEPTANCE.json',state)
    print('G30 ready',state['additional'],state['still_outside_input_support'],state['expected_dense_calls'])

if __name__=='__main__':
    main()
