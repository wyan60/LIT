"""Measure observed DEM gaps and compare separately archived GSI DEM5A editions."""
from collections import Counter
from pathlib import Path
import re
import zipfile
import numpy as np
import rasterio
from rasterio.transform import from_origin
from rasterio.warp import reproject, Resampling,transform_bounds
from scipy.ndimage import maximum_filter,distance_transform_edt
from xml.etree import ElementTree as etree
from reconstruct import S,P,G28,archive,sha,write,read

NS={'g':'http://www.opengis.net/gml/3.2','f':'http://fgd.gsi.go.jp/spec/2008/FGD_GMLSchema'}

def read_tile(blob):
    root=etree.fromstring(blob)
    lo=list(map(float,root.findtext('.//g:lowerCorner',namespaces=NS).split()))
    hi=list(map(float,root.findtext('.//g:upperCorner',namespaces=NS).split()))
    start=list(map(int,root.findtext('.//g:startPoint',namespaces=NS).split()))
    h=list(map(int,root.findtext('.//g:high',namespaces=NS).split()))
    if h!=[224,149] or root.find('.//g:sequenceRule',NS).get('order')!='+x-y':
        raise ValueError('GML schema')
    values=[]
    for line in root.findtext('.//g:tupleList',namespaces=NS).strip().splitlines():
        code,v=line.split(',')
        val=float(v)
        values.append(val if code!='データなし' and val>-9999 else np.nan)
    out=np.full(33750,np.nan,np.float32)
    off=start[1]*225+start[0]
    out[off:off+len(values)]=values
    return (lo,hi,out.reshape(150,225))

def target():
    src=archive()/'06_Shared_Inputs/C11_Fujisawa_DEM5A_Buffer1000m.tif'
    old=np.load(G28/'restricted/PREPARED.npz',allow_pickle=False)
    a=old['roi']
    h,w=a.shape
    tf=old['grid_transform']
    pad=213
    x0,y0=tf[0]-pad*5,tf[3]+pad*5
    tf=from_origin(x0,y0,5,5)
    d=np.pad(np.repeat(np.repeat(a,2,axis=0),2,axis=1),pad)
    required=distance_transform_edt(~maximum_filter(d,size=225,mode='constant',cval=0))<=100
    with rasterio.open(src) as f:
        z=np.full(d.shape,np.nan,np.float32)
        c,r=(~tf)*(f.transform.c,f.transform.f)
        c,r=round(c),round(r)
        z[r:r+f.height,c:c+f.width]=f.read(1,masked=True).filled(np.nan)
        covered=np.zeros_like(d)
        covered[r:r+f.height,c:c+f.width]=True
    bounds=rasterio.transform.array_bounds(*d.shape,tf)
    return required,z,covered,tf,transform_bounds('EPSG:32654','EPSG:6668',*bounds)

def main():
    required,old,extent,tf,geo=target()
    base=next(Path.home().glob('Library/CloudStorage/GoogleDrive-*/*/00_MyGeoDB/GeoShutoken/TokyoDEM/PackDLMapA'))
    extracted=[]
    date=Counter()
    pins={}
    for code in ('03','13'):
        path=base/f'FG-GML-5339-{code}-DEM5A.zip'
        pins[code]=sha(path)
        with zipfile.ZipFile(path) as z:
            for m in z.namelist():
                if not m.endswith('.xml') or 'DEM5A' not in m:continue
                parts=Path(m).name.split('-')
                mesh=parts[2]+parts[3]
                index=parts[4]
                lat=int(mesh[:2])/1.5+int(mesh[4])/12+int(index[0])/120
                lon=int(mesh[2:4])+100+int(mesh[5])/8+int(index[1])/80
                if lon+1/80<geo[0] or lon>geo[2] or lat+1/120<geo[1] or lat>geo[3]:continue
                date[parts[-1][:8]]+=1
                extracted.append((mesh+index,*read_tile(z.read(m))))
    pts=[(k,lo,hi) for k,lo,hi,_ in extracted]
    ymin=min(x[1][0] for x in pts);ymax=max(x[2][0] for x in pts)
    xmin=min(x[1][1] for x in pts);xmax=max(x[2][1] for x in pts)
    dy=1/18000;dx=1/18000
    a=np.full((round((ymax-ymin)/dy),round((xmax-xmin)/dx)),np.nan,np.float32)
    for k,lo,hi,data in extracted:
        i,j=round((ymax-hi[0])/dy),round((lo[1]-xmin)/dx)
        a[i:i+150,j:j+225]=data
    alt=np.full_like(old,np.nan)
    reproject(a,alt,src_transform=from_origin(xmin,ymax,dx,dy),src_crs='EPSG:6668',src_nodata=np.nan,dst_transform=tf,dst_crs='EPSG:32654',dst_nodata=np.nan,resampling=Resampling.bilinear)
    observed=np.isfinite(old)
    withalt=np.isfinite(alt)
    overlap=required&observed&withalt
    dif=alt[overlap].astype(float)-old[overlap]
    props=dict(state='HOLD_NONMATCHING_ALTERNATE_DEM',source_archives_sha256=pins,selected_gml_members=len(extracted),member_filename_dates=dict(date),
        required_dem_pixels=int(required.sum()),required_outside_extent=int((required&~extent).sum()),required_inside_extent_invalid=int((required&extent&~observed).sum()),
        paired_overlap=int(overlap.sum()),paired_equal=int((dif==0).sum()),median_difference_m=float(np.median(dif)),
        rmse_difference_m=float(np.sqrt(np.mean(dif*dif))),max_abs_difference_m=float(abs(dif).max()),
        old_void_with_candidate=int((required&extent&~observed&withalt).sum()),
        outside_extent_with_candidate=int((required&~extent&withalt).sum()),admitted_new_dem_pixels=0,
        decision='Archive is an older candidate; overlap comparison and provenance do not establish the same observed surface. Candidate values never enter model inputs.')
    np.savez_compressed(P/'DEM_SOURCE_GAPS.npz',required=required,archive_extent=extent,archive_valid=observed,alternate_valid=withalt,transform=tf.to_gdal(),mesh_ids=np.array([k for k,*_ in extracted]))
    write(S/'DEM_SOURCE_GAP_QA.json',props)
    print('G30 DEM gap',props['required_outside_extent'],props['required_inside_extent_invalid'],props['paired_overlap'],props['rmse_difference_m'],flush=True)

if __name__=='__main__':
    main()
