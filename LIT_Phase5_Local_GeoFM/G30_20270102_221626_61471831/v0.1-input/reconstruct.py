"""C11 T1b/T4b Physical13 replay and expanded 10m input support."""
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
import rasterio
from affine import Affine
from scipy.signal import fftconvolve
from scipy.ndimage import minimum_filter

RUN=Path(__file__).resolve().parents[1]
WS=RUN.parent.parent
S,P=RUN/'safe',RUN/'restricted'
G28=WS/'LIT_Phase5_G28_Runs/G28_20270102_203203_16f87ef6'
G7=WS/'LIT_Phase5_G7_Runs/G7_20270101_233230_51608616/restricted'
BANDS=['Elevation','Slope','Eastness','Northness','TPI_50','TPI_150','TPI_500','ElevationSD_50','ElevationSD_150','ElevationSD_500','SlopeSD_50','SlopeSD_150','TR_150_500']
PAD=56

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def read(path):
    return json.loads(path.read_text())

def write(path,data):
    with path.open('x') as f:json.dump(data,f,indent=2,allow_nan=False);f.write('\n')

def check(value,message):
    if not value:raise ValueError(message)

def savecsv(name,rows):
    with (S/name).open('x',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)

def archive():
    pattern='Library/CloudStorage/GoogleDrive-*/*/GeoAI Platform/C_series/C11_C12_Research_Archive/C11_C12_Research_Archive_完全版'
    return next(Path.home().glob(pattern))

