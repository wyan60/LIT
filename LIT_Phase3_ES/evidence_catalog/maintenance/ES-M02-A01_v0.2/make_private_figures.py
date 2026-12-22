from osgeo import gdal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
p=Path('private_v02')
d=gdal.Open(str(p/'modern_grid/diagnostic_10m_v021.tif'));g=gdal.Open(str(p/'modern_sensitivity/road_choice_margins_10m.tif'))
status=d.GetRasterBand(5).ReadAsArray();inside=status==1
fig,axes=plt.subplots(1,3,figsize=(12,5),constrained_layout=True)
for ax,ds,band,title,cmap in zip(axes,[d,d,g],[1,2,4],['ROSEN_K raw (unit unapproved)','Nearest official line (m)','Margin to distinct raw (m)'],['viridis','magma','cividis']):
 a=ds.GetRasterBand(band).ReadAsArray().astype(float);a[~inside|(a==-9999)]=np.nan
 vmin,vmax=np.nanpercentile(a,[0,95]);im=ax.imshow(a,cmap=cmap,vmin=vmin,vmax=vmax);ax.set_title(title,fontsize=10);ax.axis('off');fig.colorbar(im,ax=ax,shrink=.65,extend='max')
fig.suptitle('PRIVATE / Fujisawa 10 m diagnostic, N03 2026 — NOT a production price layer',fontsize=13)
fig.savefig(p/'report_figures/diagnostic_maps_PRIVATE.png',dpi=150)
