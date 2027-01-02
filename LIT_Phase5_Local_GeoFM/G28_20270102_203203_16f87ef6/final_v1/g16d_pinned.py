#!/usr/bin/env python3
"""G16D: append-only 10m 2-tile + union inference QA using C11-derived products.

Requires existing PRIVATE G16A, G16B, G16C, G7, G12 run directories on Mac.
Never trains. Does not download originals. Private coordinates / embeddings stay in restricted.
"""
import argparse
import csv
import hashlib
import importlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import sys
from datetime import datetime

import numpy as np

G16C = 'G16C_20270102_143329_cd6c9900'
G16A = 'G16_20270102_134812_1a1cc9d6'
G7 = 'G7_20270101_233230_51608616'
G12 = 'G12_20270102_113825_748f0c01'
ARM = 'TWO_GROUP_SIMULTANEOUS'
TOL = {'atol': 3e-5, 'rtol': 2e-5, 'cosine_max': 1e-6}
BANDS_NATIVE_M = [10, 10, 10, 20, 20, 20, 10, 20, 20, 20]


def require(ok, message):
    if not bool(ok):
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text())


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def write_json_new(path, obj):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(obj, stream, indent=2, ensure_ascii=False, allow_nan=False)
        stream.write('\n')


def stamp():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def tiles(r, c):
    a = [(rr, cc) for rr in range(r, r+8) for cc in range(c, c+8)]
    b = [(rr, cc) for rr in range(r, r+8) for cc in range(c+4, c+12)]
    union = sorted(set(a) | set(b))
    common = sorted(set(a) & set(b))
    return a, b, union, common


