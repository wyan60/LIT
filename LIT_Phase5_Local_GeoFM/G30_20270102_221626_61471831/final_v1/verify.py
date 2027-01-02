"""Read back G30 actual source artifacts without running the model or fitting PCA."""
import base64
import csv
import hashlib
import json
import re
from io import BytesIO
from pathlib import Path

import numpy as np
import rasterio
from PIL import Image

run=Path(__file__).resolve().parents[1]
safe,private,out=run/'safe',run/'restricted',run/'final_v1'
col=safe/'collected'
old=run.parent.parent/'LIT_Phase5_G28_Runs/G28_20270102_203203_16f87ef6'

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def read(path):
    return json.loads(path.read_text())

def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))

def check(value,message):
    if not value:
        raise ValueError(message)

def main():
    gate=read(safe/'G30_INPUT_ACCEPTANCE.json')
    npath=private/'native/RESULT.json'
    native=read(npath)
    collection=read(col/'COLLECTION.json')
    lock=run/'runtime_v2/RUNTIME_LOCK.json'
    check(all(sha(run/f)==h for f,h in read(lock)['files'].items()),'runtime source pins')
    check(native['run_id']==collection['run_id']==gate['run_id']==run.name,'run identity')
    ck=run.parent.parent/'LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01/restricted/Q1'
    binding=read(ck/'G12_FOLD_BINDING.json')
    check(binding['normalizer_sha256']==gate['q1_normalizer_sha256'],'normalizer binding')
    check(sha(ck/'native_v1/TWO_GROUP_SIMULTANEOUS.pt')==native['checkpoint_sha256']==gate['checkpoint_sha256'],'checkpoint SHA')
    check(sha(lock)==native['runtime']['repair_lock_sha256'],'repaired native lock')
    check(native['state']=='PASS_MPS_ADDITIONS' and native['runtime']['device']=='mps' and native['optimizer_updates']==0,'MPS result')
    check(native['dense_forwards']==85 and native['parity_forwards']==3 and native['forwards_total']==88 and native['overlap_32']=='PASS','counter parity')
    check(len(native['parity'])==3 and all(x['max_abs']<=3e-5 and x['max_cosine']<=1e-6 for x in native['parity']),'archived A/B/union native parity')
    ing=private/'NATIVE_INPUT.npz'; raw=private/'native/NEW_GEO.npz'
    op=old/'restricted/native_maps/PRIVATE_64D.npz'
    check(sha(ing)==native['input_sha256']==gate['native_input_sha256'] and sha(raw)==native['output_sha256'],'native input/output SHA')
    check(sha(op)==gate['g28_frozen_latent_sha256'],'G28 stored latent SHA')
    check(sha(npath)==collection['native_receipt_sha256'] and collection['state']=='COMPLETE_COMMON','collection receipt')
    check(all(sha(col/f)==h for f,h in collection['public_files'].items()),'collection file SHA')
    tif=private/'G30_GEO_64D.tif'
    check(sha(tif)==collection['geo_tiff_sha256'],'dense GeoTIFF SHA')
    with np.load(ing,allow_pickle=False) as i,np.load(raw,allow_pickle=False) as n,np.load(op,allow_pickle=False) as o,np.load(private/'MERGED_GEO.npz',allow_pickle=False) as m:
        uid,vec,added=m['uid'],m['geo'],m['added']
        roi=m['roi']
        check(len(uid)==39270 and roi.sum()==167245 and np.all(np.diff(uid)>0),'merged set')
        check(np.array_equal(n['uid'],i['uid']) and np.array_equal(uid[added],n['uid']) and np.array_equal(uid[~added],o['uid']),'extra/reused UID partition')
        check(np.array_equal(vec[added],n['geo']) and np.array_equal(vec[~added],o['geo']),'byte-preserved old and new latent values')
        check(np.isfinite(vec).all() and vec.shape==(39270,64) and vec.dtype==np.float32,'latent matrix')
        check(int(m['heldout_safe'].sum())==6360 and not m['heldout_safe'][added].any() and m['train_overlap'][added].sum()==5805,'Q1 support flags')
        mask=np.zeros(roi.shape,bool)
        where=np.unravel_index(uid,roi.shape)
        mask[where]=True
        check((mask<=roi).all(),'in-ROI set')
        with rasterio.open(tif) as f:
            arr=f.read()
            check(f.crs.to_epsg()==32654 and f.shape==roi.shape and f.count==64 and f.nodata==-9999,'native TIFF grid/schema')
            check(np.array_equal(f.transform.to_gdal(),o['affine']) and np.array_equal(f.dataset_mask()>0,mask),'TIFF affine and validity mask')
            check(np.array_equal(arr[:,where[0],where[1]].T,vec) and (arr[:,~mask]==-9999).all(),'GEOTIFF payload and nodata')
    pub=col/'G30_VIEWER_PUBLIC.html'
    prv=private/'G30_VIEWER_PRIVATE.html'
    for path,panel_count,img_count,shape in [(pub,4,12,(4,4)),(prv,12,48,(roi.shape[1],roi.shape[0]))]:
        html=path.read_text()
        imgs=re.findall(r'data:image/png;base64,([A-Za-z0-9+/=]+)',html)
        check(html.count('<details>')==panel_count and len(imgs)==img_count,'viewer panels')
        for img in imgs:
            with Image.open(BytesIO(base64.b64decode(img,validate=True))) as f:
                check(f.size==shape,'viewer source image shape')
                f.verify()
    pc=rows(col/'PCA_VARIANCE.csv')
    assoc=rows(col/'SPATIAL_MATCH.csv')
    beta=rows(col/'COARSE_RGB.csv')
    for pop,size in [('G30_MERGED',39270),('G30_ADDITIONS',10776)]:
        for mode in ('CENTER','ZSCORE'):
            mats=[a for a in assoc if a['population']==pop and a['policy']==mode]
            check(len(mats)==9 and all(int(a['n'])==size and abs(float(a['pearson']))<=1 for a in mats),'saved score matrix')
            for src in ('S2','AE','GEO'):
                comp=[a for a in pc if (a['population'],a['policy'],a['source'])==(pop,mode,src)]
                check([int(a['pc']) for a in comp]==list(range(1,11)) and all(int(a['n'])==size for a in comp),'saved cumulative count')
                np.testing.assert_allclose(np.cumsum([float(a['share']) for a in comp]),[float(a['cumulative']) for a in comp],rtol=1e-12,atol=1e-12)
                b=[a for a in beta if (a['population'],a['policy'],a['source'])==(pop,mode,src)]
                check(len(b)==16 and sum(int(a['n']) for a in b)==size and all(int(a['n'])>=128 or a['r']==a['g']==a['b']=='' for a in b),'public map aggregation')
    manifest=dict(run_id=run.name,version='1.0',experiment='PARTIAL_INFERENCE_PASS',mission='MISSION_OPEN',roi=167245,
        common=39270,additional=10776,g28_reused=28494,not_inferred=127975,independent_heldout_safe=6360,additional_heldout_safe=0,
        additional_train_context_overlap=5805,optimizer_updates=0,forwards=native['forwards_total'],dense_forwards=85,parity_forwards=3,
        mps_wall_seconds=native['wall_seconds'],native_sha256=sha(npath),collector_receipt_sha256=sha(col/'COLLECTION.json'),
        checkpoint_sha256=native['checkpoint_sha256'],normalizer_sha256=binding['normalizer_sha256'],
        execution_environment={k:native['runtime'][k] for k in ('device','torch','numpy','python')},
        exact_g28_reuse=True,exact_g30_merge=True,geo_mask='PASS',viewer_asset_qa='PASS',browser='GUI_NOT_VERIFIED',
        landscape_accuracy='NOT_TESTED',scientific_adoption='HOLD',independent_boundary='INDEPENDENT_REFERENCE_UNAVAILABLE')
    private_hashes={f.name:sha(f) for f in (prv,tif,private/'MERGED_GEO.npz',raw,ing)}
    (run/'qa/G30_FINAL_PRIVATE_SHA256.json').write_text(json.dumps(private_hashes,indent=2)+'\n')
    (out/'G30_FINAL_RUN_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
    s=native.copy()
    s['runtime']=manifest['execution_environment']|{'repair_lock_sha256':native['runtime']['repair_lock_sha256']}
    (out/'NATIVE_EXECUTION_EVIDENCE.json').write_text(json.dumps(s,indent=2)+'\n')
    for n in collection['public_files']:
        (out/n).write_bytes((col/n).read_bytes())
    print('G30 readback PASS: 39,270 exactly merged; TIFF and viewer assets validated')

if __name__=='__main__':
    main()