def moment(a,r):
    u=np.arange(-r//5,r//5+1)
    k=(u[:,None]**2+u[None,:]**2<=(r//5)**2).astype(float)
    valid=np.isfinite(a)
    b=np.where(valid,a,0)
    n=np.rint(fftconvolve(valid.astype(float),k,mode='same'))
    s=fftconvolve(b,k,mode='same')
    ss=fftconvolve(b*b,k,mode='same')
    avg=np.divide(s,n,out=np.full_like(s,np.nan),where=n>0)
    var=np.divide(ss,n,out=np.full_like(ss,np.nan),where=n>0)-avg*avg
    return avg,np.sqrt(np.maximum(0,var)),n/k.sum()

def recipe(z):
    x=np.full_like(z,np.nan)
    y=x.copy()
    x[:,1:-1]=(z[:,2:]-z[:,:-2])/10
    y[1:-1,:]=(z[:-2,:]-z[2:,:])/10
    x[~np.isfinite(z)]=np.nan
    y[~np.isfinite(z)]=np.nan
    hyp=np.hypot(x,y)
    slope=np.degrees(np.arctan(hyp))
    denom=np.sqrt(1+x*x+y*y)
    arrays=[z,slope,-x/denom,-y/denom]
    tpi,dem_sd,slope_sd=[],[],[]
    all_obs=None
    for rad in (50,150,500):
        mean,sd,frac=moment(z,rad)
        mask=np.isfinite(z)&(frac>=.90-1e-10)
        tpi.append(np.where(mask,z-mean,np.nan))
        dem_sd.append(np.where(mask,sd,np.nan))
        if rad!=500:
            _,ssd,sfrac=moment(slope,rad)
            slope_sd.append(np.where(np.isfinite(slope)&(sfrac>=.90-1e-10),ssd,np.nan))
        else:
            all_obs=frac >= 1-1e-10
    return arrays+tpi+dem_sd+slope_sd,all_obs

def enlarged(dem,dt,ten,h,w):
    col,row=(~dt)*(ten.c,ten.f)
    c,r=round(col),round(row)
    check(abs(c-col)<1e-8 and abs(r-row)<1e-8 and dt.a==5 and dt.e==-5,'5m input phase')
    hh,ww=h*2,w*2
    off_h,off_w=max(-r,0),max(-c,0)
    ymin,xmin=max(0,r),max(0,c)
    hcopy,wcopy=min(dem.shape[0]-ymin,hh-off_h),min(dem.shape[1]-xmin,ww-off_w)
    def crop(a):
        out=np.full((hh,ww),np.nan)
        out[off_h:off_h+hcopy,off_w:off_w+wcopy]=a[ymin:ymin+hcopy,xmin:xmin+wcopy]
        return out.reshape(h,2,w,2)
    a,all_obs=recipe(dem)
    bands=[crop(v).mean((1,3)).astype(np.float32) for v in a]
    ratio=np.divide(bands[8],bands[9],out=np.full((h,w),np.nan),where=bands[9]>=np.float32(.1)).astype(np.float32)
    observed=crop(all_obs).min((1,3))==1
    yr,xr=np.ogrid[r:r+hh,c:c+ww]
    geom5=(yr>=100)&(yr<dem.shape[0]-100)&(xr>=100)&(xr<dem.shape[1]-100)
    geom=geom5.reshape(h,2,w,2).all((1,3))
    return np.stack([*bands,ratio]),geom,observed

def er(a,r):
    return minimum_filter(a,size=2*r+1,mode='constant',cval=0).astype(bool)

def shift(a,dr,dc):
    b=np.roll(a,(-dr,-dc),(0,1))
    if dr>0:b[-dr:]=False
    elif dr<0:b[:-dr]=False
    if dc>0:b[:,-dc:]=False
    elif dc<0:b[:,:-dc]=False
    return b

def source_spectral():
    spec=G7/'C11_Spectral2017_Final10m.npz'
    valid_pin=read(G7/'G7_RESTRICTED_OUTPUT_MANIFEST.json')['artifacts'][spec.name]['sha256']
    check(sha(spec)==valid_pin,'G7 spectrum')
    with np.load(spec,allow_pickle=False) as a:
        centers=a['valid'].all(0)&np.isfinite(a['values']).all(0)
    q=er(centers,4)
    return np.logical_and.reduce([shift(q,r,c) for r,c in [(0,0),(-9,0),(9,0),(0,-9),(0,9)]])

def main():
    base=archive()
    expected={p[1].strip():p[0] for l in (base/'SHA256SUMS.txt').read_text().splitlines() if len(p:=l.split(maxsplit=1))==2}
    members=['06_Shared_Inputs/C11_Fujisawa_DEM5A_Buffer1000m.tif','02_Terrain/C11_Terrain_Physical13_Final10m.tif','02_Terrain/scripts/C11_Terrain_T1b.py','02_Terrain/scripts/C11_T4b_build.py','02_Terrain/scripts/C11_DEM_build.py']
    pins={n:sha(base/n) for n in members}
    check(all(pins[n]==expected[n] for n in members),'C11 master SHA')
    with rasterio.open(base/members[0]) as f:
        dem=f.read(1,masked=True).astype(float).filled(np.nan)
        dt=f.transform
        check(f.crs.to_epsg()==32654 and f.nodata==-9999 and dem.shape==(1203,1261),'DEM source schema')
    with rasterio.open(base/members[1]) as f:
        src=f.read(masked=True).filled(np.nan)
        tr=f.transform
        check(f.crs.to_epsg()==32654 and f.nodata==-9999 and list(f.descriptions)==BANDS,'Physical13 source schema')
    p28=read(G28/'safe/G28_PREPARED_MANIFEST.json')
    prep=G28/'restricted/PREPARED.npz'
    check(sha(prep)==p28['prepared_sha256'],'G28 prepared SHA')
    with np.load(prep,allow_pickle=False) as d:
        roi=d['roi']; strict=d['eligible']
        check(np.array_equal(tr.to_gdal(),d['grid_transform']),'G28 grid transform')
    h,w=roi.shape
    expanded=tr*Affine.translation(-PAD,-PAD)
    nh,nw=h+2*PAD,w+2*PAD
    full,geom,obs=enlarged(dem,dt,expanded,nh,nw)
    crop=(slice(PAD,PAD+h),slice(PAD,PAD+w))
    raw=full[(slice(None),*crop)]
    # C11 physical archive footprint is the union of saved finite bands.
    c11=np.isfinite(src).any(0)
    rows=[]
    for i,b in enumerate(BANDS):
        ok=np.isfinite(src[i])&c11
        d=abs(raw[i][ok]-src[i][ok])
        mismatches=int(np.count_nonzero((np.isfinite(raw[i])!=np.isfinite(src[i]))&c11))
        rows.append(dict(band=b,n=int(ok.sum()),mask_mismatches=mismatches,exact=int((d==0).sum()),max_abs=float(d.max()),rmse=float(np.sqrt(np.mean(d.astype(float)**2)))))
        check(mismatches==0 and np.allclose(raw[i][ok],src[i][ok],atol=2e-6,rtol=1e-6),'C11 parity: '+b)
    savecsv('PHYSICAL13_PARITY.csv',rows)
    # Keep the whole registered C11 footprint, including every band's invalid mask.
    # Reconstruct outside it only. Preserve existing nominal ROI unsupported mask.
    preserve=c11|roi
    raw[:,preserve]=src[:,preserve]
    tr_valid=np.isfinite(full).all(0)&geom
    physical=er(tr_valid,56)[crop]&roi
    all_obs=er(obs&tr_valid,56)[crop]&roi
    geocov=er(geom,56)[crop]&roi
    s2=source_spectral()
    initial=physical&s2&~strict
    check((strict&physical).sum()==strict.sum(),'G28 strict support lost')
    actual_file=P/'PHYSICAL13_EXPANDED.tif'
    profile=dict(driver='GTiff',height=nh,width=nw,count=13,dtype='float32',crs='EPSG:32654',transform=expanded,nodata=-9999,compress='deflate',predictor=3,tiled=True)
    with rasterio.open(actual_file,'w',**profile) as dst:
        dst.write(np.where(np.isfinite(full)&geom[None],full,-9999).astype(np.float32))
        dst.descriptions=tuple(BANDS)
        dst.write_mask(tr_valid.astype(np.uint8)*255)
    np.savez_compressed(P/'SOURCE_SUPPORT.npz',nominal=roi,strict=strict,geometric=geocov,terrain_supported=physical,terrain_fully_observed=all_obs,
                        spectral=s2,prospects=initial,geom_expanded=geom,observed_expanded=obs,valid_expanded=tr_valid)
    write(S/'TERRAIN_RESULT.json',dict(status='T4B_PARITY_PASS_HALO_GENERATED',nominal=int(roi.sum()),g28_reused=int(strict.sum()),
         dem_observed_pixels=int(np.isfinite(dem).sum()),nominal_complete_kernel_extent=int(geocov.sum()),
         nominal_all_terrain_halo_valid=int(physical.sum()),nominal_all_500m_dem_observed=int(all_obs.sum()),
         nominal_s2_compatible=int((roi&s2).sum()),pre_object_additional=int(initial.sum()),
         outside_original_footprint_13_valid=int(tr_valid.sum()-tr_valid[crop][preserve].sum()),
         physical13_sha256=sha(actual_file),support_sha256=sha(P/'SOURCE_SUPPORT.npz'),source_sha256=pins,
         scope='Legacy C11 inputs recovered from existing Drive archive, no external acquisition.'))
    print('G30 terrain',int(geocov.sum()),int(physical.sum()),int(initial.sum()),flush=True)

if __name__=='__main__':
    main()
