from pathlib import Path
import sys,json,base64,hashlib,html,csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.colors as colors
import numpy as np
from scipy.ndimage import uniform_filter
from osgeo import gdal,ogr
gdal.UseExceptions();ogr.UseExceptions()
c=json.loads(Path(sys.argv[1]).read_text());p=Path(__file__).parent;o=Path(c['output'])
d=gdal.Open(str(o/'landprice_surface_10m_v080_DIAGNOSTIC_PRIVATE.tif'));a=d.ReadAsArray();old=gdal.Open(c['prior_surface']).ReadAsArray();gt=d.GetGeoTransform();w,h=d.RasterXSize,d.RasterYSize;extent=(gt[0],gt[0]+w*gt[1],gt[3]+h*gt[5],gt[3])
pa=gdal.Open(str(o/'chigasaki_parcel_grid_10m_v080_DIAGNOSTIC_PRIVATE.tif')).ReadAsArray()
su=json.loads((o/'surface_summary.json').read_text());ps=json.loads((o/'parcel_summary.json').read_text());N=-9999
def mask(x):return np.ma.masked_equal(x,N)
def panel(ax,v,title,cmap,norm,ex=extent):
 im=ax.imshow(mask(v),extent=ex,cmap=cmap,norm=norm,interpolation='nearest');ax.set_title(title,fontsize=10);ax.set_xticks([]);ax.set_yticks([]);ax.set_aspect('equal');return im
def save(fig,name):
 fig.savefig(o/name,dpi=185,bbox_inches='tight',facecolor='white');plt.close(fig)
# Whole grid: directly comparable colors; never hide unsupported far values.
fig,axs=plt.subplots(2,2,figsize=(10,9),constrained_layout=True)
norm=colors.Normalize(vmin=28000,vmax=124000)
im=panel(axs[0,0],old[0],'v0.5.1  |  82 image fragments','viridis',norm)
panel(axs[0,1],a[0],'v0.8.0  |  535 corroborated image fragments','viridis',norm)
fig.colorbar(im,ax=axs[0,:].tolist(),fraction=.035,label='Raw road-price proxy (unit not approved)')
dn=colors.Normalize(0,300)
im=panel(axs[1,0],old[1],'Previous distance to valued line','magma_r',dn)
panel(axs[1,1],a[1],'Updated distance to valued line','magma_r',dn)
fig.colorbar(im,ax=axs[1,:].tolist(),fraction=.035,extend='max',label='Distance (m), colors capped at 300 m')
fig.suptitle('Private diagnostic | Fixed 10 m grid, municipality-conditioned nearest valued line')
save(fig,'surface_comparison_PRIVATE.png')
# Chigasaki full coverage, same scale; separate diagnostic screening and delta.
roi=a[4]==14207
m=np.where(roi,a[0],N);chmin=min(m[m!=N].min(),pa[0][pa[0]!=N].min());chmax=max(m[m!=N].max(),pa[0][pa[0]!=N].max());pn=colors.Normalize(chmin,chmax)
fig,axs=plt.subplots(2,2,figsize=(10,8.8),constrained_layout=True)
im=panel(axs[0,0],m,'B | Cell centre → nearest valued line','viridis',pn)
panel(axs[0,1],pa[0],'C | Whole parcel → nearest valued line','viridis',pn)
fig.colorbar(im,ax=axs[0,:].tolist(),fraction=.035,label='Raw road-price proxy (unit not approved)')
delta=pa[7];maxd=max(abs(delta[delta!=N]).max(),1)
# Color saturation limited to 5000 display units, actual delta retained in raster.
im=panel(axs[1,0],delta,'C − B (unique parcel cells only)','RdBu_r',colors.TwoSlopeNorm(vmin=-5000,vcenter=0,vmax=5000))
fig.colorbar(im,ax=axs[1,0],fraction=.05,extend='both',label='Raw-value difference')
screen=np.where(pa[6]==1,pa[0],N);im=panel(axs[1,1],screen,'Example 10 m single-price screen (not adopted)','viridis',pn)
fig.colorbar(im,ax=axs[1,1],fraction=.05,label='Raw proxy')
rr,cc=np.where(roi)
for ax in axs.ravel():
 ax.set_xlim(gt[0]+max(0,cc.min()-3)*gt[1],gt[0]+min(w,cc.max()+4)*gt[1]);ax.set_ylim(gt[3]+min(h,rr.max()+4)*gt[5],gt[3]+max(0,rr.min()-3)*gt[5])
