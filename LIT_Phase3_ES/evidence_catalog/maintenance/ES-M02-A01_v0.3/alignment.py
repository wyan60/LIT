from pathlib import Path
import json,sys,hashlib,math,csv
import numpy as np
from scipy import ndimage as ndi
from osgeo import gdal,ogr
gdal.UseExceptions()
def dig(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for q in iter(lambda:f.read(2**20),b''):h.update(q)
 return {'name':Path(p).name,'sha256':h.hexdigest(),'bytes':Path(p).stat().st_size}
def main():
 c=json.loads(Path(sys.argv[1]).read_text());out=Path(c['private_out']);out.mkdir(parents=True,exist_ok=False)
 m=gdal.Open(c['mosaic']);gt=m.GetGeoTransform();sr=m.GetSpatialRef();shape=(m.RasterYSize,m.RasterXSize)
 ds=ogr.Open(c['official']);ly=ds.GetLayer(0);assert ly.GetSpatialRef().IsSame(sr)
 ref=gdal.GetDriverByName('MEM').Create('',shape[1],shape[0],1,gdal.GDT_Byte);ref.SetGeoTransform(gt);ref.SetProjection(m.GetProjection());assert gdal.RasterizeLayer(ref,[1],ly,burn_values=[1])==0
 official=ref.ReadAsArray()>0
 def read(k):
  d=gdal.Open(c[k]);assert np.allclose(d.GetGeoTransform(),gt,rtol=0,atol=1e-10) and d.GetSpatialRef().IsSame(sr);return d.ReadAsArray()>0
 support=read('support');blue=read('blue');red=read('red')
 px=(math.hypot(gt[1],gt[4])+math.hypot(gt[2],gt[5]))/2
 rad=math.floor(c['search_radius_m']/px)
 # Search a square [-rad,rad] in row/column; margin covers diagonal as well.
 buf=math.ceil((math.sqrt(2)*rad*px+c['support_buffer_extra_m'])/px)
 padded=np.pad(support,1,constant_values=False);safe=(ndi.distance_transform_edt(padded)[1:-1,1:-1]>buf)
 elig=official&safe
 rr,cc=np.where(elig);rr=rr[::c['sample_stride']];cc=cc[::c['sample_stride']]
 block=c['spatial_block_px'];train=((rr//block+cc//block)%2)==0
 assert train.sum()>=100 and (~train).sum()>=100, 'insufficient independent block samples'
 D=ndi.distance_transform_edt(~(blue|red)).astype(np.float32)*px
 # Pixel distance approximation only (nearly equal affine axis lengths).
 r0,c0=rr[train],cc[train];r1,c1=rr[~train],cc[~train]
 def dist(r,c,dy,dx):return D[r+dy,c+dx]
 def loss(d):return float(np.minimum(d,cfg['cap_loss_m']).mean())
 cfg=c
 def score(dy,dx):return loss(dist(r0,c0,dy,dx))
 grid=sorted(set(range(-rad,rad+1,c['coarse_step_px']))|{0,rad,-rad});coarse=[(score(dy,dx),dy,dx) for dy in grid for dx in grid]
 best0=min(coarse,key=lambda x:(x[0],x[1]**2+x[2]**2,x[1],x[2]))
 rad2=c['fine_search_radius_px']; fine=[(score(dy,dx),dy,dx) for dy in range(max(-rad,best0[1]-rad2),min(rad,best0[1]+rad2)+1) for dx in range(max(-rad,best0[2]-rad2),min(rad,best0[2]+rad2)+1)]
 best=min([best0,*fine],key=lambda x:(x[0],x[1]**2+x[2]**2,x[1],x[2]))
 def stats(d):
  return {'n':int(len(d)),'median_m':float(np.median(d)),'p90_m':float(np.quantile(d,.9)),'p95_m':float(np.quantile(d,.95)),'mean_capped_m':loss(d),'within_bands':{str(b):int((d<=b).sum()) for b in c['distance_bands_m']}}
 def st(r,co):return {'zero':stats(dist(r,co,0,0)),'trained_shift':stats(dist(r,co,best[1],best[2]))}
 # Candidate pixels referenced by shifted official positions: to align candidate image shift the inverse. Do not apply.
 off_x=best[2]*gt[1]+best[1]*gt[2];off_y=best[2]*gt[4]+best[1]*gt[5]
 result={'version':c['version'],'inputs':[dig(c[k]) for k in ('mosaic','support','official','blue','red')],'official_raster_pixels':int(official.sum()),'official_supported_pixels':int((official&support).sum()),'official_safe_reference_pixels':int(elig.sum()),'sample_count':int(len(rr)),'train_blocks':int(len(set(zip(rr[train]//block,cc[train]//block)))),'holdout_blocks':int(len(set(zip(rr[~train]//block,cc[~train]//block)))),'coarse_scenarios':len(coarse),'fine_scenarios':len(fine),'pixel_m':px,'search_radius_pixels':rad,'fit_shift_row_col_pixels':[best[1],best[2]],'fit_candidate_displacement_east_north_m':[off_x,off_y],'fit_at_search_edge':abs(best[1])==rad or abs(best[2])==rad,'training':st(r0,c0),'holdout':st(r1,c1),'notes':'Fujisawa reference road raster compared to candidate skeleton, official-source spatial block holdout (not separate GCP truth, previous two-image pilot used same source). Different roads can pass near one another. Search square and distance cap diagnostic only; no shift applied.'}
 # Keep location samples and scores private.
 np.savez_compressed(out/'reference_samples_PRIVATE.npz',rows=rr,cols=cc,train=train,zero=dist(rr,cc,0,0),fit=dist(rr,cc,best[1],best[2]))
 with open(out/'alignment_scenarios_PRIVATE.csv','w') as f:
  w=csv.writer(f);w.writerow(['train_capped_mean_m','dy_px','dx_px']);w.writerows(coarse+fine)
 Path(c['public_out'],'alignment_summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2),flush=True)
if __name__=='__main__':main()
