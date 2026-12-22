import json,sys,hashlib
from collections import defaultdict
from pathlib import Path
import numpy as np
from osgeo import ogr,osr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.collections import PatchCollection
c=json.load(open(sys.argv[1]));priv=Path(c['private_out']);pub=Path(c['public_out'])
r=json.load(open(priv/'matched_footprints_manifest_PRIVATE.json'))
grid=json.load(open(c['grid']));old=json.load(open('private_v02/image_reconcile/geojson/image_footprints_41.geojson'));cov=json.load(open(priv/'matched_coverage_PRIVATE.json'))
sr=osr.SpatialReference();sr.ImportFromEPSG(4326);sr.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);ut=osr.SpatialReference();ut.ImportFromEPSG(32654);ut.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);trans=osr.CoordinateTransformation(sr,ut)
def geo(f):
 g=ogr.CreateGeometryFromJson(json.dumps(f['geometry']));g.Transform(trans);return g
gg=[geo(f) for f in grid['features']]
bysha=defaultdict(list)
for x in r:bysha[x['sha256']].append(x['name'])
for x in r:
 p=ogr.CreateGeometryFromJson(json.dumps(x['candidate_footprint_geojson_utm']))
 overlap=[]
 for g,f in zip(gg,grid['features']):
  ix=g.Intersection(p).GetArea()
  if ix>1e-5:overlap.append({'grid_id':f['properties']['id'],'overlap_m2':ix,'grid_percent':ix/g.GetArea()*100})
 x['overlapping_candidate_grids']=sorted(overlap,key=lambda v:v['overlap_m2'],reverse=True)
 x['same_sha256_other_capture_names']=[i for i in bysha[x['sha256']] if i!=x['name']]
 x['decision']='diagnostic_mosaic_relative_only_no_absolute_adoption'
 assert x['relative_diagnostic_agreement'] is True
json.dump(r,open(priv/'capture_reconciliation_manifest_PRIVATE.json','w'),indent=2,ensure_ascii=False)
# Render private map geospatial figure, no source map pixels.
def rings(g):
 if g.GetGeometryName()=='POLYGON':
  yield np.array(g.GetGeometryRef(0).GetPoints())[:,:2]
 else:
  for i in range(g.GetGeometryCount()):yield from rings(g.GetGeometryRef(i))
def patches(gs):return [Polygon(v,closed=True) for g in gs for v in rings(g)]
fig,axs=plt.subplots(1,2,figsize=(12,9),sharex=True,sharey=True)
new=[ogr.CreateGeometryFromJson(json.dumps(x['candidate_footprint_geojson_utm'])) for x in r if x['source_type']=='archive_png']
retake=[ogr.CreateGeometryFromJson(json.dumps(x['candidate_footprint_geojson_utm'])) for x in r if x['source_type']=='grid_named_webp']
for ax,gs,title,col in [(axs[0],[geo(f) for f in old['features']],'Prior footprints (unvalidated)','#d95f02'),(axs[1],new,'Mosaic-relative diagnostic footprints','#1b9e77')]:
 ax.add_collection(PatchCollection(patches(gg),facecolor='whitesmoke',edgecolor='#627181',linewidth=.8))
 ax.add_collection(PatchCollection(patches(gs),facecolor=col,edgecolor=col,alpha=.15,linewidth=.8))
 if ax is axs[1]:ax.add_collection(PatchCollection(patches(retake),facecolor='none',edgecolor='#4338ca',linewidth=1.1,linestyle='--'))
 ax.autoscale();ax.set_aspect('equal');ax.set_title(title);ax.set_xlabel('UTM easting (m)');ax.grid(False)
axs[0].set_ylabel('UTM northing (m)');fig.suptitle('PRIVATE — diagnostic footprint reconciliation; not independent ground truth',fontweight='bold');fig.tight_layout();fig.savefig(priv/'coverage_geometry_PRIVATE.png',dpi=150);plt.close(fig)
# Public aggregate figure.
s=json.load(open(pub/'matched_coverage_summary.json'));v=json.load(open(pub/'reconcile_summary.json'))
fig,axs=plt.subplots(1,2,figsize=(11,4.4));a=axs[0]
keys=['coverage_potential_old','coverage_potential_matched_png','coverage_potential_matched_png_plus_9_named'];labels=['Old footprints','Matched PNG','PNG + named'];bars=a.bar(labels,[s[k]['area_weighted_coverage_percent'] for k in keys],color=['#d95f02','#1b9e77','#1b9e77']);a.set_ylim(0,115);a.set_ylabel('Potential geometric coverage (%)');a.set_title('Grid-rectangle overlap');a.bar_label(bars,fmt='%.1f%%',padding=3);a.tick_params(axis='x',labelrotation=10)
a=axs[1];bins=np.arange(0.65,1.02,0.05);x=[q['primary_ncc'] for q in r if q['source_type']=='archive_png'];y=[q['primary_ncc'] for q in r if q['source_type']=='grid_named_webp'];a.hist([x,y],bins=bins,color=['#477f9c','#edb360'],label=['41 PNG','9 named'],stacked=True);a.set_xlabel('Primary patch NCC');a.set_ylabel('Image count');a.set_title('Relative match to existing mosaic');a.legend(frameon=False);a.spines[['top','right']].set_visible(False)
fig.text(.5,.01,'Diagnostic potential only; no absolute georeference or OCR validity is accepted.',ha='center',fontweight='bold',color='#5b5b5b');fig.tight_layout(rect=[0,.05,1,1]);fig.savefig(pub/'image_reconcile_aggregate.svg');plt.close(fig)
print('private manifest rows',len(r),'PNG duplicate groups',sum(len(v)>1 for v in bysha.values()),'grid-named candidate ID matches',sum(x['filename_grid_id']==x['nearest_grid_id_diagnostic'] for x in r if x['source_type']=='grid_named_webp'))