def setup(root):
    ws = root.parent.parent
    c = ws/'LIT_Phase5_G16_Runs'/G16C
    g16 = ws/'LIT_Phase5_G16_Runs'/G16A
    g7 = ws/'LIT_Phase5_G7_Runs'/G7/'restricted'
    g12 = ws/'LIT_Phase5_G12_Runs'/G12
    for d in (c, g16, g7, g12):
        require(d.is_dir(), f'Required existing run missing: {d}')
    require((c/'restricted/TILE_SELECTION.json').is_file(), 'G16C selected tile not available')
    parity_file = g16/'restricted/native_parity/NATIVE_PARITY_RESULT.json'
    parity = read_json(parity_file)
    require(parity['state']=='PARITY_PASS' and parity['fold']=='Q1' and parity['arm']==ARM,
            'Native MPS parity missing or wrong model')
    require(parity['new_optimizer_updates']==0, 'Parity training mismatch')
    b = read_json(g16/'restricted/g16b_support_preflight/RESULT.json')
    require(b['eligible_10m_centers']==6360 and b['candidate_pairs']==306,
            'G16B receipt mismatch')
    qa = read_json(c/'restricted/BOUNDED_QA.json')
    obj = read_json(c/'restricted/G10_OBJECT_SLOT_QA.json')
    require(qa['selection_mixed'] and len(qa['objects'])==2
            and all(v['maps_pass'] and v['geometry_id_invariants_pass'] for v in qa['objects']),
            'G16C object support QA not verified')
    require(all(v['identical_payload_and_masks'] for v in obj['sources']),
            'G16C original object-slot overlap mismatch')
    sel_path=c/'restricted/TILE_SELECTION.json'
    sel=read_json(sel_path)
    require(sel['overlap_cells']==32 and sel['union_cells']==96 and sel['fold']=='Q1',
            'G16C selection mismatch')
    a,b1,u,ov=tiles(*sel['window_a_rc'])
    require(sel['window_b_rc']==[sel['window_a_rc'][0],sel['window_a_rc'][1]+4],
            'Tile row or offset mismatch')
    require((len(a),len(b1),len(u),len(ov))==(64,64,96,32),'Unexpected selected tiles')
    manifest=read_json(g7/'G7_RESTRICTED_OUTPUT_MANIFEST.json')['artifacts']
    inputs=['C11_Terrain_Physical13_Final10m.npz','C11_Spectral2017_Final10m.npz','terrain_folds.npz']
    inputs += [s+suffix+'.parquet' for s in ('C11_H27_HOUSE2015_4cities_ROI','C11_Fude2021_4cities_ROI')
               for suffix in ('_candidate','_anchor_context','_anchor_area')]
    for n in inputs:
        p=g7/n
        require(p.is_file() and p.stat().st_size==manifest[n]['bytes'] and sha(p)==manifest[n]['sha256'],
                'G7 source file differs from pinned receipt: '+n)
    sys.path.insert(0,str(g12/'safe'))
    common=importlib.import_module('g12_common')
    original=common.legacy(g12,'prepare_g10')
    train_g12=importlib.import_module('train_g12')
    require(Path(train_g12.__file__).resolve()==(g12/'safe/train_g12.py').resolve(),
            'Cannot bind G12 slot mask')
    checkpoint=g12/'restricted/Q1/native_v1'/f'{ARM}.pt'
    require(sha(checkpoint)==parity['checkpoint_sha256'], 'Checkpoint mismatch')
    fold=g12/'restricted/Q1/prepared.npz'
    binding=read_json(g12/'restricted/Q1/G12_FOLD_BINDING.json')
    require(sha(fold)==binding['processed_sha256'], 'Training normalizers/input mismatch')
    with np.load(fold,allow_pickle=False) as f:
        norm={key:f[key].copy() for key in ('ymean','yscale','tmean','tscale','types')}
    normsha=hashlib.sha256(b''.join(norm[k].tobytes() for k in ('ymean','yscale','tmean','tscale'))).hexdigest()
    require(normsha==binding['normalizer_sha256']==parity['normalizer_sha256'],
            'Fold train-only normalizer receipt mismatch')
    with np.load(g7/inputs[0],allow_pickle=False) as f:
        terrain=f['values'].astype(np.float32); tm=f['valid'].all(0); grid=f['transform']
    with np.load(g7/inputs[1],allow_pickle=False) as f:
        spec=f['values'].astype(np.float32); sm=f['valid'].all(0)
        require(np.array_equal(f['transform'],grid), 'Raster transform mismatch')
    with np.load(g7/'terrain_folds.npz',allow_pickle=False) as f:
        folds=f['splits'][1]
    require(np.array_equal(grid,np.asarray(sel['affine_gdal'])),'Selected grid transform changed')
    require(terrain.shape==(13,402,431) and spec.shape==(10,402,431), 'Raster sizes changed')
    held=folds[1]
    for rr,cc in u:
        require(held[rr-56:rr+57,cc-56:cc+57].shape==(113,113)
                and held[rr-56:rr+57,cc-56:cc+57].all() and tm[rr,cc],
                'Out-of-fold terrain halo')
        for dr,dc in [(0,0),(-9,0),(9,0),(0,-9),(0,9)]:
            r2,c2=rr+dr,cc+dc
            require(held[r2-4:r2+5,c2-4:c2+5].shape==(9,9)
                    and held[r2-4:r2+5,c2-4:c2+5].all() and sm[r2,c2],
                    'Out-of-fold derived-S2 support')
    return dict(root=root,c=c,g7=g7,g12=g12,g16=g16,sel=sel,selection_sha256=sha(sel_path),
                tiles=[a,b1,u],overlap=ov, original=original,train_g12=train_g12,
                norm=norm, terrain=terrain,spec=spec,grid=grid,foldmask=common.geometric_masks('Q1'),
                checkpoint=checkpoint, checkpoint_sha256=sha(checkpoint),
                g7_hashes={k:manifest[k]['sha256'] for k in inputs})


