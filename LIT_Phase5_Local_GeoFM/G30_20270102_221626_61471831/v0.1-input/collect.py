"""Hash-verified recovery of G30 native outputs into restricted maps and safe tables."""
import base64
import csv
import html
import os
from io import BytesIO
import numpy as np
import rasterio
from PIL import Image
from reconstruct import RUN,S,P,G28,G7,read,write,sha,check
from reconstruct import source_spectral

def table(path,rows):
    with path.open('x',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def center(x,scale):
    a=x.astype(np.float64)-x.mean(0,dtype=np.float64)
    if scale:
        s=a.std(0)
        a=np.divide(a,s,out=np.zeros_like(a),where=s>1e-8)
    return a

def pair_rv(x,y):
    a,b=center(x,False),center(y,False)
    return float(np.sum((a.T@b)**2)/(np.linalg.norm(a.T@a)*np.linalg.norm(b.T@b)))

def controls(x,use):
    parts=[x[:,0,:13]]
    for lo,hi in ((5,8),(8,11)):
        active=use[:,lo:hi]
        n=active.sum(1,keepdims=True)
        v=np.sum(x[:,lo:hi,:7]*active[:,:,None],axis=1)
        parts.extend([n,np.divide(v,n,out=np.zeros_like(v),where=n>0)])
    return np.column_stack(parts)

def residual(x,ctx):
    q=np.column_stack([np.ones(len(x)),center(ctx,True)])
    return x-q@np.linalg.lstsq(q,x,rcond=1e-8)[0]

def pca(x,mode):
    x=center(x,mode=='ZSCORE')
    e,b=np.linalg.eigh(x.T@x/(len(x)-1))
    e=np.clip(e[::-1],0,None)
    basis=b[:,::-1]
    basis*=np.sign(basis[np.argmax(abs(basis),axis=0),np.arange(len(e))])
    scores=x@basis[:,:3]
    np.testing.assert_allclose(scores.var(0,ddof=1),e[:3],rtol=1e-7,atol=1e-12)
    q=e/e.sum()
    rank=np.exp(-q[q>0]@np.log(q[q>0]))
    lim=np.abs(np.quantile(scores,[.02,.98],axis=0)).max(0)
    u=np.clip(np.divide(scores,lim,out=np.zeros_like(scores),where=lim>0),-1,1)
    rgb=np.rint(127.5*(u+1)).astype(np.uint8)
    return scores,q,rank,rgb,u.astype(np.float32)

def img(a):
    f=BytesIO()
    Image.fromarray(a).save(f,format='PNG',optimize=True)
    return 'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()

def viewer(path,title,panels):
    body=f'<h1>{title}</h1><p>PCごとに独立の尺度。未推論セルは透過。景観分類精度 NOT_TESTED。</p>'
    for name,layers in panels:
        body+=f'<details><summary>{html.escape(name)}</summary><div>'
        for label,a in layers:
            body+=f'<figure><img alt="{html.escape(label)}" src="{img(a)}"><figcaption>{html.escape(label)}</figcaption></figure>'
        body+='</div></details>'
    with path.open('x') as f:
        f.write('<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>body{background:#eef6f2;color:#184941;font:16px/1.6 system-ui;margin:2rem}div{display:flex;flex-wrap:wrap}details{background:white;padding:1rem;margin:.4rem 0}img{width:min(27vw,450px);min-width:180px;image-rendering:pixelated}</style>'+body)

def main():
    os.umask(0o077)
    n=P/'native'
    native=read(n/'RESULT.json')
    gate=read(S/'G30_INPUT_ACCEPTANCE.json')
    result=S/'collected'
    result.mkdir(mode=0o700,exist_ok=True)
    final=result/'COLLECTION.json'
    if final.exists():
        summary=read(final)
        check(summary['native_receipt_sha256']==sha(n/'RESULT.json'),'collection input changed')
        check(all(sha(result/name)==fingerprint for name,fingerprint in summary['public_files'].items()),'completed collection changed')
        print('G30 COMPLETE_COMMON',summary['centers'])
        return
    check(not any(result.iterdir()),'uncommitted partial collection')
    out=n/'NEW_GEO.npz'
    incoming=P/'NATIVE_INPUT.npz'
    check(native['state']=='PASS_MPS_ADDITIONS' and native['input_sha256']==gate['native_input_sha256']==sha(incoming) and
          native['output_sha256']==sha(out) and native['optimizer_updates']==0 and native['checkpoint_sha256']==gate['checkpoint_sha256'],'MPS evidence')
    historical=G28/'restricted/native_maps/PRIVATE_64D.npz'
    prep=G28/'restricted/PREPARED.npz'
    check(sha(historical)==gate['g28_frozen_latent_sha256'] and sha(prep)==gate['g28_prepared_sha256'],'G28 bind')
    old=np.load(historical,allow_pickle=False)
    g28=np.load(prep,allow_pickle=False)
    new=np.load(out,allow_pickle=False)
    inp=np.load(incoming,allow_pickle=False)
    check(np.array_equal(new['uid'],inp['uid']) and np.array_equal(old['uid'],g28['uid']) and not np.intersect1d(new['uid'],old['uid']).size,'merge UID')
    gid=np.r_[old['uid'],new['uid']]
    order=np.argsort(gid)
    uid=gid[order]
    geo=np.vstack([old['geo'],new['geo']])[order]
    check(geo.dtype==np.float32 and geo.shape==(len(uid),64) and np.isfinite(geo).all(),'output shape')
    roi=g28['roi']; shape=roi.shape
    rc=np.unravel_index(uid,shape)
    added=np.isin(uid,new['uid'])
    held=np.r_[g28['heldout_safe'].ravel()[g28['uid']],inp['heldout_safe']][order]
    flags=np.r_[g28['train_overlap'].ravel()[g28['uid']],inp['train_overlap']][order]
    ctx=controls(np.concatenate([g28['x'],inp['x']])[order],np.concatenate([g28['use'],inp['use']])[order])
    with np.load(G7/'C11_Spectral2017_Final10m.npz',allow_pickle=False) as f:
        check((f['valid'][:,rc[0],rc[1]]).all(),'merged S2 support')
        s2=f['values'][:,rc[0],rc[1]].T
    p28=read(G28/'safe/G28_PREPARED_MANIFEST.json')
    ae_path=PathHome()/'LIT_Environment_Backup/ENV-07b2_20261217_200000_22AxLl/C11_AE2017_Raw64_10m.tif'
    check(sha(ae_path)==p28['ae_sha256'],'AE master pin')
    with rasterio.open(ae_path) as f:
        check(np.array_equal(f.transform.to_gdal(),g28['grid_transform']) and f.crs.to_epsg()==32654 and f.shape==shape,'AE grid')
        ae=f.read()[:,rc[0],rc[1]].T
        check((f.read_masks()[:,rc[0],rc[1]]>0).all() and np.isfinite(ae).all(),'AE merged mask')
        profile=f.profile
    profile.update(count=64,nodata=-9999,compress='deflate',predictor=3,tiled=True)
    grid=np.full((64,*shape),-9999,dtype=np.float32)
    grid[:,rc[0],rc[1]]=geo.T
    with rasterio.open(P/'G30_GEO_64D.tif','w',**profile) as f:
        f.write(grid)
        valid=np.zeros(shape,np.uint8);valid[rc]=255
        f.write_mask(valid)
        f.descriptions=tuple(f'Z{i:02}' for i in range(64))
    np.savez_compressed(P/'MERGED_GEO.npz',uid=uid,geo=geo,added=added,heldout_safe=held,train_overlap=flags,roi=roi)
    all_rows,relations,coarse=[],[],[]
    private_panels=[];public_panels=[]
    names=('S2','AE','GEO')
    for label,keep in [('G30_MERGED',np.ones(len(uid),bool)),('G30_ADDITIONS',added)]:
        locs=uid[keep]
        r,c=np.unravel_index(locs,shape)
        blocks=4*(r*4//shape[0])+(c*4//shape[1])
        for mode in ('CENTER','ZSCORE'):
            allsc=[]
            pair_rgbs=[]
            for key,x in zip(names,[s2[keep],ae[keep],geo[keep]]):
                sc,shares,rank,rgb,pc=pca(x,mode)
                allsc.append(sc)
                for j in range(10):
                    all_rows.append(dict(population=label,source=key,policy=mode,n=len(x),pc=j+1,share=shares[j],cumulative=shares[:j+1].sum(),effective_rank=rank))
                def dense(a):
                    gg=np.zeros((roi.size,4),np.uint8)
                    gg[locs,:3]=a
                    gg[locs,3]=255
                    return gg.reshape(shape+(4,))
                private_panels.append((f'{label} {mode} {key}',[('PCA-RGB',dense(rgb)),*((f'PC{j+1}',dense(np.repeat(np.rint(127.5*(1+pc[:,j:j+1])).astype(np.uint8),3,axis=1))) for j in range(3))]))
                cells=np.full((16,3),235,np.uint8)
                for j in range(16):
                    use=blocks==j;count=int(use.sum())
                    values=np.rint(rgb[use].mean(0)).astype(int).tolist() if count>=128 else ['','','']
                    if count>=128:cells[j]=values
                    coarse.append(dict(population=label,source=key,policy=mode,block=j,n=count,r=values[0],g=values[1],b=values[2]))
                pair_rgbs.append((key,cells.reshape(4,4,3)))
            public_panels.append((f'{label} {mode}',pair_rgbs))
            cmat=np.corrcoef(allsc[0].T,allsc[2].T)[:3,3:]
            xx,yy=center(s2[keep],mode=='ZSCORE'),center(geo[keep],mode=='ZSCORE')
            rr=pair_rv(xx,yy)
            adj=pair_rv(residual(xx,ctx[keep]),residual(yy,ctx[keep]))
            for i,j in np.ndindex(3,3):
                relations.append(dict(population=label,policy=mode,n=len(locs),s2_pc=i+1,geo_pc=j+1,pearson=cmat[i,j],linear_RV=rr,conditional_RV=adj))
    table(result/'PCA_VARIANCE.csv',all_rows)
    table(result/'SPATIAL_MATCH.csv',relations)
    table(result/'COARSE_RGB.csv',coarse)
    viewer(P/'G30_VIEWER_PRIVATE.html','G30 閉域10m Viewer',private_panels)
    viewer(result/'G30_VIEWER_PUBLIC.html','G30 公開集計Viewer',public_panels)
    write(final,dict(run_id=RUN.name,state='COMPLETE_COMMON',centers=len(uid),new=int(added.sum()),g28_reused=len(old['uid']),
        missing=int(roi.sum()-len(uid)),heldout_safe=int(held.sum()),added_train_overlap=int((added&flags).sum()),
        native_receipt_sha256=sha(n/'RESULT.json'),geo_tiff_sha256=sha(P/'G30_GEO_64D.tif'),
        public_files={v.name:sha(v) for v in result.iterdir()},mission='MISSION_OPEN',gui='GUI_NOT_VERIFIED'))
    print('G30 COMPLETE_COMMON',len(uid),flush=True)

def PathHome():
    from pathlib import Path
    return Path.home()

if __name__=='__main__':
    main()
