"""Read-only G28 recovery, observed-support gate, and G29 spatial comparison."""
from pathlib import Path
import csv
import hashlib
import json
import os
import time
from datetime import datetime
import numpy as np
from scipy.ndimage import maximum_filter, minimum_filter
from scipy.spatial.distance import pdist
from scipy.stats import spearmanr
import pyarrow.parquet as pq
import rasterio

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parent.parent
SAFE, PRIVATE = RUN/'safe', RUN/'restricted'
G28 = ROOT/'LIT_Phase5_G28_Runs/G28_20270102_203203_16f87ef6'
G7 = ROOT/'LIT_Phase5_G7_Runs/G7_20270101_233230_51608616/restricted'
G12 = ROOT/'LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01'
G16 = ROOT/'LIT_Phase5_G16_Runs/G16C_20270102_143329_cd6c9900/restricted/G16D_derived_product_tile_v01'
AE = Path.home()/'LIT_Environment_Backup/ENV-07b2_20261217_200000_22AxLl/C11_AE2017_Raw64_10m.tif'
TERRAIN = 'C11_Terrain_Physical13_Final10m.npz'
S2 = 'C11_Spectral2017_Final10m.npz'
OBJECTS = ('C11_H27_HOUSE2015_4cities_ROI','C11_Fude2021_4cities_ROI')
OFFSETS = [(0,0),(-9,0),(9,0),(0,-9),(0,9)]
BANDS = ['B2','B3','B4','B5','B6','B7','B8','B8A','B11','B12']

def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def read(p):
    return json.loads(p.read_text())

def write(p, data):
    with p.open('x') as f:
        json.dump(data,f,ensure_ascii=False,indent=2,allow_nan=False)
        f.write('\n')