fig.suptitle('Chigasaki | Parcel boundary comparison (CRS hypothesis, not confirmed frontage)')
save(fig,'parcel_comparison_PRIVATE.png')
# One reproducible local example emphasizing different assignments where near source lines.
score=uniform_filter(((delta!=N)&(delta!=0)&(pa[1]<=50)).astype(float),size=50,mode='constant')
r0,c0=np.unravel_index(np.argmax(score),score.shape);r1=max(0,r0-25);r2=min(h,r0+25);c1=max(0,c0-25);c2=min(w,c0+25)
ex=(gt[0]+c1*gt[1],gt[0]+c2*gt[1],gt[3]+r2*gt[5],gt[3]+r1*gt[5])
fig,axs=plt.subplots(1,2,figsize=(10.5,5.5),constrained_layout=True)
pd_local=ogr.Open(str(o/'chigasaki_parcel_proxy_v080_DIAGNOSTIC_PRIVATE.gpkg'));pl_local=pd_local.GetLayer();pl_local.SetSpatialFilterRect(ex[0],ex[2],ex[1],ex[3]);pv=[(f['raw_val'],f.GetGeometryRef().Clone()) for f in pl_local]
loc=np.concatenate([m[r1:r2,c1:c2].ravel(),np.asarray([v for v,g in pv])]);loc=loc[loc!=N];local_norm=colors.Normalize(float(loc.min()),float(loc.max()) or 1)
im=panel(axs[0],m[r1:r2,c1:c2],'B | Grid-centre nearest road','viridis',local_norm,ex)
from matplotlib.path import Path as MplPath
from matplotlib.patches import PathPatch
ax=axs[1];ax.set_title('C | Parcel polygon proxy (vector)',fontsize=10);ax.set_xticks([]);ax.set_yticks([]);ax.set_aspect('equal');ax.set_xlim(ex[:2]);ax.set_ylim(ex[2:])
for val,geom in pv:
 for j in range(geom.GetGeometryCount()):
  poly=geom.GetGeometryRef(j);vertices=[];codes=[]
  for k in range(poly.GetGeometryCount()):
   pts=np.asarray(poly.GetGeometryRef(k).GetPoints())[:,:2]
   if len(pts)<4:continue
   vertices.extend(pts);codes.extend([MplPath.MOVETO]+[MplPath.LINETO]*(len(pts)-2)+[MplPath.CLOSEPOLY])
  if vertices:ax.add_patch(PathPatch(MplPath(vertices,codes),facecolor=plt.get_cmap('viridis')(local_norm(val)),edgecolor='#d6dfe6',linewidth=.37))
def lines(g):
 if g is None or g.IsEmpty():return
 if g.GetGeometryName() in ('LINESTRING','LINEARRING'):
  yield np.array(g.GetPoints())
 else:
  for i in range(g.GetGeometryCount()):yield from lines(g.GetGeometryRef(i))
def draw(path,ax,colour,lw):
 ds=ogr.Open(str(path));l=ds.GetLayer();l.SetSpatialFilterRect(ex[0],ex[2],ex[1],ex[3])
 if 'integrated' in str(path):l.SetAttributeFilter('muni=14207')
 for f in l:
  for v in lines(f.GetGeometryRef()):ax.plot(v[:,0],v[:,1],color=colour,lw=lw,alpha=.85)
 ax.set_xlim(ex[:2]);ax.set_ylim(ex[2:])
for ax in axs:draw(o/'integrated_road_segments_v080_DIAGNOSTIC_PRIVATE.gpkg',ax,'#000000',1.05)

fig.colorbar(im,ax=axs.tolist(),fraction=.035,label='Raw road-price proxy')
fig.suptitle('Selected local detail | black: priced fragments; pale lines: parcel boundaries')
save(fig,'parcel_local_detail_PRIVATE.png')
# Raw GIS layers for easy QGIS loading: exact single-band extracts from multiband sources.
for src,band,name in [(o/'landprice_surface_10m_v080_DIAGNOSTIC_PRIVATE.tif',1,'landprice_raw_10m_v080_PRIVATE.tif'),(o/'landprice_surface_10m_v080_DIAGNOSTIC_PRIVATE.tif',2,'landprice_distance_10m_v080_PRIVATE.tif'),(o/'chigasaki_parcel_grid_10m_v080_DIAGNOSTIC_PRIVATE.tif',1,'chigasaki_parcel_raw_10m_v080_PRIVATE.tif')]:
 dst=o/name;gdal.Translate(str(dst),str(src),bandList=[band],creationOptions=['COMPRESS=DEFLATE','TILED=YES']);s=gdal.Open(str(src));t=gdal.Open(str(dst));assert np.array_equal(t.ReadAsArray(),s.GetRasterBand(band).ReadAsArray()) and t.GetGeoTransform()==gt
