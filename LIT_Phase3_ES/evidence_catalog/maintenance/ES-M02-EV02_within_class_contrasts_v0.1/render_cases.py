#!/usr/bin/python3
import csv,json,hashlib,zipfile,pathlib,math,re
from collections import defaultdict,Counter
import numpy as np
from osgeo import gdal,ogr,osr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import Patch
from matplotlib.colors import ListedColormap,BoundaryNorm
D=pathlib.Path(__file__).resolve().parent;R=D.parent;P=D/'private';U=D/'public';F=P/'figures';F.mkdir(exist_ok=True)
H=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
manifest=json.loads((U/'INPUT_MANIFEST.json').read_text());checks=[]
for item in manifest['GIS_display_sources']:
 assert H(R/item['path'])==item['sha256'];checks.append('display SHA '+item['source'])
def readcsv(p):return list(csv.DictReader(p.open(encoding='utf-8-sig')))
pairs=[r for r in readcsv(P/'PAIR_SELECTION_PRIVATE.csv') if r['selection']!='NO_MATCH']
details=readcsv(P/'PAIR_CASES_PRIVATE.csv')
data={(r['pair_id'],r['side']):r for r in details}
pidfile=R/'private_eval_base_v01/candidate_polygon_ids_GH50_GH75_PRIVATE.tif'
classfile=R/'private_eval_base_v01/candidate_landscape16_GH50_GH75_PRIVATE.tif'
h27file=R/'private_pr_inputs/GeoAI Platform/C11_H27_LandUse_Reference10m(1).tif'
ds=[gdal.Open(str(f),gdal.GA_ReadOnly) for f in [pidfile,classfile,h27file]]
assert all(ds)
gt=ds[0].GetGeoTransform()
for a in ds:
 assert a.RasterXSize==ds[0].RasterXSize and a.RasterYSize==ds[0].RasterYSize and a.GetGeoTransform()==gt
 s=osr.SpatialReference();s.ImportFromWkt(a.GetProjection());s2=osr.SpatialReference();s2.ImportFromEPSG(32654);assert s.IsSame(s2)
checks.append('fixed grid alignment EPSG:32654')
pid,cls,land=[a.GetRasterBand(1).ReadAsArray() for a in ds]
legend={-9999:('欠測・範囲外','#e7e7e7')}
for line in (R/'ES-M02-A03_productivity_v0.1/inputs/H27_display_legend.md').read_text().splitlines():
 a=re.match(r'\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(#[0-9a-fA-F]{6})\s*\|',line)
 # restrict exact land-use code range; separate building codes not included
 if a and int(a.group(1))>=10000:legend[int(a.group(1))]=(a.group(2),a.group(3))
assert set(np.unique(land))<=set(legend),set(np.unique(land))-set(legend)
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
if pathlib.Path(font).exists():
 fm.fontManager.addfont(font);plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
plt.rcParams.update({'axes.unicode_minus':False,'font.size':10})
allcases={};links=defaultdict(list)
for row in details:
 i=int(row['unit_id']);links[i].append(row['pair_id']+':'+row['side']);allcases[i]=row
assert len(allcases)==32,'expected price contrast pairs re-use 4 cases'
out=[]
for i,r in allcases.items():
 mask=pid==i
 assert mask.sum()==int(float(r['cells'])) and np.all(cls[mask]==int(r['class_code']))
 values,counts=np.unique(land[mask],return_counts=True)
 for val,n in zip(values,counts):
  out.append(dict(pid=i,class_code=r['class_code'],landuse_code=int(val),label=legend[int(val)][0],cells=int(n),share_of_polygon_cells=n/int(mask.sum()),case_links=';'.join(links[i])))