def assemble(ctx, points):
    """Build G12 13x36 input for explicit 10m center cells, zero padding preserved."""
    xy=np.asarray(points,dtype=np.int64)
    n=len(points)
    x=np.zeros((n,13,36),dtype=np.float32)
    use=np.zeros((n,13),dtype=bool)
    terrain=ctx['terrain'][:,xy[:,0],xy[:,1]].T
    norm=ctx['norm']
    x[:,0,:13]=(terrain-norm['tmean'])/norm['tscale']
    off=ctx['original'].OFFSETS
    require(np.array_equal(off,[[-9,0],[9,0],[0,-9],[0,9]]),'G10 offsets changed')
    nn=xy[:,None,:]+off[None,:,:]
    s=ctx['spec'][:,nn[:,:,0],nn[:,:,1]].transpose(1,2,0)
    x[:,1:5,:10]=(s-norm['ymean'])/norm['yscale']
    x[:,1:5,10:12]=off/10.
    use[:,:5]=True
    for src,lo,hi in [('C11_H27_HOUSE2015_4cities_ROI',5,8),
                      ('C11_Fude2021_4cities_ROI',8,11)]:
        d,m,_=ctx['original'].features(src,ctx['g7'],ctx['foldmask'],xy,
                                       xy[:,0]*431+xy[:,1],ctx['grid'])
        require(d.shape==(n,3,36) and m.shape==(n,3), 'Unexpected object token shape')
        x[:,lo:hi]=d
        use[:,lo:hi]=m
    require(x.shape==(n,13,36) and use.shape==(n,13), 'Incorrect model input size')
    require(np.array_equal(norm['types'],np.asarray([0]+[1]*4+[2]*3+[3]*3+[4]*2)),
            'Token types mismatch')
    require(use[:,:5].all() and not use[:,11:].any(), 'Natural/text slot mask changed')
    require(np.isfinite(x).all() and np.all(x[~use]==0), 'Nonfinite or unexpected padded tokens')
    return x,use


def input_overlap(ctx, arrays):
    a,b,u=ctx['tiles']
    maps=[{pt:i for i,pt in enumerate(t)} for t in [a,b,u]]
    matched=[]
    for point in ctx['overlap']:
        ix=[m[point] for m in maps]
        require(np.array_equal(arrays[0][0][ix[0]],arrays[1][0][ix[1]]) and
                np.array_equal(arrays[0][0][ix[0]],arrays[2][0][ix[2]]) and
                np.array_equal(arrays[0][1][ix[0]],arrays[1][1][ix[1]]) and
                np.array_equal(arrays[0][1][ix[0]],arrays[2][1][ix[2]]),
                'Mismatch of input tensor/masks at tile overlap')
        matched.append(ix)
    return matched


def run_model(ctx, arrays, out):
    import torch
    require(torch.__version__=='2.16.0' and torch.backends.mps.is_available() and platform.machine()=='arm64',
            'Verified native Mac PyTorch MPS required')
    require(os.environ.get('PYTORCH_ENABLE_MPS_FALLBACK','0')=='0', 'MPS fallback disabled')
    checkpoint=torch.load(ctx['checkpoint'],map_location='cpu',weights_only=True)
    require(checkpoint['fold']=='Q1' and checkpoint['architecture']=='64D/2layers/4heads'
            and checkpoint['group_count']==2, 'Checkpoint model envelope changed')
    modfile=ctx['g12'].parent.parent/'LIT_Phase5_G11_Runs/G11_20270102_111318_41519833/safe/model_g11.py'
    spec=importlib.util.spec_from_file_location('g16d_model',modfile)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    net=module.Encoder()
    net.load_state_dict(checkpoint['model_state'],strict=True)
    net.requires_grad_(False).to('mps').eval()
    assert next(net.parameters()).device.type=='mps'
    types=torch.tensor(ctx['norm']['types'].tolist(),dtype=torch.long,device='mps')
    all_results=[]
    with torch.inference_mode():
        for x,use in arrays:
            modes={}
            for code,mode in enumerate(('VISIBLE_NEIGHBOR','TARGET_HIDDEN_GEO_CONTEXT','NO_CONTEXT_BLIND_CONTROL')):
                active=ctx['train_g12'].slot_mask(use,2,np.full(len(use),code))
                latent=[]
                for start in range(0,len(x),16):
                    end=min(start+16,len(x)); mm=active[start:end]
                    xx=torch.tensor(np.where(mm[:,:,None],x[start:end],0).tolist(),dtype=torch.float32,device='mps')
                    mask=torch.tensor(mm.tolist(),dtype=torch.bool,device='mps')
                    pred,z=net(xx,types,mask)
                    latent.append(z.detach().cpu().numpy())
                modes[mode]=np.concatenate(latent).astype(np.float32)
            all_results.append(modes)
    torch.mps.synchronize()
    return all_results


