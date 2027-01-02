"""Mac native Q1 inference. Fits no model and never regenerates dense G28 rows."""
import os
import platform
import sys
import time
from pathlib import Path
import numpy as np
from runtime_io import RUN,S,P,G28,WS,read,write,sha,check

def main():
    os.umask(0o077)
    runtime=RUN/'runtime_v2'
    repair=read(runtime/'RUNTIME_LOCK.json')
    check(all(sha(RUN/n)==h for n,h in repair['files'].items()),'G30 runtime repair lock')
    check(Path(sys.executable).resolve()==(Path.home()/'miniforge3/envs/lit_p5_mps/bin/python3.11').resolve() and
          platform.python_version()=='3.11.11','G28 native Python identity mismatch')
    gate=read(S/'G30_INPUT_ACCEPTANCE.json')
    lock=read(S/'NATIVE_LOCK.json')
    check(all(sha(S/n)==h for n,h in lock['scripts'].items()),'runner source lock')
    check(sha(S/'G30_INPUT_ACCEPTANCE.json')==lock['gate_sha256'],'input gate SHA')
    check(gate['state']=='READY_FOR_NATIVE_MPS' and sha(P/'NATIVE_INPUT.npz')==gate['native_input_sha256'],'native input binding')
    check(not os.environ.get('CODEX_SANDBOX') and os.environ.get('PYTORCH_ENABLE_MPS_FALLBACK','0')=='0','Use normal Mac MPS without fallback')
    dst=P/'native'
    dst.mkdir(mode=0o700,exist_ok=True)
    receipt=dst/'RESULT.json'
    if receipt.exists():
        r=read(receipt)
        check(r['input_sha256']==gate['native_input_sha256'] and r['state']=='PASS_MPS_ADDITIONS' and
              sha(dst/'NEW_GEO.npz')==r['output_sha256'],'finished run lock')
        print('G30 PASS_MPS_ADDITIONS',r['centers'],r['forwards_total'])
        return
    guard=dst/'IN_PROGRESS'
    with guard.open('x') as marker:
        marker.write(str(os.getpid()))
    try:
        import torch
        check(os.path.commonpath([sys.prefix,torch.__file__])==sys.prefix and
              os.path.commonpath([sys.prefix,np.__file__])==sys.prefix,'native package origin mismatch')
        check(platform.machine()=='arm64' and torch.__version__=='2.16.0' and torch.backends.mps.is_available(),'native MPS runtime identity')
        # Exercise the NumPy ABI and a real MPS tensor before loading the model.
        probe=torch.from_numpy(np.array([1.0],dtype=np.float32)).to('mps').cpu().numpy()
        check(probe.tolist()==[1.0],'NumPy/Torch/MPS interop failed')
        if sys.argv[1:]==['--check']:
            print('G30 NATIVE ENV PASS',platform.python_version(),np.__version__,torch.__version__,'mps',flush=True)
            return
        check(not sys.argv[1:],'unexpected native argument')
        q12=WS/'LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01'
        sys.path.insert(0,str(q12/'safe'))
        import g12_common
        ck=q12/'restricted/Q1/native_v1/TWO_GROUP_SIMULTANEOUS.pt'
        check(sha(ck)==gate['checkpoint_sha256'],'Q1 checkpoint pin')
        pack=torch.load(ck,map_location='cpu',weights_only=True)
        check(pack['fold']=='Q1' and pack['architecture']=='64D/2layers/4heads' and pack['group_count']==2 and
              pack['preregistration_sha256']==g12_common.read_lock(q12)[1]['sha256'],'Q1 model contract')
        net=g12_common.legacy(q12,'model_g11').Encoder()
        net.load_state_dict(pack['model_state'],strict=True)
        net.requires_grad_(False).to('mps').eval()
        starts=time.time()
        a=np.load(P/'NATIVE_INPUT.npz',allow_pickle=False)
        prepared=G28/'restricted/PREPARED.npz'
        historical=G28/'restricted/native_maps/PRIVATE_64D.npz'
        check(sha(prepared)==gate['g28_prepared_sha256'] and sha(historical)==gate['g28_frozen_latent_sha256'],'G28 private lineage')
        p=np.load(prepared,allow_pickle=False); old=np.load(historical,allow_pickle=False)
        check(np.array_equal(p['uid'],old['uid']) and np.intersect1d(p['uid'],a['uid']).size==0,'new UID exclusivity')
        typ=torch.tensor(a['types'].tolist(),dtype=torch.long,device='mps')
        calls=[0]
        def forward(x,m):
            inputs=torch.tensor(np.where(m[...,None],x,0).tolist(),dtype=torch.float32,device='mps')
            pads=torch.tensor(m.tolist(),dtype=torch.bool,device='mps')
            with torch.inference_mode():
                _,z=net(inputs,typ,pads)
            calls[0]+=1
            check(z.device.type=='mps' and z.shape==(len(x),64) and torch.isfinite(z).all().item(),'native finite/shape')
            return z.detach().cpu().numpy()
        evidence=[]
        predictions={}
        for label in ('A','B','union'):
            ids=p['parity_'+label]
            z=forward(p['x'][ids],p['geo'][ids])
            v=old['geo'][ids]
            np.testing.assert_allclose(z,v,atol=3e-5,rtol=2e-5)
            c=1-np.sum(z.astype(float)*v,1)/(np.linalg.norm(z.astype(float),axis=1)*np.linalg.norm(v.astype(float),axis=1))
            check(c.max()<=1e-6,'G28 cos parity')
            predictions[label]=z
            evidence.append(dict(check=label,n=len(ids),max_abs=float(abs(z-v).max()),max_cosine=float(c.max())))
        co,ai,bi=np.intersect1d(p['parity_A'],p['parity_B'],return_indices=True)
        check(len(co)==32,'G16D overlap')
        np.testing.assert_allclose(predictions['A'][ai],predictions['B'][bi],atol=3e-5,rtol=2e-5)
        x,m,u=a['x'],a['geo'],a['uid']
        check(len(u)==gate['additional'] and np.all(np.diff(u)>0) and x.shape==(len(u),13,36) and
              m[:,0].all() and not m[:,1:5].any() and not m[:,11:].any(),'G30 frozen input shape/mask')
        results=[]
        for j in range(0,len(u),128):
            results.append(forward(x[j:j+128],m[j:j+128]))
        torch.mps.synchronize()
        target=dst/'NEW_GEO.npz'
        temp=dst/'NEW_GEO.tmp'
        with temp.open('xb') as fh:
            np.savez_compressed(fh,uid=u,geo=np.concatenate(results))
        check(not target.exists(),'uncommitted output present')
        temp.rename(target)
        r=dict(run_id=RUN.name,state='PASS_MPS_ADDITIONS',centers=len(u),g28_reused=len(old['uid']),forwards_total=calls[0],dense_forwards=calls[0]-3,
               parity_forwards=3,parity=evidence,overlap_32='PASS',wall_seconds=time.time()-starts,optimizer_updates=0,
               input_sha256=sha(P/'NATIVE_INPUT.npz'),checkpoint_sha256=sha(ck),output_sha256=sha(target),
               runtime=dict(device='mps',torch=torch.__version__,numpy=np.__version__,python=platform.python_version(),
                            executable=str(Path(sys.executable).resolve()),repair_lock_sha256=sha(runtime/'RUNTIME_LOCK.json')),mission='MISSION_OPEN')
        write(receipt,r)
        print('G30 PASS_MPS_ADDITIONS',r['centers'],r['forwards_total'],flush=True)
    finally:
        guard.unlink(missing_ok=True)

if __name__=='__main__':
    main()