checks.append('32 selected PID masks exact cell count and class code')
with (P/'CASE_H27_COMPOSITION_PRIVATE.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
with (P/'H27_MAP_LEGEND.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['code','label','color']);w.writerows((k,*v) for k,v in sorted(legend.items()))
# Original GPKG geometry read-only; verify full original member SHA from A02 archive.
src=R/'private_eval_base_v01/homogeneous_polygons_candidates_PRIVATE.gpkg'
archive_index=readcsv(R/'ES-M02_DM01_result_catalog_v2.0/private/ARTIFACT_INDEX_PRIVATE.csv')
a02=next(a for a in archive_index if a['stage']=='A02' and a['archive_name'].endswith('.zip'))
with zipfile.ZipFile(R/a02['local_prior_readback']) as z:
 member='GIS_and_report/homogeneous_polygons_candidates_PRIVATE.gpkg'
 srcsha=hashlib.sha256(z.read(member)).hexdigest()
 assert H(src)==srcsha
source=ogr.Open(str(src),0);layer=source.GetLayerByName('gh50');assert layer
output=P/'EV02_CASE_POLYGONS_PRIVATE.gpkg';assert not output.exists()
drv=ogr.GetDriverByName('GPKG');od=drv.CreateDataSource(str(output));ol=od.CreateLayer('ev02_cases_gh50',srs=layer.GetSpatialRef(),geom_type=ogr.wkbMultiPolygon)
for name,typ in [('pid',ogr.OFTInteger),('class_code',ogr.OFTInteger),('case_roles',ogr.OFTString),('area_m2',ogr.OFTReal),('price_raw',ogr.OFTReal),('price_source_share',ogr.OFTReal)]:
 ol.CreateField(ogr.FieldDefn(name,typ))
n=0;geometry_hash={}
for feat in layer:
 i=feat.GetField('pid')
 if i not in allcases:continue
 row=allcases[i];assert feat.GetField('class_code')==int(row['class_code'])
 geom=feat.GetGeometryRef();geometry_hash[i]=hashlib.sha256(bytes(geom.ExportToWkb())).hexdigest()
 new=ogr.Feature(ol.GetLayerDefn());new.SetGeometry(geom)
 for k,v in [('pid',i),('class_code',int(row['class_code'])),('case_roles',';'.join(links[i])),('area_m2',float(row['area_m2'])),('price_raw',float(row['price_raw_m2'])),('price_source_share',float(row['official_share']))]:new.SetField(k,v)
 assert ol.CreateFeature(new)==0;n+=1
ol=None;od=None;assert n==len(allcases)
od=ogr.Open(str(output));ol=od.GetLayer(0);assert ol.GetFeatureCount()==n
assert ol.GetSpatialRef().GetAuthorityCode(None)=='32654'
for feat in ol:
 assert hashlib.sha256(bytes(feat.GetGeometryRef().ExportToWkb())).hexdigest()==geometry_hash[feat.GetField('pid')]
od=None;checks.append('32 original A02 polygons exported, exact WKB geometry readback and EPSG:32654')
# H27 map crops on the exact grid; no new rasterization. Same extent size within matched pair.
def window(ids):
 rc=[np.where(pid==i) for i in ids]
 size=max(max(a.max()-a.min()+1,b.max()-b.min()+1) for a,b in rc)+12
 return size
def draw(ax,i,side,pr,size):
 mask=pid==i;rr,cc=np.where(mask);cr=int(round((rr.max()+rr.min())/2));cx=int(round((cc.max()+cc.min())/2));half=size//2
 y0=max(0,cr-half);x0=max(0,cx-half);y1=min(pid.shape[0],y0+size);x1=min(pid.shape[1],x0+size)
 y0=max(0,y1-size);x0=max(0,x1-size)
 crop=land[y0:y1,x0:x1];m=mask[y0:y1,x0:x1]
 col=sorted(np.unique(crop));cmap=ListedColormap([legend[int(k)][1] for k in col]);encoded=np.searchsorted(col,crop)
 ax.imshow(encoded,interpolation='nearest',cmap=cmap,vmin=-.5,vmax=len(col)-.5)
 ax.contour(m.astype(float),levels=[.5],colors=['white'],linewidths=3)
 ax.contour(m.astype(float),levels=[.5],colors=['#202020'],linewidths=1.25)
 r=data[(pr['pair_id'],side)]; val=float(r[pr['driver']]);driver=f'{val:,.0f} raw/m²' if pr['driver']=='price_raw_m2' else f'{100*val:.1f}%'
 vd=Counter(int(k) for k in land[mask]);dominant='・'.join(f'{legend[k][0]} {100*v/mask.sum():.0f}%' for k,v in vd.most_common(2))
 ax.set_title(f"{'高' if side=='high' else '低'}｜PID {i}　比較値 {driver}　{float(r['area_m2']):,.0f} m²\nH27: {dominant}",fontsize=10,loc='left')
 ax.set_xticks([]);ax.set_yticks([])
 ax.plot([1,6],[crop.shape[0]-2]*2,color='black',lw=2);ax.text(3.5,crop.shape[0]-3,'50m',ha='center',va='bottom',fontsize=8,bbox={'facecolor':'white','alpha':.8,'pad':1,'edgecolor':'none'})
 return set(int(k) for k in col)
labels={'forest_share':'森林面積率','industry_share':'工業対象面積率','field_legacy_share':'旧畑作対象面積率','paddy_share':'水田面積率','commerce_share':'商業対象面積率','GH_AB_share':'GH A/B面積率','price_raw_m2':'地価代理単価'}
for start in range(0,len(pairs),4):
 batch=pairs[start:start+4];fig,axes=plt.subplots(len(batch),2,figsize=(12,3.6*len(batch)+2.6),squeeze=False,layout='constrained')
 used=set()
 for ii,pr in enumerate(batch):
  ids=[int(float(pr[k])) for k in ['high_pid','low_pid']]; size=window(ids)
  for j,side in enumerate(['high','low']):
   ax=axes[ii,j];used|=draw(ax,ids[j],side,pr,size)
   # paired heading on left indicates shared class
   if j==0:ax.set_ylabel(f"{pr['pair_id']} {pr['class_label']}\n{labels[pr['driver']]}",fontsize=10)
 handles=[Patch(color=legend[k][1],label=f'{k} {legend[k][0]}') for k in sorted(used)]
 # Place legend below plots using a separate constrained-layout subfigure/figure legend.
 fig.suptitle('同一景観型の対照事例｜H27土地利用参照（輪郭：選択ポリゴン）\n同じ行は同一縮尺・診断的な高低事例、独立判読ではない',fontsize=14,fontweight='bold')
 fig.legend(handles=handles,loc='outside lower center',ncol=3,fontsize=8,frameon=False)
 name=f'cases_{start//4+1:02d}_PRIVATE.png';fig.savefig(F/name,dpi=145,bbox_inches='tight',facecolor='white');plt.close(fig)
checks.append('18 pair map panels same paired scale; original H27 legend and 50m scale')
# Original pixels and class context map display only.
fig,ax=plt.subplots(figsize=(8.5,8),layout='constrained')
classes=sorted(set(np.unique(cls))-{0,-9999})
colors=['#c0c0c0','#6f98ae','#a2b0d2','#a89172','#bf8066','#d0b359','#e5cc88','#45896a','#6da9c7','#e0ca7a','#bfa4a4','#285b43','#78a96e','#c5bd86','#d29d95','#b37b9b','#905E8F']
arr=np.zeros(cls.shape,dtype=int)
for j,k in enumerate(classes,1):arr[cls==k]=j
ax.imshow(arr,cmap=ListedColormap(colors[:len(classes)+1]),vmin=-.5,vmax=len(classes)+.5,interpolation='nearest')
for i,r in allcases.items():
 rr,cc=np.where(pid==i);ax.scatter(cc.mean(),rr.mean(),s=18,facecolors='white',edgecolors='black',linewidth=.8)
ax.set_title('GH50 景観分類上の対照候補32ポリゴン位置（白点）',fontweight='bold')
ax.axis('off');fig.savefig(F/'overview_PRIVATE.png',dpi=145,bbox_inches='tight');plt.close(fig)
for item in manifest['GIS_display_sources']:assert H(R/item['path'])==item['sha256']
assert H(src)==srcsha
(P/'GIS_QA.json').write_text(json.dumps({'checks':checks,'geometry_input_member_sha256':srcsha,'geometry_input_archive':a02['archive_name'],'geometry_output_sha256':H(output),'selected_unique_polygons':n,'map_figures':6,'actual_browser':'not verified','gdal':gdal.VersionInfo(),'grid_crs':'EPSG:32654'},ensure_ascii=False,indent=2))
print('PASS',len(checks),'GIS/display checks; selected unique',n,'same original geometry; map figures',len(list(F.glob('*.png'))))