# Validate geometry and references in output.
pd=ogr.Open(str(o/'chigasaki_parcel_proxy_v080_DIAGNOSTIC_PRIVATE.gpkg'));pl=pd.GetLayer()
rd=ogr.Open(str(o/'integrated_road_segments_v080_DIAGNOSTIC_PRIVATE.gpkg'));rl=rd.GetLayer();rr={f['seg_idx']:(f['raw_val'],f['muni']) for f in rl}
n=0
for f in pl:
 assert f.GetGeometryRef().IsValid() and rr[f['seg_idx']]==(f['raw_val'],14207) and rr[f['alt_seg']]==(f['alt_val'],14207) and f['alt_val']!=f['raw_val'] and f['alt_dist_m']>=f['dist_m'];n+=1
assert n==ps['selected_parcels']
with (o/'zone_landscape_diagnostic_PRIVATE.csv').open() as f:groups=list(csv.DictReader(f))
assert sum(int(r['cell_count']) for r in groups)==su['roi_cells']
assert len({r['Z03'] for r in groups})==31 and len({r['Fine15'] for r in groups})==15
zone=gdal.Open(c['zones']).ReadAsArray(); assert set(np.unique(zone))==set(range(1,33)) and not np.any((zone==3)&(a[4]!=N))
with (o/'z03_coverage_PRIVATE.csv').open('w') as f:
 writer=csv.writer(f);writer.writerow(['Z03','all_grid_cells','valid_landscape_cells','priced_cells']);
 for z in range(1,33):writer.writerow([z,int((zone==z).sum()),int(((zone==z)&(a[4]!=N)).sum()),int(((zone==z)&(a[0]!=N)).sum())])
trows=[]
names={'14205':'藤沢','14207':'茅ヶ崎','14215':'海老名','14321':'寒川'}
for k,mn in su['municipal'].items():
 trows.append([names[k],f"{mn['segments']:,}",f"{mn['cells']:,}",f"{mn['previous_distance_median_m']:.1f}",f"{mn['distance_quantiles_m_min_p10_median_p90_max'][2]:.1f}",f"{mn['distance_quantiles_m_min_p10_median_p90_max'][3]:.1f}",f"{100*mn['within_m']['100']/mn['cells']:.1f}%"])
