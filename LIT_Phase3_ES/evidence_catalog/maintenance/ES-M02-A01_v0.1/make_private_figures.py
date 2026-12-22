import sys, pathlib
from osgeo import gdal
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
d=gdal.Open(sys.argv[1]);a=d.ReadAsArray();out=pathlib.Path(sys.argv[2])
fig,ax=plt.subplots(1,3,figsize=(15,5),layout='constrained')
for i,t,cmap in [(0,'ROSEN_K raw (unit unverified)','viridis'),(1,'Distance to official roads (m)','magma'),(2,'Distance to image candidates (m)','magma')]:
 m=np.ma.masked_where(a[i]==-9999,a[i]);vmax=np.percentile(m.compressed(),95);im=ax[i].imshow(m,cmap=cmap,vmax=vmax,interpolation='nearest');ax[i].set_title(t);ax[i].set_axis_off();fig.colorbar(im,ax=ax[i],shrink=.73,label='Display capped at P95')
fig.suptitle('PRIVATE | ES-M02-A01 diagnostic 10 m grid | not a validated price surface')
fig.savefig(out/'diagnostic_maps_PRIVATE.png',dpi=150);plt.close(fig)
