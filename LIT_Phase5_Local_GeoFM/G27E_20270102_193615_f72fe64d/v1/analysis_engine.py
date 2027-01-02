"""Window-local PCA and display summaries. Model execution is outside this module."""
import numpy as np

def axis_z(x):
    centered=x-x.mean(axis=0)
    sd=centered.std(axis=0)
    return np.divide(centered,sd,out=np.zeros_like(centered),where=sd>1e-8)

def fit(z,policy):
    if policy not in ("CENTER","ZSCORE") or z.ndim!=2 or z.shape[1]!=64 or len(z)<2 or not np.isfinite(z).all():
        raise ValueError("invalid PCA input")
    z=z.astype(float)
    x=z-z.mean(0) if policy=="CENTER" else axis_z(z)
    _,s,v=np.linalg.svd(x,full_matrices=False)
    lam=s*s/(len(x)-1)
    covariance=np.atleast_2d(np.cov(x,rowvar=False))
    eig=np.linalg.eigvalsh(covariance)[::-1]
    np.testing.assert_allclose(np.pad(lam,(0,64-len(lam))),np.clip(eig,0,None),rtol=1e-9,atol=1e-10)
    np.testing.assert_allclose(v@v.T,np.eye(len(v)),rtol=0,atol=1e-10)
    if lam.sum()<=1e-14:
        return dict(state="COLLAPSE",variance=None,cumulative=None,eigenvalues=None,effective_rank=0.,scores=None)
    proportion=lam/lam.sum()
    cumulative=proportion.cumsum()
    assert np.isclose(proportion.sum(),1.,atol=1e-12) and np.all(np.diff(cumulative)>=-1e-14)
    positive=proportion[proportion>0]
    rank=float(np.exp(-np.sum(positive*np.log(positive))))
    assert 1-1e-12<=rank<=min(z.shape)+1e-12
    v=v*np.where(v[np.arange(len(v)),np.argmax(abs(v),axis=1)]<0,-1,1)[:,None]
    scores=x@v[:3].T
    np.testing.assert_allclose(np.var(scores,axis=0,ddof=1),lam[:3],rtol=1e-9,atol=1e-10)
    return dict(state="MEASURED",variance=proportion[:10].tolist(),cumulative=cumulative[:10].tolist(),
                eigenvalues=lam[:10].tolist(),effective_rank=rank,scores=scores)

def analyze(z):
    raw=z.astype(float)
    return {"fits":{k:fit(raw,k) for k in ("CENTER","ZSCORE")},
            "display":{"RAW":raw,"AXIS_ZSCORE":axis_z(raw)}}
