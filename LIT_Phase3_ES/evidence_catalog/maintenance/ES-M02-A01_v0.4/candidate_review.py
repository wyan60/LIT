import json,sys,random,math,csv,collections
from pathlib import Path
import numpy as np
from osgeo import gdal,ogr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
gdal.UseExceptions();ogr.UseExceptions()
c=json.loads(Path(sys.argv[1]).read_text());o=Path(c['private_out']);o.mkdir(exist_ok=False,parents=True)
m=gdal.Open(c['mosaic']);gt=m.GetGeoTransform();inv=gdal.InvGeoTransform(gt);d=ogr.Open(c['vectors']);l=d.GetLayer(0);assert l.GetSpatialRef().IsSame(m.GetSpatialRef())
ocr=json.loads(Path(c['ocr_links']).read_text());candidate_ids=collections.Counter(x['id'] for k in ocr for r in ocr[k]['ocr_candidates'] for x in r['nearest_candidates'][:1])
rows=collections.defaultdict(list)
for f in l:
 g=f.GetGeometryRef();L=f['length_m'];color=f['color'];band='02_10' if L<10 else ('10_30' if L<30 else '30_plus')
 coords=np.array(g.GetPoints())[:,:2];px=np.array([gdal.ApplyGeoTransform(inv,*pt) for pt in coords])-.5
 chord=np.linalg.norm(coords[-1]-coords[0]);r={'candidate_id':f['candidate_id'],'color':color,'length_m':L,'band':band,'chord_ratio':float(chord/L),'vertex_count':int(len(px)),'nearest_ocr_count':int(candidate_ids[f['candidate_id']]),'coordinates_px':px.tolist()}
 rows[color,band].append(r)
rng=random.Random(c['seed']);selected=[];population=[]
for k in sorted(rows):
 group=sorted(rows[k],key=lambda x:x['candidate_id']);z=rng.sample(group,min(c['per_stratum'],len(group)))
 population.append({'color':k[0],'band':k[1],'n':len(group),'sample_n':len(z),'median_length_m':float(np.median([x['length_m'] for x in group]))})
 selected.extend(z)
# Can't sample labels using raw values; candidate ID/coordinates only private.
for i,row in enumerate(selected,1):row['review_id']=i;row['review_fold']='descriptive_only'
(o/'sample_selection_PRIVATE.json').write_text(json.dumps(selected,indent=2)+'\n')
# Pair of panels: original imagery and exact candidate highlight; labeled review IDs only.
for start in range(0,len(selected),6):
 fig,ax=plt.subplots(2,6,figsize=(16.2,5.7),constrained_layout=True)
 for j,z in enumerate(selected[start:start+6]):
  px=np.array(z['coordinates_px']);x,y=np.median(px,axis=0);rx=max(c['crop_half_width_px'],int(np.ptp(px[:,0])/2)+12);ry=max(c['crop_half_width_px'],int(np.ptp(px[:,1])/2)+12)
  x0=max(0,math.floor(x-rx));y0=max(0,math.floor(y-ry));x1=min(m.RasterXSize,math.ceil(x+rx));y1=min(m.RasterYSize,math.ceil(y+ry))
  im=np.moveaxis(m.ReadAsArray(x0,y0,x1-x0,y1-y0),0,-1)
  for a in (ax[0,j],ax[1,j]):a.imshow(im);a.axis('off')
  ax[0,j].set_title(f"{z['review_id']:02d} | {z['color']} {z['band']}")
  ax[1,j].plot(px[:,0]-x0,px[:,1]-y0,color='#e700b9',linewidth=2.2)
  ax[1,j].scatter([px[0,0]-x0,px[-1,0]-x0],[px[0,1]-y0,px[-1,1]-y0],s=9,c='#ffbf00')
 fig.suptitle('PRIVATE / original crop (top), targeted candidate (bottom) — visual classification only')
 fig.savefig(o/f'review_sheet_{start//6+1:02d}_PRIVATE.png',dpi=150);plt.close(fig)
summary={'version':c['version'],'population_total':sum(x['n'] for x in population),'strata':population,'selected_count':len(selected),'note':c['note'],'new_price_cells':0}
Path(c['public_out'],'candidate_review_design.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