def compare(ctx, results, matched):
    names=('VISIBLE_NEIGHBOR','TARGET_HIDDEN_GEO_CONTEXT','NO_CONTEXT_BLIND_CONTROL')
    qa=[]
    for mode in names:
        vecs=[v[mode] for v in results]
        for other in (1,2):
            diff=[]; cos=[]
            for ix in matched:
                v0=vecs[0][ix[0]]; v1=vecs[other][ix[other]]
                d=np.abs(v0-v1)
                allowed=TOL['atol']+TOL['rtol']*np.abs(v0)
                diff.append(float(d.max()))
                den=np.linalg.norm(v0)*np.linalg.norm(v1)
                cos.append(float(1.-np.dot(v0.astype('float64'),v1.astype('float64')) /
                                  (np.linalg.norm(v0.astype('float64'))*np.linalg.norm(v1.astype('float64')))))
                require(np.all(d<=allowed) and den>1e-12 and cos[-1]<=TOL['cosine_max'],
                        f'Overlap latent mismatch ({mode})')
            qa.append(dict(context=mode,comparison='A_vs_'+('B' if other==1 else 'UNION'),
                           overlap_centers=32,max_component_abs=max(diff),max_cosine_distance=max(cos),pass_result=True))
    return qa


def prepare_stage(ws):
    """Run in existing GIS-capable environment (SciPy/pyarrow/shapely), no torch."""
    output=ws/'restricted/G16D_derived_product_tile_v01'
    require(not output.exists(),f'Immutable output already exists: {output}')
    ctx=setup(ws)
    arrays=[assemble(ctx,points) for points in ctx['tiles']]
    matched=input_overlap(ctx,arrays)
    output.mkdir(mode=0o700)
    with (output/'PRIVATE_INPUT_TILES.npz').open('xb') as f:
        np.savez_compressed(f,**{f'{name}_{key}':array[idx] for name,array in zip(('a','b','union'),arrays)
                                 for key,idx in (('x',0),('mask',1))},
                            norm_types=ctx['norm']['types'])
    receipt=dict(start=stamp(),status='MODEL_INPUT_PASS',checkpoint_sha256=ctx['checkpoint_sha256'],
                 selection_sha256=ctx['selection_sha256'],fold='Q1',arm=ARM,
                 model_input_shape='13x36',overlap_centers=32,union_centers=96,
                 source_hashes=ctx['g7_hashes'],
                 observed_native_pixel_contributors='NOT_RECONSTRUCTED_NONBLOCKING',
                 native_s2_m=BANDS_NATIVE_M, input_qa='PASS_ALL_96_CENTERS',
                 scientific_landscape_accuracy='NOT_TESTED',new_optimizer_updates=0)
    receipt['private_input_sha256']=sha(output/'PRIVATE_INPUT_TILES.npz')
    write_json_new(output/'MODEL_INPUT_QA.json',receipt)
    print('G16D_MODEL_INPUT_PASS 96 union centers; 32 exact overlapping cells; 0 inference')


