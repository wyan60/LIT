import json,sys,math
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from osgeo import gdal
gdal.UseExceptions()
c=json.loads(Path(sys.argv[1]).read_text());o=Path(c['private_out']);o.mkdir(exist_ok=False,parents=True)
m=gdal.Open(c['mosaic']);gt=m.GetGeoTransform();px=math.hypot(gt[1],gt[4]);py=math.hypot(gt[2],gt[5])
def read(k):
 d=gdal.Open(c[k]);assert np.allclose(d.GetGeoTransform(),gt,rtol=0,atol=1e-9);return d.ReadAsArray()>0
loc=json.loads(Path(c['local_results']).read_text());z=[a for a in loc if a['tile_id'] in c['selected_tiles']]
# Candidate -> reference displacement; reverse shift for sampling candidate distances.
dx=int(round(np.median([a['dx_pixel_axis_m'] for a in z])/px));dy=int(round(np.median([a['dy_pixel_axis_m'] for a in z])/py))
s=np.load(c['samples']);r,co=s['rows'],s['cols'];r2,co2=r-dy,co-dx
support=read('support');H,W=support.shape
eligible=np.ones(len(r),bool)
for t in json.loads(Path(c['review_tiles']).read_text()):
 for y,x in [(r,co),(r2,co2)]:
  x0,y0=t['offset_px'];eligible&=~((x>=x0)&(x<x0+t['width'])&(y>=y0)&(y<y0+t['height']))
# Conservative square margin around both points, using integral-image sums via uniform filter.
margin=int(math.ceil(c['distance_cap_m']/min(px,py)));n=2*margin+1
safe=ndi.minimum_filter(support,size=n,mode='constant',cval=0);del support
eligible&=(r2>=0)&(r2<H)&(co2>=0)&(co2<W);ids=np.flatnonzero(eligible);ids=ids[safe[r[ids],co[ids]] & safe[r2[ids],co2[ids]]];del safe
assert len(ids)>0
D=ndi.distance_transform_edt(~(read('blue')|read('red')),sampling=(py,px)).astype(np.float32)
a=D[r[ids],co[ids]];b=D[r2[ids],co2[ids]];del D
def stats(d):
 return {'n':len(d),'median_m':float(np.median(d)),'p90_m':float(np.quantile(d,.9)),'capped_mean_m':float(np.minimum(d,c['distance_cap_m']).mean()),'within_m':{str(i):int((d<=i).sum()) for i in c['bands_m']}}
res={'version':c['version'],'prior_reference_sample_count':len(r),'eligible_paired_untargeted_samples':len(ids),'excluded_samples':len(r)-len(ids),'shift_magnitude_m':math.hypot(dx*px,dy*py),'before':stats(a),'after':stats(b),'improved':int((b<a).sum()),'worse':int((b>a).sum()),'equal':int((b==a).sum()),'note':c['note']}
np.savez_compressed(o/'fixed_transfer_PRIVATE.npz',reference_sample_ids=ids,before_m=a,after_m=b,shift_candidate_to_reference_row_col_px=[dy,dx])
Path(c['public_out'],'fixed_transfer_summary.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