def tab(name, rows):
    with (SAFE/name).open('x',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def rows(name):
    with (G28/'final_v1'/name).open() as f:
        return list(csv.DictReader(f))

def erode(mask,r):
    return minimum_filter(mask,size=2*r+1,mode='constant',cval=0)

def shifted(mask,r,c):
    out=np.roll(mask,(-r,-c),(0,1))
    if r>0: out[-r:]=False
    if r<0: out[:-r]=False
    if c>0: out[:,-c:]=False
    if c<0: out[:,:-c]=False
    return out

def block_grid(shape):
    r,c=np.indices(shape)
    return 4*np.minimum(r*4//shape[0],3)+np.minimum(c*4//shape[1],3)

def spectral_support(valid):
    return np.logical_and.reduce([shifted(erode(valid,4),r,c) for r,c in OFFSETS])

def instant():
    return datetime.now().astimezone().isoformat()

def guard(condition, reason):
    if not condition:
        raise ValueError(reason)

def coverage():
    prep=read(G28/'safe/G28_PREPARED_MANIFEST.json')
    archive=read(G28/'qa/final_v1/G28_FINAL_REMOTE_READBACK.json')
    guard(archive['archive']=='ARCHIVE_PASS','G28 archive')
    old=G28/'restricted/PREPARED.npz'
    guard(sha(old)==prep['prepared_sha256'],'G28 input pin')
    p=dict(np.load(old,allow_pickle=False))
    roi,strict=p['roi'],p['eligible']
    manifest=read(G7/'G7_RESTRICTED_OUTPUT_MANIFEST.json')['artifacts']
    gsources=[TERRAIN,S2,'terrain_folds.npz']
    gsources.extend(s+'_anchor_context.parquet' for s in OBJECTS)
    pins={n:sha(G7/n) for n in gsources}
    guard(all(pins[n]==manifest[n]['sha256'] for n in gsources),'selected G7 pins')
    t=np.load(G7/TERRAIN,allow_pickle=False)
    s=np.load(G7/S2,allow_pickle=False)
    tvalid=t['valid'] & np.isfinite(t['values'])
    svalid=s['valid'] & np.isfinite(s['values'])
    guard(np.array_equal(s['transform'],t['transform']) and np.array_equal(t['transform'],p['grid_transform']),'G7 grid')
    tcenter=tvalid.all(0)
    scenter=svalid.all(0)
    old_terrain=erode(roi&tcenter,56)
    physical=erode(tcenter,56)
    data_extent=erode(np.ones_like(roi),56)
    s_ok=spectral_support(scenter)
    alt=roi & physical & s_ok
    guard(np.array_equal(strict,roi & old_terrain & spectral_support(scenter & roi)) and np.array_equal(alt,strict),'eligible set changed: new object QA/native stage needed')
    uid=p['uid']
    guard(np.array_equal(uid,np.flatnonzero(strict)),'G28 UID binding')
    safe=p['heldout_safe']
    guard(safe.sum()==6360 and not (safe & p['train_overlap']).any(),'heldout binding')
    with np.load(G7/'terrain_folds.npz',allow_pickle=False) as f:
        folds=f['splits']
    tags=p['fold_tag']
    guard(all(np.array_equal(folds[1,j-1],(tags==j)&tcenter) for j in (1,2,3)),'Q1 fold binding')

    objects=[]
    for name in OBJECTS:
        context=pq.read_table(G7/(name+'_anchor_context.parquet'),columns=['anchor_id','center_distance_m'])
        ids=context['anchor_id'].to_numpy()
        dist=context['center_distance_m'].to_numpy()
        guard((ids>=0).all() and (ids<roi.size).all(),'object UID range')
        mask=np.zeros(roi.size,dtype=bool)
        mask[ids[np.isfinite(dist)&(dist<=30)]]=True
        objects.append(mask.reshape(roi.shape))

    left=roi & ~strict
    flags={
        'OUTSIDE_RASTER_56_CELL_WINDOW':~data_extent,
        'OUTSIDE_ROI_56_CELL_WINDOW':~erode(roi,56),
        'PHYSICAL13_INVALID_CENTER':~tcenter,
        'PHYSICAL13_56_SUPPORT_FAIL':~physical,
        'S2_10B_INVALID_CENTER':~scenter,
        'S2_10B_RADIUS4_WITH_OFFSETS_FAIL':~s_ok,
        'H27_LINK_PRESENT_IN_REGISTER':objects[0],
        'H27_NO_LINK_ABSENCE_UNKNOWN':~objects[0],
        'FUDE_LINK_PRESENT_IN_REGISTER':objects[1],
        'FUDE_NO_LINK_ABSENCE_UNKNOWN':~objects[1],
        'Q1_TRAIN_CENTER':tags==1,
        'Q1_HELDOUT_CENTER':tags==2,
        'Q1_PURGE_CENTER':tags==3,
        'Q1_TRAIN_CONTEXT_OVERLAP':p['train_overlap'],
        'Q1_HELDOUT_SAFE':safe,
    }
    columns=[
        ('OUTSIDE_RASTER_56_CELL_WINDOW',~data_extent),
        ('PHYSICAL13_INVALID_CENTER',~tcenter),
        ('PHYSICAL13_NEIGHBOR_INVALID',~physical),
        ('S2_SUPPORT_FAIL',~s_ok),
    ]
    remaining=left.copy()
    main={}
    main_map=np.zeros(roi.shape,np.uint8)
    for j,(name,bad) in enumerate(columns,1):
        selected=remaining & bad
        main[name]=int(selected.sum())
        main_map[selected]=j
        remaining &= ~bad
    guard(not remaining.any(),'unclassified support failure')
    tab('SUPPORT_OVERLAP.csv',[dict(flag=k,roi=int((v&roi).sum()),strict=int((v&strict).sum()),unsupported=int((v&left).sum())) for k,v in flags.items()])
    tab('SUPPORT_PRIMARY.csv',[dict(primary=k,unsupported=v) for k,v in main.items()])
    tab('BAND_VALIDITY.csv',[dict(source=nm,band=label,valid_roi=int((v&roi).sum()),valid_offroi=int((v&~roi).sum()),missing_roi=int((~v&roi).sum())) for nm,labels,masks in [('Physical13',[f'b{i}' for i in range(1,14)],tvalid),('S2_2017',BANDS,svalid)] for label,v in zip(labels,masks)])
    tab('FOLD_SUPPORT.csv',[dict(fold=f'Q{j}',train_valid_roi=int((f[0]&roi).sum()),heldout_valid_roi=int((f[1]&roi).sum()),purge_valid_roi=int((f[2]&roi).sum()),heldout_halo_on_g28=int((erode(f[1]&roi,56)&strict).sum())) for j,f in enumerate(folds)])
    blocks=block_grid(roi.shape)
    tab('COVERAGE_BLOCKS.csv',[dict(block=j,n_roi=int((roi&(blocks==j)).sum()),strict=int((strict&(blocks==j)).sum()),unsupported=int((left&(blocks==j)).sum()),heldout_safe=int((safe&(blocks==j)).sum())) for j in range(16)])
    np.savez_compressed(PRIVATE/'G29_SUPPORT.npz',roi=roi,strict=strict,heldout=safe,primary=main_map,tvalid=tcenter,svalid=s_ok,fold_tag=tags,train_overlap=p['train_overlap'],affine=p['grid_transform'],h27_link=objects[0],fude_link=objects[1])
    state=dict(roi=int(roi.sum()),strict=int(strict.sum()),expanded_input_compatible=0,unsupported=int(left.sum()),heldout_safe=int(safe.sum()),
               terrain_offroi_all13_valid=int((~roi&tcenter).sum()),s2_offroi_all10_valid=int((~roi&scenter).sum()),
               pinned_g7=pins,normalizer_sha256=prep['normalizer_sha256'],checkpoint_sha256=prep['checkpoint_sha256'],
               terrain_outside_source='Registered C11 Physical13 covers the original lattice; C11 DEM5A 1000m buffer is raw elevation, not a same-definition 13-band product. No compatible extended Physical13 registered in reviewed assets.',
               object_absence='No positive link means absence unverified. Existing G28 token masking remains fixed.',
               new_token_assembly='NOT_APPLICABLE_NO_TERRAIN_ELIGIBLE_ADDITIONS',inference_forwards_if_eligible=0)
    write(SAFE/'G29_COVERAGE.json',state)
    return p,s['values'],state

def rgb(score):
    scale=np.abs(np.quantile(score,[.02,.98],axis=0)).max(0)
    z=np.clip(np.divide(score,scale,out=np.zeros_like(score),where=scale>0),-1,1)
    return np.rint(127.5*(z+1)).astype(np.uint8),scale,z

def pca(x,policy):
    x=x.astype(float)-x.mean(0,dtype=float)
    if policy=='ZSCORE':
        sd=x.std(0)
        x=np.divide(x,sd,out=np.zeros_like(x),where=sd>1e-8)
    val,load=np.linalg.eigh(x.T@x/(len(x)-1))
    val=np.maximum(val[::-1],0)
    load=load[:,::-1]
    load*=np.sign(load[np.argmax(abs(load),axis=0),np.arange(len(val))])
    scores=x@load[:,:3]
    np.testing.assert_allclose(scores.var(0,ddof=1),val[:3],rtol=1e-8,atol=1e-12)
    ratio=val/val.sum()
    q=ratio[ratio>0]
    return scores,val,ratio,np.exp(-q@np.log(q))

def recover_scores(x, persisted, scale):
    # Stored map has unit-scale clipped PC scores. Fit each archived projection
    # only where its original scores survive, with no refit of PCA axes.
    center=x.astype(float)-x.mean(0,dtype=float)
    scores=[]
    errors=[]
    for j in range(3):
        good=np.abs(persisted[:,j])<.95
        w,_,rank,_=np.linalg.lstsq(center[good],persisted[good,j]*scale[j],rcond=1e-8)
        guard(rank>0,'archived score recovery rank')
        reconstructed=center@w
        np.testing.assert_allclose(np.clip(reconstructed/scale[j],-1,1),persisted[:,j],atol=3e-6,rtol=0)
        scores.append(reconstructed)
        errors.append(float(np.max(np.abs(np.clip(reconstructed/scale[j],-1,1)-persisted[:,j]))))
    return np.stack(scores,axis=1),max(errors)

def rv(x,y):
    xc=x-x.mean(0)
    yc=y-y.mean(0)
    return float(np.sum((xc.T@yc)**2)/(np.linalg.norm(xc.T@xc)*np.linalg.norm(yc.T@yc)))

def standards(train,test):
    mu=train.mean(0)
    sd=train.std(0)
    sd=np.where(sd>1e-8,sd,1)
    return (train-mu)/sd,(test-mu)/sd

def controls(p):
    x,u=p['x'],p['use']
    inputs=[x[:,0,:13]]
    for lo,hi in ((5,8),(8,11)):
        active=u[:,lo:hi]
        count=active.sum(1,keepdims=True)
        mean=np.divide((x[:,lo:hi,:7]*active[:,:,None]).sum(1),count,out=np.zeros((len(x),7)),where=count>0)
        inputs.extend([count,mean])
    return np.column_stack(inputs).astype(float)

def residual(x,c):
    cs,_=standards(c,c)
    design=np.column_stack([np.ones(len(c)),cs])
    return x-design@np.linalg.lstsq(design,x,rcond=1e-8)[0]

def model_score(train,test,y_train,y_test):
    x,z=standards(train,test)
    mean=y_train.mean(0)
    centered=y_train-mean
    yhat=mean+z@np.linalg.solve(x.T@x+len(x)*np.eye(x.shape[1]),x.T@centered)
    denom=np.sum((y_test-mean)**2)
    return float(1-np.sum((y_test-yhat)**2)/denom)

def analysis(p,spec,state):
    refs=read(G28/'restricted/native_maps/G28_FINAL_SHA256_PRIVATE.json')
    check=G28/'restricted/native_maps'
    checks={}
    for n in ('PRIVATE_64D.npz','PRIVATE_PCA_MAPS.npz','G28_VIEWER_PRIVATE.html'):
        checks[n]=sha(check/n)
        reference=refs[n]
        guard(checks[n]==(reference['sha256'] if isinstance(reference,dict) else reference),'G28 frozen output pin '+n)
    native=np.load(check/'PRIVATE_64D.npz',allow_pickle=False)
    frozen=np.load(check/'PRIVATE_PCA_MAPS.npz',allow_pickle=False)
    uid=p['uid']
    geo=native['geo'].astype(float)
    guard(np.array_equal(native['uid'],uid) and np.isfinite(geo).all() and geo.shape==(28494,64),'G28 native array binding')
    guard(str(native['checkpoint_sha256'])==state['checkpoint_sha256'],'G28 checkpoint fingerprint')
    grid=p['roi']
    safe=p['heldout_safe'].ravel()[uid]
    # Read back exact G16D/G28 overlap. No forward call is involved.
    gr=np.load(G16/'PRIVATE_TILE_EMBEDDINGS.npz',allow_pickle=False)
    gi=np.load(G16/'PRIVATE_INPUT_TILES.npz',allow_pickle=False)
    ia,ib,iu=[p['parity_'+k] for k in ('A','B','union')]
    common,ai,bi=np.intersect1d(ia,ib,return_indices=True)
    guard(len(common)==32 and len(iu)==96,'G16D overlap size')
    maxerr=0
    for idx,n in ((ia,'a'),(ib,'b'),(iu,'union')):
        guard(np.array_equal(p['x'][idx],gi[n+'_x']) and np.array_equal(p['use'][idx],gi[n+'_mask']),'G16D input mismatch')
        for mode,key in [('geo','TARGET_HIDDEN_GEO_CONTEXT'),('visible','VISIBLE_NEIGHBOR')]:
            a,b=native[mode][idx],gr[n+'_'+key]
            np.testing.assert_allclose(a,b,atol=3e-5,rtol=2e-5)
            cos=1-np.sum(a.astype(float)*b,axis=1)/(np.linalg.norm(a.astype(float),axis=1)*np.linalg.norm(b.astype(float),axis=1))
            guard(cos.max()<=1e-6,'G16D cosine')
            maxerr=max(maxerr,float(np.max(abs(a-b))))
    for key in ('TARGET_HIDDEN_GEO_CONTEXT','VISIBLE_NEIGHBOR'):
        np.testing.assert_allclose(gr['a_'+key][ai],gr['b_'+key][bi],atol=3e-5,rtol=2e-5)

    guard(sha(AE)==read(G28/'safe/G28_PREPARED_MANIFEST.json')['ae_sha256'],'AE source pin')
    with rasterio.open(AE) as f:
        guard(f.shape==grid.shape and f.crs.to_epsg()==32654 and np.array_equal(f.transform.to_gdal(),p['grid_transform']),'AE pixel binding')
        ae=f.read()[:,grid].T
        guard(f.count==64 and (f.read_masks()[:,grid]>0).all() and np.isfinite(ae).all(),'AE full nominal coverage')
    s2=spec[:,grid].T
    full=np.flatnonzero(grid)
    ix=np.searchsorted(full,uid)
    guard(np.array_equal(full[ix],uid) and np.array_equal(s2[ix],p['s2']) and np.array_equal(ae[ix],p['ae']),'G28/full native raster membership')
    table=rows('PCA_SUMMARY.csv')
    variances=rows('PCA_VARIANCE.csv')
    out=[{'provenance':'G28_REUSE',**r} for r in table if r['population'] in {'DENSE_COMMON','HELDOUT_SAFE'}]
    pc=[{'provenance':'G28_REUSE',**r} for r in variances if r['population'] in {'DENSE_COMMON','HELDOUT_SAFE'}]
    maps={}
    coarse=[]
    for orig,x in [('S2_10B',s2),('AE_RAW64',ae)]:
        for policy in ('CENTER','ZSCORE'):
            sc,e,q,rank=pca(x,policy)
            label='FULL_NOMINAL_ROI_PAIRED_S2_AE'
            prefix=f'{label}_{orig}_{policy}'
            colors,scale,pc_norm=rgb(sc)
            maps[prefix+'_rgb']=colors
            maps[prefix+'_pc']=pc_norm.astype(np.float32)
            out.append(dict(provenance='G29_NEW_PAIRED_POPULATION',population=label,origin=orig,policy=policy,n=len(full),n_dims=x.shape[1],effective_rank=rank,pc1_pct=100*q[0],pc3_cumulative_pct=100*q[:3].sum(),residual_pc4plus_pct=100*q[3:].sum()))
            for j in range(10):
                pc.append(dict(provenance='G29_NEW_PAIRED_POPULATION',population=label,origin=orig,policy=policy,n=len(full),pc=j+1,eigenvalue=e[j],share=q[j],cumulative=q[:j+1].sum(),pca_rgb_extent=scale[j] if j<3 else ''))
    for population,ids in [('FULL_NOMINAL_ROI_PAIRED_S2_AE',full),('DENSE_COMMON',uid),('HELDOUT_SAFE',uid[safe])]:
        for key in ['S2_10B','AE_RAW64','GEO_Q1','VISIBLE_Q1']:
            for policy in ['CENTER','ZSCORE']:
                prefix=f'{population}_{key}_{policy}'
                if population=='FULL_NOMINAL_ROI_PAIRED_S2_AE' and key.endswith('Q1'):
                    continue
                if prefix+'_rgb' in maps:
                    values=maps[prefix+'_rgb']
                else:
                    guard(np.array_equal(frozen[prefix+'_uid'],ids),'G28 PC UID binding')
                    values=frozen[prefix+'_rgb']
                groups=block_grid(grid.shape).ravel()[ids]
                for j in range(16):
                    sel=groups==j
                    n=int(sel.sum())
                    mean=np.rint(values[sel].mean(0)).astype(int).tolist() if n>=128 else ['','','']
                    coarse.append(dict(population=population,origin=key,policy=policy,block=j,n=n,r=mean[0],g=mean[1],b=mean[2]))
    tab('PCA_SUMMARY.csv',out)
    tab('PCA_VARIANCE.csv',pc)
    tab('COARSE_RGB.csv',coarse)
    np.savez_compressed(PRIVATE/'G29_FULL_SOURCE_PCA.npz',uid=full,shape=grid.shape,affine=p['grid_transform'],**maps)

    scores=[]
    for key,x in [('S2_10B',p['s2']),('GEO_Q1',geo)]:
        prefix='DENSE_COMMON_'+key+'_CENTER'
        eig=[r for r in variances if r['population']=='DENSE_COMMON' and r['origin']==key and r['policy']=='CENTER'][:3]
        scale=[float(r['pca_rgb_extent']) for r in eig]
        a,err=recover_scores(x,frozen[prefix+'_pc'],np.asarray(scale))
        np.testing.assert_allclose(a.var(0,ddof=1),[float(r['eigenvalue']) for r in eig],rtol=2e-6,atol=1e-9)
        scores.append((a,err))
    src,lat=p['s2'].astype(float),geo
    c=controls(p)
    sectors=block_grid(grid.shape).ravel()[uid]
    assoc=[]
    corr=[]
    for label,keep in [('DENSE_COMMON',np.ones(len(uid),bool)),('HELDOUT_SAFE',safe)]:
        x,y=src[keep],lat[keep]
        rc=np.c_[uid[keep]//grid.shape[1],uid[keep]%grid.shape[1]]
        cx,cy=residual(x,c[keep]),residual(y,c[keep])
        links=p['use'][keep]
        a,b=scores[0][0][keep],scores[1][0][keep]
        z=np.corrcoef(a.T,b.T)[:3,3:]
        corr.extend(dict(population=label,s2_pc=i+1,geo_pc=j+1,r=z[i,j],n=len(x)) for i in range(3) for j in range(3))
        assoc.append(dict(population=label,n=len(x),rv_raw=rv(x,y),rv_conditioned=rv(cx,cy),rv_zscore=rv(standards(x,x)[0],standards(y,y)[0]),
                          pc1_r=z[0,0],linked_h27=int(links[:,5:8].any(1).sum()),linked_fude=int(links[:,8:11].any(1).sum())))
        rng=np.random.default_rng(290102)
        sample=np.sort(rng.choice(len(x),1024,replace=False))
        d=pdist(rc[sample])*10
        dx,dy=pdist(x[sample]),pdist(y[sample])
        ax,ay=pdist(cx[sample]),pdist(cy[sample])
        data=[]
        for j,k in [(0,100),(100,500),(500,float('inf'))]:
            mask=(d>j)&(d<=k)
            data.append(dict(distance_m=f'{j}–{k}',pairs=int(mask.sum()),spearman=float(spearmanr(dx[mask],dy[mask]).statistic),conditioned=float(spearmanr(ax[mask],ay[mask]).statistic)))
        tab('PAIR_DISTANCE_'+label+'.csv',data)
    tab('SPATIAL_ASSOCIATION.csv',assoc)
    tab('PC_SCORE_CORRELATION.csv',corr)
    blocks=[]
    for block in range(16):
        test=safe&(sectors==block)
        test_grid=np.zeros(grid.size,bool)
        test_grid[uid[test]]=True
        blocked=maximum_filter(test_grid.reshape(grid.shape),size=225,mode='constant',cval=0).ravel()[uid]
        train=~blocked
        if test.sum()<128 or train.sum()<128:
            blocks.append(dict(block=block,test_n=int(test.sum()),train_n=int(train.sum()),state='INSUFFICIENT',r2_geo='',r2_terrain_object='',r2_combined=''))
            continue
        y_train,y_test=standards(src[train],src[test])
        def score(design):
            return model_score(design[train],design[test],y_train,y_test)
        blocks.append(dict(block=block,test_n=int(test.sum()),train_n=int(train.sum()),state='DESCRIPTIVE_BUFFERED',r2_geo=score(lat),r2_terrain_object=score(c),r2_combined=score(np.column_stack([lat,c]))))
    tab('BUFFERED_BLOCKS.csv',blocks)
    return dict(g28_private_hashes=checks,g16d_input_sha256=sha(G16/'PRIVATE_INPUT_TILES.npz'),g16d_latent_sha256=sha(G16/'PRIVATE_TILE_EMBEDDINGS.npz'),
                common_g16d_input_centers=96,overlap_g16d_centers=32,max_abs_g16d_to_g28=maxerr,pc_score_archive_max_scaled_errors=[v[1] for v in scores],
                n_g28_reused=len(uid),n_full_s2_ae=len(full),supported_buffered_blocks=sum(b['state']=='DESCRIPTIVE_BUFFERED' for b in blocks))

def main():
    os.umask(0o077)
    started=instant()
    tic=time.perf_counter()
    p,s,state=coverage()
    proof=analysis(p,s,state)
    write(SAFE/'G29_RUN_MANIFEST.json',dict(run_id=RUN.name,start=started,end=instant(),wall_seconds=time.perf_counter()-tic,
        protocol_sha256=sha(SAFE/'PROTOCOL.json'),coverage_sha256=sha(SAFE/'G29_COVERAGE.json'),g28_final_manifest_sha256=sha(G28/'final_v1/G28_FINAL_RUN_MANIFEST.json'),
        stages={'G29-0':'PASS_NO_EXPANDED_SUPPORT','G29-A':'NOT_RUN_NO_NEW_ELIGIBLE_CELLS','G29-B':'PASS_G28_COMMON_AND_FULL_ROI_S2_AE_ONLY'},
        new_optimizer_updates=0,new_mps_forwards=0,expanded_three_way='NOT_AVAILABLE',browser='GUI_NOT_VERIFIED',landscape_accuracy='NOT_TESTED',
        scientific_adoption='HOLD',independent_boundary='INDEPENDENT_REFERENCE_UNAVAILABLE',**proof))
    print(RUN.name,state['strict'],state['expanded_input_compatible'],state['unsupported'],proof['supported_buffered_blocks'])

if __name__=='__main__':
    main()