def infer_stage(ws):
    """Run in known Mac MPS environment; does not import GIS dependencies."""
    out=ws/'restricted/G16D_derived_product_tile_v01'
    q=read_json(out/'MODEL_INPUT_QA.json')
    require(q['status']=='MODEL_INPUT_PASS', 'Input QA did not pass')
    require(not (out/'INFERENCE_RESULT.json').exists() and not (out/'INFERENCE_ERROR.json').exists(),
            'This run was already attempted; never overwrite')
    require(sha(out/'PRIVATE_INPUT_TILES.npz')==q['private_input_sha256'],
            'Prepared private tensors were modified')
    g12=ws.parent.parent/'LIT_Phase5_G12_Runs'/G12
    g16=ws.parent/G16A
    parity=read_json(g16/'restricted/native_parity/NATIVE_PARITY_RESULT.json')
    checkpoint=g12/'restricted/Q1/native_v1'/f'{ARM}.pt'
    require(parity['state']=='PARITY_PASS' and parity['arm']==ARM
            and q['checkpoint_sha256']==parity['checkpoint_sha256']==sha(checkpoint),
            'Frozen checkpoint parity mismatch')
    with np.load(out/'PRIVATE_INPUT_TILES.npz',allow_pickle=False) as f:
        arrays=[(f[f'{name}_x'].copy(),f[f'{name}_mask'].copy()) for name in ('a','b','union')]
        types=f['norm_types'].copy()
    require([a[0].shape for a in arrays]==[(64,13,36),(64,13,36),(96,13,36)],'Input shapes invalid')
    for x,mask in arrays:
        require(np.isfinite(x).all() and mask.dtype==np.bool_,'Nonfinite or invalid mask')
    c=read_json(ws/'restricted/TILE_SELECTION.json')
    a,b,u,ov=tiles(*c['window_a_rc'])
    ctx={'g12':g12,'checkpoint':checkpoint,'norm':{'types':types},
         'train_g12':None,'tiles':[a,b,u],'overlap':ov}
    ix=input_overlap(ctx,arrays)
    sys.path.insert(0,str(g12/'safe'))
    ctx['train_g12']=importlib.import_module('train_g12')
    try:
        results=run_model(ctx,arrays,out)
        qa=compare(ctx,results,ix)
        with (out/'PRIVATE_TILE_EMBEDDINGS.npz').open('xb') as f:
            np.savez_compressed(f,**{f'{name}_{kind}':v[kind] for name,v in zip(('a','b','union'),results)
                                     for kind in v})
        with (out/'TILE_OVERLAP_QA.csv').open('x',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(qa[0]));w.writeheader();w.writerows(qa)
        write_json_new(out/'INFERENCE_RESULT.json',{
            'end':stamp(),'status':'TILE_OVERLAP_PASS','device':'mps',
            'fold':'Q1','arm':ARM,'tile_shapes':[[8,8],[8,8],[8,12]],'overlap_cells':32,
            'contexts':3,'comparison_rows':len(qa),'all_pass':True,
            'tolerances':TOL,'new_optimizer_updates':0,'scientific_landscape_accuracy':'NOT_TESTED',
            'native_20m_contributor_detail':'NOT_RECONSTRUCTED_NONBLOCKING'})
        print('G16D_TILE_OVERLAP_PASS 32 cells; 3 contexts; 0 training updates')
    except Exception as exc:
        write_json_new(out/'INFERENCE_ERROR.json',{'end':stamp(),'status':'TILE_OVERLAP_HOLD',
            'error_type':type(exc).__name__,'message':str(exc)[:240],'new_optimizer_updates':0})
        raise


def main():
    os.umask(0o077)
    require(not os.environ.get('CODEX_SANDBOX'), 'Run in native Mac terminal, not Codex sandbox')
    parser=argparse.ArgumentParser()
    parser.add_argument('--stage',choices=['prepare','infer'],required=True)
    args=parser.parse_args()
    ws=Path.home()/'LIT/LIT_Phase5_G16_Runs'/G16C
    require(ws.is_dir(),f'Missing G16C original run: {ws}')
    if args.stage=='prepare':
        prepare_stage(ws)
    else:
        infer_stage(ws)


if __name__=='__main__':
    main()
