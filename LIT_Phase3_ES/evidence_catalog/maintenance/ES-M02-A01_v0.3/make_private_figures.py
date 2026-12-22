import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,json
from osgeo import gdal
from pathlib import Path
p=Path('private_v03');root=p/'color_vector'
def read(name):return gdal.Open(str(root/name)).ReadAsArray()>0
# Retain pixel-derived map at readable whole-mosaic scale; no annotation text.
b=read('blue_mask_PRIVATE.tif');r=read('red_mask_PRIVATE.tif');sb=read('blue_skeleton_PRIVATE.tif');sr=read('red_skeleton_PRIVATE.tif')
from scipy import ndimage
def panel(a,b):
 h,w=a.shape;arr=np.full((h,w,3),255,dtype='uint8');arr[a]=[34,81,182];arr[b]=[200,47,61];return arr
# Max aggregation when rasterizing pixels to display overview (does not alter stored data).
def down(a,f=4):
 h,w=a.shape;a=np.pad(a,((0,(-h)%f),(0,(-w)%f)))
 return a.reshape(a.shape[0]//f,f,a.shape[1]//f,f).any((1,3))
fig,ax=plt.subplots(1,2,figsize=(10,6),constrained_layout=True)
for a,bb,rr,title in zip(ax,[b,sb],[r,sr],['Color candidates','Skeleton + prior OCR positions']):
 a.imshow(panel(down(bb),down(rr)));a.set_title(title);a.axis('off')
data=json.loads((p/'ocr_link/relative_ocr_candidate_links_PRIVATE.json').read_text())
for kind,col in [('ebina','#ad7300'),('named','#1a7767')]:
 points=np.array([x['mosaic_pixel_center'] for x in data[kind]['ocr_candidates']])/4
 ax[1].scatter(points[:,0],points[:,1],s=7,facecolors='none',edgecolors=col,linewidths=.5,label=kind)
ax[1].legend(loc='lower right',fontsize=8);fig.suptitle('PRIVATE: image-relative new candidate lines; OCR locations not road IDs')
fig.savefig(p/'figures/candidates_and_ocr_PRIVATE.png',dpi=160);plt.close(fig)
q=np.load(p/'alignment/reference_samples_PRIVATE.npz');x=q['cols'];y=q['rows'];sel=~q['train']
fig,ax=plt.subplots(1,2,figsize=(10,6),constrained_layout=True)
for a,k,ttl in zip(ax,['zero','fit'],['Holdout: original position','Holdout: trained shift']):
 sc=a.scatter(x[sel],y[sel],c=np.minimum(q[k][sel],30),s=3,cmap='magma',vmin=0,vmax=30);a.set_aspect('equal');a.invert_yaxis();a.axis('off');a.set_title(ttl)
fig.colorbar(sc,ax=ax,shrink=.6,label='Distance to candidate skeleton (m), clipped 30')
fig.suptitle('PRIVATE: spatial block holdout residuals; no global shift adopted')
fig.savefig(p/'figures/alignment_holdout_PRIVATE.png',dpi=160);plt.close(fig)
