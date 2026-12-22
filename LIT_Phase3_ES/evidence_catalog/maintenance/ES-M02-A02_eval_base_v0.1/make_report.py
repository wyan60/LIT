"""Validate saved diagnostic GIS and write private/public illustrated reports."""
from pathlib import Path
from osgeo import gdal,ogr
import csv,json,sys,hashlib,base64,html
from html.parser import HTMLParser
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.patches import Patch
from PIL import Image
gdal.UseExceptions();ogr.UseExceptions()
cfg=Path(sys.argv[1]);c=json.loads(cfg.read_text());out=Path(c['output']);pub=cfg.parent/'public'
s=json.loads((out/'summary_PRIVATE.json').read_text())
rows=list(csv.DictReader((out/'class16_fractional_PRIVATE.csv').open(encoding='utf-8-sig')))
zones=list(csv.DictReader((out/'Z03_totals_PRIVATE.csv').open(encoding='utf-8-sig')))
figdir=out/'figures';figdir.mkdir(exist_ok=False)
ld=gdal.Open(c['landscape']);fine=ld.GetRasterBand(3).ReadAsArray()
valid=fine!=65535;sd=gdal.Open(c['frozen_surface']);raw,dist,seg,src,mun=sd.ReadAsArray()
gh=gdal.Open(str(out/'GH_fractional_area_m2_PRIVATE.tif')).ReadAsArray()
cls=gdal.Open(str(out/'candidate_landscape16_GH50_GH75_PRIVATE.tif')).ReadAsArray()
pid=gdal.Open(str(out/'candidate_polygon_ids_GH50_GH75_PRIVATE.tif')).ReadAsArray()
gp=ogr.Open(str(out/'homogeneous_polygons_candidates_PRIVATE.gpkg'),0)
checks=[]
for i,st in enumerate(s['scenarios']):
 ly=gp.GetLayerByName(st['scenario']);area=total=0.;ids=set();bad=0;badcode=0;maxerr=0;pa=0
 assert ly.GetFeatureCount()==st['polygons_4neighbor']
 assert np.array_equal(cls[i]!=65535,valid) and np.array_equal(pid[i]>0,valid)
 cc=np.bincount(pid[i][valid]);mc=np.bincount(pid[i][valid],weights=raw[valid].astype(np.float64)*100)
 for f in ly:
  p=f['pid'];assert p not in ids;ids.add(p);a=f['area_m2'];v=f['cond_jpy']
  assert f['cells']==int(cc[p]);assert abs(a-f['cells']*100)<1e-9 and abs(v-mc[p])<.001
  maxerr=max(maxerr,abs(f.GetGeometryRef().GetArea()-a));bad+=not f.GetGeometryRef().IsValid()
  area+=a;total+=v
  if f['class_code']==c['gh_code_diagnostic']:pa+=a
 assert len(ids)==st['polygons_4neighbor'] and area==s['area_m2'] and abs(total-s['roi']['raw_times_m2'])<.05 and not bad and maxerr==0 and pa==st['GH_hard_area_m2']
 checks.append({'scenario':st['scenario'],'features':len(ids),'area_m2':area,'valid_geometries':len(ids)-bad,'pixel_area_error_max_m2':maxerr,'price_proxy_total_equals_frozen':True,'GH_area_m2':pa})
