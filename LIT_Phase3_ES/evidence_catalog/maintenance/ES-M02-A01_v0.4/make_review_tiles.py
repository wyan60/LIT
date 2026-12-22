import json,sys,hashlib
from pathlib import Path
import numpy as np
from osgeo import gdal,ogr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
gdal.UseExceptions()
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(cfg['private_out']);out.mkdir(exist_ok=True,parents=True)
m=gdal.Open(cfg['mosaic']);gt=m.GetGeoTransform();ref=ogr.Open(cfg['official']);layer=ref.GetLayer(0);assert layer.GetSpatialRef().IsSame(m.GetSpatialRef())
sup=gdal.Open(cfg['support']);prior=np.load(cfg['prior_samples']);tile=cfg['tile_pixels'];res=[]
for i,(row,col) in enumerate(cfg['review_tiles_row_col'],1):
 y=row*tile;x=col*tile;w=min(tile,m.RasterXSize-x);h=min(tile,m.RasterYSize-y)
 im=np.moveaxis(m.ReadAsArray(x,y,w,h),0,-1);support=sup.ReadAsArray(x,y,w,h)>0
 geo=gdal.ApplyGeoTransform(gt,x,y);tgt=(geo[0],gt[1],gt[2],geo[1],gt[4],gt[5])
 d=gdal.GetDriverByName('MEM').Create('',w,h,1,gdal.GDT_Byte);d.SetGeoTransform(tgt);d.SetProjection(m.GetProjection())
 assert gdal.RasterizeLayer(d,[1],layer,burn_values=[1])==0;lines=d.ReadAsArray()>0
 # Two versions with same coordinates. Overlay lines intentionally not thickened.
 fig,axs=plt.subplots(1,2,figsize=(12,6),constrained_layout=True)
 for a in axs:a.imshow(im,extent=(-.5,w-.5,h-.5,-.5));a.set_xticks(range(0,w,64));a.set_yticks(range(0,h,64));a.grid(alpha=.18,color='gray')
 axs[0].set_title(f'Tile {i:02d} | screenshot');yy,xx=np.where(lines)
 axs[1].scatter(xx,yy,s=1.1,c='#d900b7',alpha=.78,label='official road');axs[1].set_title('Same tile | official road overlay')
 fig.savefig(out/f'tile_{i:02d}_PRIVATE.png',dpi=140);plt.close(fig)
 np.savez_compressed(out/f'tile_{i:02d}_PRIVATE.npz',rgb=im,support=support,official=lines)
 res.append({'tile_id':i,'row_col':[row,col],'offset_px':[x,y],'width':w,'height':h,'supported_px':int(support.sum()),'official_line_px':int(lines.sum()),'prior_sample_count':int(((prior['rows']//tile==row)&(prior['cols']//tile==col)).sum())})
(out/'review_tiles_PRIVATE.json').write_text(json.dumps(res,indent=2)+'\n')
Path(cfg['public_out'],'review_tile_summary.json').write_text(json.dumps({'tile_count':len(res),'tile_pixels':tile,'prior_samples_in_selected_tiles':sum(r['prior_sample_count'] for r in res),'notes':cfg['notes']},indent=2)+'\n')
print('PASS',len(res),'targeted review tiles; prior sample count',sum(r['prior_sample_count'] for r in res))
