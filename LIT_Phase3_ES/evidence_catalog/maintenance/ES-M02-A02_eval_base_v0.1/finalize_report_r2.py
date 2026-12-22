"""Presentation-only revision: no GIS or evaluation computation. Original reports preserved."""
from pathlib import Path
import csv,json,sys,base64,re
from html.parser import HTMLParser
from io import BytesIO
from PIL import Image
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from osgeo import gdal
c=json.loads(Path(sys.argv[1]).read_text());out=Path(c['output']);pub=Path(sys.argv[1]).parent/'public'
final=Path(c['output']+'_report_r2');final.mkdir(exist_ok=False);(final/'figures').mkdir()
pp=Path(sys.argv[1]).parent/'public_r2';pp.mkdir(exist_ok=False)
rows=list(csv.DictReader((out/'class16_fractional_PRIVATE.csv').open(encoding='utf-8-sig')))
zones=list(csv.DictReader((out/'Z03_totals_PRIVATE.csv').open(encoding='utf-8-sig')))
plt.rcParams.update({'font.family':'Noto Sans CJK JP','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def save(fig,p):fig.savefig(p,dpi=155,bbox_inches='tight',facecolor='white');plt.close(fig)
sort=sorted(rows,key=lambda x:float(x['raw_relative_ROI100']));names=[f"{r['class_code']}  {r['class_label']}" for r in sort]
a=np.array([float(r['raw_relative_ROI100']) for r in sort]);cover=np.array([float(r['within100m_area_m2'])/float(r['area_m2'])*100 for r in sort])
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(12,7.2),layout='constrained',sharey=True,gridspec_kw={'width_ratios':[1,0.7]})
y=np.arange(len(sort));cols=['#cc167d' if r['class_code']==str(c['gh_code_diagnostic']) else '#427d80' for r in sort]
ax1.axvline(100,color='#777',ls='--',lw=1,zorder=0);ax1.barh(y,a,color=cols,zorder=2);ax1.set_yticks(y,names);ax1.set_xlim(0,146);ax1.set_xlabel('面積加重地価代理指数（全ROI = 100）')
for yy,v in zip(y,a):ax1.text(v-1,yy,f'{v:.1f}',ha='right',va='center',fontsize=9,color='white',weight='bold')
ax2.barh(y,cover,color=cols);ax2.set_xlim(0,112);ax2.set_xlabel('100m以内の代理価格線：面積割合 (%)')
for yy,v in zip(y,cover):ax2.text(v+1,yy,f'{v:.1f}',va='center',fontsize=9)
fig.suptitle('16区分の初回経済性プレビュー：価格指数と距離情報',fontsize=15)
save(fig,final/'figures/class_price_index_PRIVATE.png')
gdal.UseExceptions();zz=gdal.Open(c['zones']).ReadAsArray();ld=gdal.Open(c['landscape']);valid=ld.GetRasterBand(3).ReadAsArray()!=65535
zm=np.full(zz.shape,np.nan);label_positions=[]
for z in zones:
 if float(z['area_m2'])>0:
  m=(zz==int(z['zone_id']))&valid;zm[m]=float(z['raw_relative_ROI100'])
  if m.sum()>100:
   yy,xx=np.nonzero(m);label_positions.append((m.sum(),str(z['zone_id']),float(np.mean(xx)),float(np.mean(yy))))
fig,ax=plt.subplots(figsize=(8,6),layout='constrained');im=ax.imshow(zm,cmap='YlOrRd',interpolation='nearest')
used=[]
for _,z,x,y in sorted(label_positions,reverse=True):
 if any((x-X)**2+(y-Y)**2<13**2 for X,Y in used):continue
 used.append((x,y));ax.text(x,y,z,ha='center',va='center',fontsize=8,color='#222',path_effects=[pe.withStroke(linewidth=1.7,foreground='white')])
ax.set_title('Z03地域カルテ：面積加重地価代理指数（31有効ゾーン）');ax.set_axis_off();fig.colorbar(im,ax=ax,label='全ROI = 100',shrink=.8)
ax.text(0,-.035,'小面積・近接ゾーンの番号表記は省略。全ゾーン値はCSVに収録。',transform=ax.transAxes,fontsize=9)
save(fig,final/'figures/zone_price_index_PRIVATE.png')
# All other figure bytes referred to in the report are unchanged, copied to final bundle.
for p in (out/'figures').glob('*.png'):
 if not (final/'figures'/p.name).exists():(final/'figures'/p.name).write_bytes(p.read_bytes())
old=(out/'TECHNICAL_REPORT_JA.html').read_text()
for name in ['class_price_index_PRIVATE.png','zone_price_index_PRIVATE.png']:
 a=base64.b64encode((out/'figures'/name).read_bytes()).decode()
 b=base64.b64encode((final/'figures'/name).read_bytes()).decode()
 assert old.count(a)==1
 old=old.replace(a,b)
(final/'TECHNICAL_REPORT_JA.html').write_text(old)
(final/'TECHNICAL_REPORT_JA.md').write_text((out/'TECHNICAL_REPORT_JA.md').read_text())
# Public repository only stores SVG text as chart original; the HTML embeds a verified PNG.
(pp/'TECHNICAL_REPORT_JA.md').write_text((pub/'TECHNICAL_REPORT_JA.md').read_text().replace('(GH_area_sensitivity.png)','(GH_area_sensitivity.svg)'))
for n in ('TECHNICAL_REPORT_JA.html','GH_area_sensitivity.svg','SUMMARY.json'):
 (pp/n).write_bytes((pub/n).read_bytes())
# Verify figure bytes, markdown links and HTML images in final copies.
class Check(HTMLParser):
 def __init__(self):super().__init__();self.img=[];self.links=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='img':self.img.append(a['src'])
  if t=='a':self.links.append(a['href'])
for folder,num in [(final,5),(pp,1)]:
 md=(folder/'TECHNICAL_REPORT_JA.md').read_text()
 for path in re.findall(r'!\[[^\]]+\]\(([^)]+)\)',md):assert (folder/path).is_file()
 x=Check();x.feed((folder/'TECHNICAL_REPORT_JA.html').read_text());assert len(x.img)==num and len(x.links)==4
 for v in x.img:Image.open(BytesIO(base64.b64decode(v.split(',',1)[1]))).verify()
print('PASS report revision only; no GIS recalc; HTML image verification 5 private/1 public; public Markdown SVG link valid')