table_header=['市町','価格付き線数','セル数','旧距離中央値(m)','新距離中央値(m)','新距離P90(m)','100m以内セル率']
srows=[[str(x),str(z['near_parcels']),str(z['competing_different_price_parcels']),str(z['screened_single_price_nonintersecting_parcels'])] for x,z in ps['scenarios'].items()]
def mdtab(head,rows):return '| '+' | '.join(head)+' |\n| '+' | '.join(['---']*len(head))+' |\n'+'\n'.join('| '+' | '.join(r)+' |' for r in rows)
def ht(head,rows):return '<table><thead><tr>'+''.join('<th>'+html.escape(v)+'</th>' for v in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(v)+'</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table>'
txt=[
('h1','ES-M02-A01 路線価代理面・筆ベース比較 v0.8.0'),
('p','2026-12-22｜非公開研究用・診断版。全国地価マップ等の原本・筆図形を公開しない。価格単位、距離閾値、筆単位の絶対位置精度は未承認。'),
('h2','1. 実行結果と資産再利用'),
('p','v0.5.1公式藤沢格子115,833セル・既存道路13,882件をそのまま再利用。v0.7.2の相対配置済み抽出結果553線から数値裏付けのある535線を採用（診断のみ）、18線は保留。市町界でクリップし、藤沢と他市町を混同しない。追加OCR、モザイク作成、藤沢再補間、再シフトなし。統合14,417線。'),
('p','既存10m格子167,245有効セルに最近傍価格付き道路を付与。無制限の外挿であるため全セルに値があることは精度保証ではない。価格raw、距離（m）、出典・線ID、市町コードを保持。'),
('table',(table_header,trows)),
('img',('surface_comparison_PRIVATE.png','前版・新版の価格代理面と距離分布。同じ色スケールで比較。')),
('h2','2. 茅ヶ崎の地番図（既存原本）'),
('p','188,488筆の原本から茅ヶ崎ROIと交差する10,037筆を選択。前回診断の世界測地系平面直角第IX系候補（EPSG:6677、軸交換なし）を仮定しEPSG:32654に変換。JGD2000/2011の特定、筆単位の精度は未確認。8筆で自己交差を修復して新規出力のみ変更。原本は無変更。'),
('p',f"筆ポリゴンと価格付き線の最短距離で各筆にraw値を付与し、異なる価格の第2候補も保持。単一筆に対応する10mセル32,540/33,232（{ps['unique_parcel_cells']/ps['roi_cells']*100:.1f}%）、筆なし692、セル中心の重複0。筆面とセル面の値は28,044セルで一致、4,496セルで相違（単一筆対応セルの{ps['different_raw_as_grid_cells']/ps['unique_parcel_cells']*100:.1f}%）。平均絶対差308.4 raw。これは精度検証でなく手法間の差。"),
('p','道路線が筆に交差または接触する360筆は注意。価格が異なる複数近接候補も注意。地番図と路線価線だけでは実接道や路線価の適用は認定できない。距離シナリオは未採用で比較のみ。'),
('table',(['比較距離(m)','近接筆数','異価格競合筆数','単一価格・非交差スクリーン筆数'],srows)),
('img',('parcel_comparison_PRIVATE.png','10m点からの最近傍と筆全体からの最近傍、および差と10m距離例。')),
('img',('parcel_local_detail_PRIVATE.png','同じ拡大範囲。価格付き道路断片と筆界、セルベースと筆ベースの違い。右は筆ポリゴン実形状のベクトル表示。')),
('h2','3. GIS成果と検証'),
('p','座標系 EPSG:32654（WGS84 / UTM zone 54N）。10mラスター。統合道路はGPKGとShapefile、筆はGPKG。単バンドraw・距離・筆raw TIFFも用意。QGISでは単バンドを読み込み擬似カラーで表示できる。多バンド原本には全追跡属性がある。'),
('p','全ラスター回読一致、全値・線IDの対応一致、Shapefile属性値一致、藤沢旧版4バンドの全セル一致。最近傍線の直接総当たり150点、筆の近接2価格の直接総当たり101筆と一致。筆10,037ポリゴンのGEOS妥当性と属性対応を回読検証。Z03 32区分のうち有効セルがある31区分×既存Fine15の組合せ%d行、全167,245セル一致。Z03=3は格子9セルすべてAE無効で対象外、ゼロ地価ではない。16区分改訂資産や同質景観の個別ポリゴンへの集計は別工程。'%len(groups)),
('p','QGIS上のユーザー目視検証、実接道、法的価格単位、利用条件、絶対位置、正式価格採用はHOLD。地価面は固定資産税路線価に基づく代理値であり、評価額・取引価格ではない。'),
('h2','4. 再利用と次工程'),
('p','採用候補ワークフロー：既存公式格子→既存抽出線→市町内最近傍→距離品質→筆比較→Z03×Fine15集計。点IDWは未実行（必要に応じ別比較）。Viewerはまだ組み込んでいない。10m主面を基準にし、筆面は茅ヶ崎補助レイヤーとして位置精度・接道を確認。次回は本版をREUSEし、OCRへ戻らない。'),
('p','入力manifest、コード、設定、実行ログ、GIS成果、図版原本、MarkdownとHTMLを同梱。')
]
md=[];hb=[]
for kind,v in txt:
 if kind=='h1':md.append('# '+v);hb.append('<h1>'+html.escape(v)+'</h1>')
 elif kind=='h2':md.append('## '+v);hb.append('<h2>'+html.escape(v)+'</h2>')
 elif kind=='p':md.append(v);hb.append('<p>'+html.escape(v)+'</p>')
 elif kind=='table':md.append(mdtab(*v));hb.append(ht(*v))
 elif kind=='img':
  name,caption=v;img=(o/name).read_bytes();encoded=base64.b64encode(img).decode();assert base64.b64decode(encoded)==img
  md.append('!['+caption+']('+name+')');hb.append('<figure><img alt="'+html.escape(caption)+'" src="data:image/png;base64,'+encoded+'"><figcaption>'+html.escape(caption)+'</figcaption></figure>')
(o/'TECHNICAL_REPORT_JA.md').write_text('\n\n'.join(md)+'\n')
(o/'TECHNICAL_REPORT_JA.html').write_text('<!DOCTYPE html><html lang="ja"><head><meta charset="UTF-8"><title>ES-M02-A01 v0.8.0</title><style>body{font:16px/1.7 system-ui,sans-serif;color:#26392f;max-width:1080px;margin:32px auto;padding:0 24px}h1{line-height:1.3}h2{border-bottom:2px solid #b9c9c1;padding-bottom:6px}table{width:100%;border-collapse:collapse;font-size:14px}th,td{border-bottom:1px solid #d9e1dc;padding:7px;text-align:right}th:first-child,td:first-child{text-align:left}th{background:#edf2ef}figure{margin:20px 0}img{max-width:100%;height:auto;display:block}figcaption{font-size:14px;color:#51665c}</style></head><body>'+''.join(hb)+'</body></html>')
validation={'source_lookup_valid':True,'parcel_geometries_valid':n,'z03_fine15_rows':len(groups),'z03_valid_zones':31,'z03_no_valid_cells':[3],'z03_fine15_cells':sum(int(r['cell_count']) for r in groups),'embedded_png_bytes_checked':3,'browser_render':'pending','qgis_user_check':'pending','official_grid_bitwise_reused':115833}
(o/'validation.json').write_text(json.dumps(validation,indent=2))
print(json.dumps(validation,indent=2))
