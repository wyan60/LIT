import json,sys,math
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt
from scipy.signal import fftconvolve
from osgeo import gdal,ogr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
gdal.UseExceptions()
c=json.loads(Path(sys.argv[1]).read_text());o=Path(c['private_out']);o.mkdir(exist_ok=False,parents=True)
m=gdal.Open(c['mosaic']);gt=m.GetGeoTransform();ref=ogr.Open(c['official']);l=ref.GetLayer(0);assert l.GetSpatialRef().IsSame(m.GetSpatialRef())
b=gdal.Open(c['blue']);r=gdal.Open(c['red']);k=c['downsample'];px=math.hypot(gt[1],gt[4])*k;py=math.hypot(gt[2],gt[5])*k;assert abs(gt[1]*gt[2]+gt[4]*gt[5])/(px*py/k**2)<0.0002
xp=math.floor(c['search_radius_m']/px);yp=math.floor(c['search_radius_m']/py);result=[];pub=[]
for t in json.loads(Path(c['tiles']).read_text()):
 i=t['tile_id'];x,y=t['offset_px'];w,h=t['width'],t['height'];raw=np.load(Path(c['review_dir'],f'tile_{i:02d}_PRIVATE.npz'))
 mask=((b.ReadAsArray(x,y,w,h)>0)|(r.ReadAsArray(x,y,w,h)>0))&raw['support']
 hh,ww=math.ceil(h/k),math.ceil(w/k);mask=np.pad(mask,((0,hh*k-h),(0,ww*k-w))).reshape(hh,k,ww,k).any(axis=(1,3))
 rr,cc=np.indices(mask.shape);block=c['split_block_native_px']//k;tr=mask&((rr//block+cc//block)%2==0);ho=mask&~tr
 assert tr.sum()>20 and ho.sum()>20
 geo=gdal.ApplyGeoTransform(gt,x-xp*k,y-yp*k);q=gdal.GetDriverByName('MEM').Create('',ww+2*xp,hh+2*yp,1,gdal.GDT_Byte);q.SetGeoTransform((geo[0],gt[1]*k,gt[2]*k,geo[1],gt[4]*k,gt[5]*k));q.SetProjection(m.GetProjection());assert gdal.RasterizeLayer(q,[1],l,burn_values=[1])==0
 lines=q.ReadAsArray()>0;assert lines.any()
 dist=distance_transform_edt(~lines,sampling=(py,px));score=np.exp(-.5*(dist/c['score_sigma_m'])**2)
 def surface(a):return np.clip(fftconvolve(score,a.astype(float)[::-1,::-1],mode='valid')/a.sum(),0,1)
 train,hold=surface(tr),surface(ho);iy,ix=np.unravel_index(np.argmax(train),train.shape);hy,hx=np.unravel_index(np.argmax(hold),hold.shape)
 yy,xx=np.ogrid[:train.shape[0],:train.shape[1]];outside=((yy-iy)*py)**2+((xx-ix)*px)**2>=c['runner_exclusion_m']**2
 dx,dy=(ix-xp)*px,(iy-yp)*py
 a={'tile_id':i,'dx_pixel_axis_m':dx,'dy_pixel_axis_m':dy,'shift_magnitude_m':math.hypot(dx,dy),'train_n':int(tr.sum()),'holdout_n':int(ho.sum()),'baseline_train':float(train[yp,xp]),'baseline_holdout':float(hold[yp,xp]),'fit_train':float(train[iy,ix]),'fit_holdout':float(hold[iy,ix]),'runner_up_gap':float(train[iy,ix]-train[outside].max()),'holdout_best_distance_m':math.hypot((hx-ix)*px,(hy-iy)*py),'holdout_best_score':float(hold[hy,hx]),'search_edge':bool(iy in (0,2*yp) or ix in (0,2*xp))};result.append(a);pub.append({k:v for k,v in a.items() if k not in ('dx_pixel_axis_m','dy_pixel_axis_m')})
 # Show the reference in source pixel frame after candidate-to-reference shift.
 fig,axs=plt.subplots(1,2,figsize=(11,5.5),constrained_layout=True)
 for ax in axs:ax.imshow(raw['rgb']);ax.set_xlim(-.5,w-.5);ax.set_ylim(h-.5,-.5);ax.axis('off')
 for ax,cy,cx,caption in [(axs[0],yp,xp,'Original placement'),(axs[1],iy,ix,'Best training translation (not accepted)')]:
  yy,xx=np.where(lines[cy:cy+hh,cx:cx+ww]);ax.scatter(xx*k+(k-1)/2,yy*k+(k-1)/2,s=2.5,c='#f000a5',alpha=.8);ax.set_title(caption)
 fig.suptitle(f'PRIVATE tile {i:02d} | holdout {a["baseline_holdout"]:.3f} → {a["fit_holdout"]:.3f}')
 fig.savefig(o/f'tile_{i:02d}_fit_PRIVATE.png',dpi=140);plt.close(fig)
 print('tile',i,'train',round(a['fit_train'],3),'holdout',round(a['fit_holdout'],3),'baseline holdout',round(a['baseline_holdout'],3),'holdout peak separation m',round(a['holdout_best_distance_m'],1),flush=True)
(o/'local_alignment_PRIVATE.json').write_text(json.dumps(result,indent=2)+'\n')
Path(c['public_out'],'broad_local_summary.json').write_text(json.dumps({'version':c['version'],'tile_count':len(result),'coarse_pixel_xy_m':[px,py],'actual_radius_xy_m':[xp*px,yp*py],'scores':pub,'adopted_corrections':0,'note':c['note']},indent=2)+'\n')