val={'saved_GPKG_readback':checks,'rasters_valid_grid_masks_match':True,'frozen_hash_unchanged':hashlib.sha256(Path(c['frozen_surface']).read_bytes()).hexdigest()==json.loads((cfg.parent/'INPUT_MANIFEST.json').read_text())['inputs']['frozen_surface']['sha256']}
assert val['frozen_hash_unchanged']
(out/'validation.json').write_text(json.dumps(val,ensure_ascii=False,indent=2))
plt.rcParams.update({'font.family':'Noto Sans CJK JP','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def save(fig,path):
 fig.savefig(path,dpi=155,bbox_inches='tight',facecolor='white');plt.close(fig)
# Classification coverage, private coordinates
code=[int(r['class_code']) for r in rows]
colors=['#a79e72','#d1b991','#ac9aab','#946f91','#b4ca63','#cbca80','#427848','#97c7d8','#b9d28b','#d79c90','#2d5e46','#5d9364','#ccbb91','#e9a260','#cc6a58','#cc167d']
cmap=ListedColormap(colors);cmap.set_bad('#f5f5f5')
def index(a):
 b=np.full(a.shape,np.nan)
 for i,k in enumerate(code):b[a==k]=i
 return b
fig,axs=plt.subplots(1,3,figsize=(13.1,4.7),layout='constrained')
for ax,a,title in zip(axs,[fine,cls[0],cls[1]],['既存Fine15（変更なし）','GH 50%案','GH 75%案']):
 ax.imshow(index(a),cmap=cmap,vmin=-.5,vmax=15.5,interpolation='nearest');ax.set_title(title);ax.set_axis_off()
fig.legend(handles=[Patch(facecolor=colors[-1],label='施設農業（候補）'),Patch(facecolor='#f5f5f5',edgecolor='gray',label='有効外')],loc='outside lower center',ncol=2)
fig.suptitle('既存景観15区分に施設農業を追加：閾値比較（診断版）',fontsize=14)
save(fig,figdir/'landscape_candidates_PRIVATE.png')
# GH local view: greatest GH overlap in tile; show raw geometry fractions and hard alternatives.
n=65
from scipy.ndimage import uniform_filter
heat=uniform_filter(np.where(valid,gh[1],0),size=n,mode='constant')
rr,cc=np.unravel_index(np.argmax(heat),heat.shape);r0=max(0,min(rr-n//2,valid.shape[0]-n));c0=max(0,min(cc-n//2,valid.shape[1]-n));sl=np.s_[r0:r0+n,c0:c0+n]
fig,ax=plt.subplots(1,3,figsize=(12.8,4.4),layout='constrained')
im=ax[0].imshow(np.ma.masked_where(gh[1][sl]<=0,gh[1][sl]),vmin=0,vmax=100,cmap='RdPu',interpolation='nearest');ax[0].set_title('GH被覆：1セル100㎡');fig.colorbar(im,ax=ax[0],fraction=.045,label='被覆面積 ㎡')
for a,g,t in zip(ax[1:],cls,['50%以上の候補セル','75%以上の候補セル']):
 a.imshow(index(g[sl]),vmin=-.5,vmax=15.5,cmap=cmap,interpolation='nearest');a.set_title(t)
for a in ax:a.set_axis_off()
fig.suptitle('施設農業集積地点：連続面積と離散分類は異なる',fontsize=14)
save(fig,figdir/'GH_local_comparison_PRIVATE.png')
# Private price index and quality
sort=sorted(rows,key=lambda x:float(x['raw_relative_ROI100'])); names=[f"{r['class_code']}  {r['class_label']}" for r in sort]
a=np.array([float(r['raw_relative_ROI100']) for r in sort]);cover=np.array([float(r['within100m_area_m2'])/float(r['area_m2'])*100 for r in sort])
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(12,7.2),layout='constrained',sharey=True,gridspec_kw={'width_ratios':[1,0.7]})
y=np.arange(len(sort)); cols=['#cc167d' if r['class_code']==str(c['gh_code_diagnostic']) else '#427d80' for r in sort]
ax1.barh(y,a,color=cols);ax1.set_yticks(y,names);ax1.axvline(100,color='#333333',ls='--',lw=1);ax1.set_xlim(0,145);ax1.set_xlabel('面積加重地価代理指数（全ROI = 100）')
for yy,v in zip(y,a):ax1.text(v+1,yy,f'{v:.0f}',va='center',fontsize=9)
ax2.barh(y,cover,color=cols);ax2.set_xlim(0,110);ax2.set_xlabel('100m以内の代理価格線：面積割合 (%)')
for yy,v in zip(y,cover):ax2.text(v+1,yy,f'{v:.0f}',va='center',fontsize=9)
fig.suptitle('16区分の初回経済性プレビュー：価格指数と距離情報',fontsize=15)
save(fig,figdir/'class_price_index_PRIVATE.png')
# Zone mean map; show only inside AE mask
zz=gdal.Open(c['zones']).ReadAsArray();zm=np.full(zz.shape,np.nan)
for z in zones:
 if float(z['area_m2'])>0:zm[(zz==int(z['zone_id']))&valid]=float(z['raw_relative_ROI100'])
fig,ax=plt.subplots(figsize=(8,6),layout='constrained');im=ax.imshow(zm,cmap='YlOrRd',interpolation='nearest')
for z in zones:
 m=(zz==int(z['zone_id']))&valid
 if m.any() and np.count_nonzero(m)>100:
  yy,xx=np.nonzero(m);ax.text(np.mean(xx),np.mean(yy),z['zone_id'],ha='center',va='center',fontsize=7,color='black')
ax.set_title('Z03地域カルテ：面積加重地価代理指数（31有効ゾーン）');ax.set_axis_off();fig.colorbar(im,ax=ax,label='全ROI = 100',shrink=.8)
save(fig,figdir/'zone_price_index_PRIVATE.png')
# Public classification sensitivity only (no private map or price values).
ab=s['GH_AB_valid_m2']/10000;abc=s['GH_ABC_valid_m2']/10000;v=[ab,abc,21.55773993067713,*[x['GH_hard_area_m2']/10000 for x in s['scenarios']]]
fig,ax=plt.subplots(figsize=(8.5,4.3),layout='constrained');y=np.arange(len(v))
ax.barh(y,v,color=['#689b8f','#2b8070','#9bbab1','#d39851','#cb7261']);ax.set_yticks(y,['AB候補：面積按分','ABC候補：面積按分','C12旧ABC被覆率集計','50%：100㎡セル','75%：100㎡セル']);ax.invert_yaxis();ax.set_xlabel('施設農業候補の面積 (ha)');ax.set_xlim(0,25)
for yy,x in zip(y,v):ax.text(x+.25,yy,f'{x:.2f}',va='center')
ax.set_title('施設農業：被覆面積と分類面積の比較')
save(fig,pub/'GH_area_sensitivity.png');(figdir/'GH_area_sensitivity.png').write_bytes((pub/'GH_area_sensitivity.png').read_bytes())
# Public SVG chart source from same actual values
fig,ax=plt.subplots(figsize=(8.5,4.3),layout='constrained')
ax.barh(y,v,color=['#689b8f','#2b8070','#9bbab1','#d39851','#cb7261']);ax.set_yticks(y,['AB候補：面積按分','ABC候補：面積按分','C12旧ABC被覆率集計','50%：100㎡セル','75%：100㎡セル']);ax.invert_yaxis();ax.set_xlabel('施設農業候補の面積 (ha)');ax.set_xlim(0,25)
for yy,x in zip(y,v):ax.text(x+.25,yy,f'{x:.2f}',va='center')
ax.set_title('施設農業：被覆面積と分類面積の比較');fig.savefig(pub/'GH_area_sensitivity.svg',bbox_inches='tight');plt.close(fig)
# Write both report variants with actual outputs.
def fmt(n,d=2):return f'{n:,.{d}f}'
def table(headers, data):return '| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'+'\n'.join('| '+' | '.join(map(str,row))+' |' for row in data)+'\n'
head="""# ES-M02-A02 評価基盤 v0.1（診断版）
2026-12-22 JST｜凍結地価面 v0.8.0 を再利用。地価面・道路・OCRは追加計算なし。

## 1. 共通基盤の作成
C11 Fine15・Z03・地価面の元SHAを保存済みv0.8.0 manifestおよび回読ZIPと照合。10m・EPSG:32654・431×402・有効167,245セル（1,672.45ha）。Z03=3は有効面積0なので、31ゾーンに数値評価を出力する。C12 GH-v03の既存315候補（A218、B68、C29）の形状を再利用した。既存GEE GH-v04被覆率Assetは所在確認済みだが、この環境では取得できない。旧1m近似ラスタを再形成せず、評価に必要な固定UTM格子への正確な面積配分のみ新規実行。GeometryCollection 1件は面成分だけを対象、元入力修復0。重複はセル内和集合とし、面積二重計上を避けた。旧GEE集計値約21.56haに対し、有効格子内ABCは21.57496ha、差約0.01722ha。ABのみ19.88243ha。候補屋根面積であり栽培実面積や確定用途ではない。

## 2. 16区分／連続面積の区別
既存Fine15を保持し、新設用の仮コード160を施設農業候補として扱う。各セルのGH面積を g、従来景観を100−g m²と配分し、面積・地価代理積和を保存する。GH被覆率50%以上と75%以上はC12で扱った階級を比較する診断シナリオであり、正式閾値は採用しない。50%案の面積差は約−1.69%、75%案は約−30.38%。評価数量は連続面積を推奨し、地図表示・ポリゴン形態は50%案を第一候補とする。4近傍ではZ03境界で分割せず、8近傍は感度件数のみ。正式16区分と接続規則は利用者確認後に確定する。
"""
head+=table(['案','GHセル','GH面積ha','4近傍個別ポリゴン','8近傍件数のみ'],[(f'{int(z["threshold"]*100)}%',f'{z["GH_hard_cells"]:,}',fmt(z['GH_hard_area_m2']/10000),f'{z["polygons_4neighbor"]:,}',f'{z["polygons_8neighbor_count_only"]:,}') for z in s['scenarios']])
head+="\n![施設農業面積比較](GH_area_sensitivity.png)\n"
method="""## 3. EC-01 / EC-02 初回経済性プレビュー
EC-01は凍結された最近傍の固定資産税路線価代理値 p を、面積 a で加重する。平均 = Σ(a×p)/Σa 、総代理量 = Σ(a×p)。土地価格の原典は国の地価公示・市場売買価格と異なり、固定資産税の標準宅地価格が基礎である。藤沢市の説明と資産評価システム研究センターの令和8年しおりの公開例（円/㎡）、初回10件の画面表記と属性値の一致を支持証拠として、raw値が円/㎡と仮定した条件付き価格代理量を計算した。DBFの倍率と正式価格適用は承認前。固定資産評価額・市場資産価値・実際の地代・税額ではない。補正率や市場価格への一律割戻しを適用していない。EC-02は既存原単位 VAL-LEGACY-EC-RENT-RATE の年5%仮定、3%・7%感度。実測地代や投資利回りではない。2015/2017年の景観・施設資源と2026年の路線価を重ねた異年次の現況代理研究。

## 4. 検証と残工程
Z03×16区分の面積按分352行、区分別16行、Z03総計32行（空ゾーン3は欠測）を作成。全167,245格子の面積・代理価格積和を従来値と一致させた。4近傍両案のGPKGを回読し、7,255件＋7,264件の全形状が有効、セル面積誤差0、面積・積和一致。二系列はそれぞれ独立した診断結果であり加算禁止。未承認距離閾値による除外なし。50m・100m以内の面積と公式/画像由来の区別を記録。正式な用途別係数割当、施設農業生産係数の監査、住宅世帯数と非住宅延床面積など、分母の異なる生産性・環境性評価はこれから。Viewer接続前に50/75の分類規則、地域単位、道路代理価格の条件付き採用を審査する。旧エンジンM01と係数DBは無変更。
"""
source="## 出典\n- [藤沢市・土地の評価額の算出](https://www.city.fujisawa.kanagawa.jp/sisanzei/kurashi/zekin/koteshisan/hyokagaku.html)\n- [藤沢市 R8路線価データ](https://www.city.fujisawa.kanagawa.jp/sisanzei/kurashi/zekin/koteshisan/rosenka.html)\n- [資産評価システム研究センター・令和8年度固定資産税のしおり（15頁）](https://www.recpas.or.jp/new/jigyo/report_web/shiori/R8shioriweb.pdf#page=17)\n- [C12 GH-v01-v05研究報告](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/GH/C12_GH_v01-v05_Consolidated_Technical_Summary_20261212.md)\n"
priv=head.replace('(GH_area_sensitivity.png)','(figures/GH_area_sensitivity.png)')+"\n![分類比較](figures/landscape_candidates_PRIVATE.png)\n\n![地域詳細](figures/GH_local_comparison_PRIVATE.png)\n\n"+method
r=s['roi']
priv+="\n## 5. 条件付き経済性結果（非公開）\n"+table(['指標','数値','条件'],[('平均地価代理',fmt(r['raw_price_area_weighted_mean'],0)+' 円/㎡相当','raw値=円/㎡を条件とする'),('代理土地総量',fmt(r['raw_times_m2']/1e8,2)+' 億円相当','固定資産税路線価×面積、個別補正なし'),*[(f'{pct}% 地代シナリオ',fmt(r[f'conditional_JPY_year_rent_{pct}pct']/1e8,2)+' 億円/年相当','期待地代の仮定、実測なし') for pct in (3,5,7)],('100m以内の面積割合',fmt(r['within100m_area_m2']/r['area_m2']*100,2)+'%','閾値採用なし')])
priv+=table(['コード・景観','面積 ha','条件付き円/㎡相当','ROI=100','100m以内 %'],[(r['class_code']+' '+r['class_label'],fmt(float(r['area_m2'])/10000),fmt(float(r['raw_price_area_weighted_mean']),0),fmt(float(r['raw_relative_ROI100']),1),fmt(float(r['within100m_area_m2'])/float(r['area_m2'])*100,1)) for r in rows])
priv+="\n![景観別経済性](figures/class_price_index_PRIVATE.png)\n\n![Z03経済性](figures/zone_price_index_PRIVATE.png)\n\n## 6. GIS成果\n- GH_fractional_area_m2_PRIVATE.tif（AB・ABC・C増分）\n- candidate_landscape16_GH50_GH75_PRIVATE.tif（2候補、EPSG:32654）\n- candidate_polygon_ids_GH50_GH75_PRIVATE.tif（構成セル復元ID）\n- homogeneous_polygons_candidates_PRIVATE.gpkg（gh50／gh75の個別ポリゴン・面積・価格・距離属性）\n- Z03_class16_fractional_PRIVATE.csv、class16_fractional_PRIVATE.csv、Z03_totals_PRIVATE.csv\n- validation.json、summary_PRIVATE.json、実コード・設定・manifest・runログはZIPに同梱。\n\n"+source
public=head+method+"\n## 保存と公開\n図版・GIS・個別集計値・コード/設定・入力と出力SHA・実行ログは非公開ZIPに保存。GitHubでは公開可能なコード、集計と承認前判断のみ管理し、地図・価格値・非公開原典は公開しない。\n\n"+source
# Lightweight standalone Markdown->HTML (only own controlled templates: headings, table, lists, links, images).
import re
def make_html(md,root):
 lines=md.splitlines();result=[];i=0
 def inline(t):
  t=html.escape(t);return re.sub(r'\[([^\]]+)\]\((https?://[^\)]+)\)',r'<a href="\2">\1</a>',t)
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  if line.startswith('|'):
   data=[]
   while i<len(lines) and lines[i].startswith('|'):data.append([x.strip() for x in lines[i].strip('|').split('|')]);i+=1
   result.append('<div class="scroll"><table><thead><tr>'+''.join('<th>'+inline(x)+'</th>' for x in data[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+inline(x)+'</td>' for x in row)+'</tr>' for row in data[2:])+'</tbody></table></div>');continue
  if line.startswith('!['):
   alt,rel=re.fullmatch(r'!\[(.*?)\]\((.*?)\)',line).groups();p=root/rel;Image.open(p).verify();b=p.read_bytes();result.append(f'<figure><img alt="{html.escape(alt)}" src="data:image/png;base64,{base64.b64encode(b).decode()}"><figcaption>{html.escape(alt)}</figcaption></figure>')
  elif line.startswith('#'):
   level=len(line)-len(line.lstrip('#'));result.append(f'<h{level}>'+inline(line[level:].strip())+f'</h{level}>')
  elif line.startswith('- '):result.append('<div class="item">・'+inline(line[2:])+'</div>')
  else:result.append('<p>'+inline(line)+'</p>')
  i+=1
 return '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ES-M02-A02 評価基盤 v0.1</title><style>body{font:16px/1.75 sans-serif;max-width:1130px;margin:36px auto;padding:0 22px;color:#23352f}h1{font-size:28px;color:#164e43}h2{margin-top:32px;border-bottom:2px solid #d4e5df;color:#164e43}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid #ddd;padding:8px;text-align:left}th{background:#e5f0ec}.scroll{overflow-x:auto}figure{margin:22px 0}img{max-width:100%;height:auto}figcaption{font-size:13px;color:#65746e}a{color:#17695a}p{margin:12px 0}</style></head><body>'+''.join(result)+'</body></html>'
class Check(HTMLParser):
 def __init__(self):super().__init__();self.images=[];self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='img': self.images.append(a['src'])
  if tag=='a':self.links.append(a['href'])
reportchecks=[]
for folder,md,private in [(out,priv,True),(pub,public,False)]:
 name='TECHNICAL_REPORT_JA'
 (folder/(name+'.md')).write_text(md)
 ht=make_html(md,folder);(folder/(name+'.html')).write_text(ht)
 checker=Check();checker.feed(ht)
 for data in checker.images:
  assert data.startswith('data:image/png;base64,')
  from io import BytesIO
  Image.open(BytesIO(base64.b64decode(data.split(',',1)[1]))).verify()
 assert len(checker.images)==(5 if private else 1) and len(checker.links)==4
 reportchecks.append({'private':private,'embedded_images':len(checker.images),'source_links':len(checker.links),'static':'PASS','browser':'HOLD local executable previously unavailable'})
val['report_checks']=reportchecks;(out/'validation.json').write_text(json.dumps(val,ensure_ascii=False,indent=2))
public_summary={k:s[k] for k in ['stage','version','frozen_source_preserved','cell_count','area_m2','valid_zones','empty_zones','candidate_counts','input_geometry_collections','input_polygon_repairs','GH_AB_union_total_m2','GH_ABC_union_total_m2','GH_AB_valid_m2','GH_ABC_valid_m2','GH_ABC_other_m2','GH_ABC_nonzero_valid_cells','fractional_rows','scenarios','currency_status','classification_status','economic_status','unit_legacy_value_id','unit_scenarios','no_double_count']}
public_summary['validation']=val
(pub/'SUMMARY.json').write_text(json.dumps(public_summary,ensure_ascii=False,indent=2)+'\n')
print('PASS GPKG readback',checks,'HTML embedded 5 private/1 public, 4 source links each')
