from pathlib import Path
import json,csv,html,base64,hashlib,sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.colors import ListedColormap,BoundaryNorm
from osgeo import gdal
from html.parser import HTMLParser
plt.rcParams['font.family']='Noto Sans CJK JP'
plt.rcParams['axes.unicode_minus']=False
gdal.UseExceptions()
root=Path(sys.argv[1]);cfg=json.loads((root/'config.json').read_text());out=Path(cfg['output']);pub=root/'public';pub.mkdir(exist_ok=False);figs=out/'figures';figs.mkdir(exist_ok=False)
s=json.loads((out/'summary_PRIVATE.json').read_text());m=s['metrics'];cases=s['scenarios'];byid={r['scenario']:r for r in cases}
labels=['森林','水田（2015）','畑（旧）','施設農業（標準）','商業（旧）','工業（旧）']
ids=['PR01_Forest2024','PR02_Paddy2015','PR03_FieldLegacy','PR04_GH_standard','PR05_CommerceLegacy','PR06_IndustryLegacy']
colors=['#41765a','#5786a6','#d0a23b','#20897f','#c26765','#786994']
def save(fig,name):
 fig.savefig(figs/name,dpi=150,bbox_inches='tight',facecolor='white');plt.close(fig)
# 1 Quantity / applicability coverage
fig,ax=plt.subplots(figsize=(9,4.2));ar=np.array([byid[i]['eligible_m2']/1e4 for i in ids]);covered=np.array([byid[i]['covered_m2']/1e4 for i in ids]);y=np.arange(6)
ax.barh(y,covered,color=colors,label='暫定係数がある面積');ax.barh(y,ar-covered,left=covered,color='#d9d9d9',label='係数なし・適用保留の面積');ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlabel('ha');ax.set_title('PRの対象面積と係数カバレッジ（用途別）');ax.set_xlim(0,max(ar)*1.25)
for yy,a,b in zip(y,ar,covered):ax.text(a+3,yy,f'{b:.2f} / {a:.2f} ha',va='center',fontsize=9)
ax.legend(loc='lower right',frameon=False);ax.spines[['right','top']].set_visible(False);save(fig,'quantity_coverage_PRIVATE.png')
# 2 Paddy vs GH scenarios, no shared comparison across incompatible units beyond separate panels
fig,axs=plt.subplots(1,2,figsize=(10,4.3))
for ax,sel,names,title,col in [(axs[0],['PR02_Paddy2015','PR02_Paddy2024'],['2015','2024'],'水田：同じH27対象面積','#5786a6'),(axs[1],['PR04_GH_low','PR04_GH_standard','PR04_GH_high'],['低位','標準','高位'],'施設農業：GH-A/Bのみ','#20897f')]:
 vals=[byid[i]['conditional_JPY_year']/1e8 for i in sel];bars=ax.bar(names,vals,color=col);ax.bar_label(bars,fmt='%.2f',padding=3);ax.set_ylim(0,max(vals)*1.25);ax.set_ylabel('億円/年（条件付き）');ax.set_title(title);ax.spines[['right','top']].set_visible(False)
fig.suptitle('年度・仮説係数の感度（実測生産額ではない）');fig.tight_layout();save(fig,'agriculture_sensitivity_PRIVATE.png')
# 3 Maps, functional coverage and annual independent selected indicator maps
rd=gdal.Open(str(out/'PR_denominator_and_proxy_PRIVATE.tif'));a=rd.ReadAsArray();ld=gdal.Open(cfg['inputs']['landuse']);lu=ld.ReadAsArray();zd=gdal.Open(cfg['inputs']['zones']);zone=zd.ReadAsArray()
valid=a[0]!=-9999;fm=np.zeros(lu.shape,dtype=np.int32)
for i,key in enumerate(['PR-01','PR-02','PR-03','PR-05','PR-06'],1):fm[np.isin(lu,cfg['functional_codes'][key])]=i
fm[lu==21300]=6;fm[np.isin(lu,[22000,22001,22002])]=7;fm=np.ma.masked_where(~valid,fm)
fig,ax=plt.subplots(1,2,figsize=(12,5.8))
cmap=ListedColormap(['#eeeeee',colors[0],colors[1],colors[2],colors[4],colors[5],'#9b7197','#bbd8c8'])
ax[0].imshow(fm,cmap=cmap,vmin=0,vmax=7,interpolation='nearest');ax[0].set_title('H27の実用途（施設・文教を区別）')
from matplotlib.patches import Patch
ax[0].legend(handles=[Patch(facecolor=x,label=y) for x,y in zip(cmap.colors,['その他/未分類','山林','田','畑','商業','工業','文教・厚生','農業施設用地'])],loc='upper center',bbox_to_anchor=(.5,-.01),ncol=3,fontsize=8,frameon=False)
im=ax[1].imshow(np.ma.masked_where((a[6]<=0)|~valid,a[6]),cmap='YlGnBu',vmin=0,vmax=100,interpolation='nearest');ax[1].set_title('GH-A/Bの候補屋根面積 ㎡/10mセル')
fig.colorbar(im,ax=ax[1],fraction=.045,pad=.03,label='㎡');ax[1].imshow(np.ma.masked_where(~valid,np.ones_like(lu)),cmap=ListedColormap(['#888888']),alpha=.12)
for q in ax:q.axis('off')
fig.tight_layout();save(fig,'functional_and_GH_PRIVATE.png')
# 4 landscape functional mix. actual area for all H27 center classes; use codes from registered legend.
r=list(csv.DictReader(open(out/'H27_Fine15_function_crosswalk_PRIVATE.csv',encoding='utf-8-sig')))
cls=sorted({int(x['Fine15_code']) for x in r});cs={int(x['Fine15_code']):x['Fine15_label'] for x in r};groups=[('山林',[10300,10400]),('田',[10101,10102]),('畑',[10201,10202]),('商業',[20700]),('工業',[21500,21600]),('文教・厚生',[21300]),('その他',[])];gg=np.zeros((len(groups),len(cls)))
for x in r:
 i=next((j for j,(_,v) in enumerate(groups) if int(x['H27_code']) in v),len(groups)-1);gg[i,cls.index(int(x['Fine15_code']))]+=float(x['non_GH_m2'])/1e4
# explicit GH category using reused area
fig,ax=plt.subplots(figsize=(10,7));left=np.zeros(len(cls));ccol=[colors[0],colors[1],colors[2],colors[4],colors[5],'#af88b5','#dddddd']
for i,(name,_) in enumerate(groups):ax.barh(np.arange(len(cls)),gg[i],left=left,label=name,color=ccol[i]);left+=gg[i]
ax.set_yticks(np.arange(len(cls)),[f'{i} {cs[i]}' for i in cls],fontsize=9);ax.invert_yaxis();ax.set_xlabel('ha（GH被覆差引後・H27土地利用）');ax.set_title('形態景観の中に複数の生産用途がある');ax.legend(ncol=4,loc='upper center',bbox_to_anchor=(.5,-.08),frameon=False);ax.spines[['right','top']].set_visible(False);fig.tight_layout();save(fig,'functional_mix_PRIVATE.png')
# public conceptual figure, designed with simple original SVG (no spatial/monetary values).
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="0 0 900 300"><rect width="900" height="300" fill="#fff"/><g font-family="sans-serif" font-size="18" text-anchor="middle" fill="#253943"><rect x="15" y="25" width="260" height="72" rx="9" fill="#e9f2e8" stroke="#58866a"/><text x="145" y="54">H27 actual land-use</text><text x="145" y="78">existing 10 m reference</text><rect x="320" y="25" width="260" height="72" rx="9" fill="#def0ee" stroke="#20897f"/><text x="450" y="54">GH AB / ABC</text><text x="450" y="78">existing fractional areas</text><rect x="625" y="25" width="260" height="72" rx="9" fill="#f3eddf" stroke="#bf9342"/><text x="755" y="54">Coefficient register</text><text x="755" y="78">denominator + status gates</text><path d="M145 97 V123 H450 M450 97 V123 M755 97 V123 H450 M450 123 V148" fill="none" stroke="#69818b" stroke-width="2"/><rect x="235" y="148" width="430" height="56" rx="9" fill="#eff3f5" stroke="#69818b"/><text x="450" y="181">Area × applicable coefficient (scenario only)</text><path d="M450 204 V223 H225 V245 M450 223 H675 V245" fill="none" stroke="#69818b" stroke-width="2"/><rect x="75" y="245" width="300" height="42" rx="7" fill="#edf2f8" stroke="#7294b0"/><text x="225" y="272">Z03 × 16 landscape types</text><rect x="525" y="245" width="300" height="42" rx="7" fill="#edf2f8" stroke="#7294b0"/><text x="675" y="272">Existing homogeneous polygons</text></g></svg>'''
(pub/'PR_workflow.svg').write_text(svg)
sources={'H27凡例':'https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C08_fujisawa_landuse/research/C08_H27_Display_Legend.md','既存H27監査':'https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/ae/AE4d/AE4d0/README.md','係数台帳':'https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv','K19監査':'https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-K19_BASELINE_AUDIT_CLOSEOUT_20261221.md','A02既存manifest':'https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json'}
sections=[]
def P(x):sections.append(('p',x))
def H(x):sections.append(('h',x))
def T(headers,rows):sections.append(('t',(headers,rows)))
def F(fn,cap):sections.append(('f',(fn,cap)))
H('1. 既存資産の再利用と用途面積')
P('ES-M02-A03 v0.1-diagnostic。A02のGH面積・景観・既存ポリゴンIDをバイト照合して再利用。C11 H27土地利用既存10mラスタ（167,114有効セル、131欠測）も再利用。新規処理はH27原ポリゴン12,198件を使った市町所属中心画素の判定と用途別面積・係数適用のみ。H27有効セルのうち167,102で市町一意、12は重複のため市町別係数を与えない。EC再計算、土地利用ラスタ再生成、分類・ポリゴン作り直しなし。')
P('森林=10300/10400、田=10101/10102、畑=10201/10202、商業=20700のみ、工業=21500/21600。文教厚生21300や混合商業20300/21100は一律生産係数を適用しない。H27農業施設用地220xx全域をGHとみなさない。GH-ABC候補面積をH27中心セル面積から差引き、GH-A/Bのみを別の暫定生産分母にする。これは時点差のある同一セル内の面積記帳であり、H27原図形との厳密な交差面積ではない。')
F('functional_and_GH_PRIVATE.png','図1 H27用途とGH-A/B面積。灰色部は非対象または未分類。')
F('functional_mix_PRIVATE.png','図2 15形態景観内のH27用途面積（GH-ABC面積差引後）。施設農業は独立計量。')
H('2. 9つの条件付き評価（正式採用なし）')
rows=[]
for r in cases:rows.append([r['scenario'],f"{r['eligible_m2']/1e4:,.3f}",f"{r['covered_m2']/1e4:,.3f}",f"{r['conditional_JPY_year']/1e8:,.5f}",r['status']])
T(['シナリオ','対象 ha','係数あり ha','億円/年 条件付き','状態'],rows)
P('PR-01 2024県平均は木材生産の狭い尺度（森林の総価値を示さない）。PR-02 2015市町別係数を基準候補とし、2024年係数はH27の同面積を固定した感度である。名目価格・単収・統計条件を分離していないため実際の経年生産変化ではない。PR-03旧藤沢値は施設生産額との重複可能性が残る。PR-05/06旧藤沢値は旧年度の敷地面積分母・対象範囲とH27用途の整合未確認。藤沢部分のみ値を表示し他市町は欠測。売上・出荷額は付加価値や収益ではない。各指標や年次を合算しない。')
P('PR-04はK19で未再現の3係数を本番ゲートでは停止したまま、低位1950・標準3070・高位4400円/㎡/年を明示的な仮説シナリオとして別計算。AB19.8824haのみ、C増分1.6925haは算入しない。屋根面積であり栽培実面積ではない。GH全体の分類候補21.57496haと異なる。')
F('quantity_coverage_PRIVATE.png','図3 暫定係数あり／なし面積の区別。係数ありは正式承認を意味しない。')
F('agriculture_sensitivity_PRIVATE.png','図4 水田の年次係数と施設農業の仮説の別々の感度。')
H('3. 二系列の検証と次作業')
P('全9シナリオについてZ03、Z03×16按分、景観16、GH50ポリゴン、GH75ポリゴン、市町の6集計経路で面積・係数あり面積・条件付き値の総量が一致。GH50/75は別代替案、加算しない。ポリゴンの形態クラスと実際の機能用途を別属性に保持する。H27市町ラスタ・12バンド機能面積/条件付き値ラスタの回読一致。入力SHA不変。')
P('次回：PR-03/05/06の4市町及び対象年度、公式統計の分子分母を再照合し、GH低中高の実証根拠を審査する。ENに向けて同じ用途面積基盤を利用し、世帯・延床面積は別数量で扱う。分類GH50/75・4近傍の正式承認は従前通り保留。')
H('4. 原典・所在')
for n,url in sources.items():sections.append(('l',(n,url)))
def render(sec,folder,base,title):
 md=['# '+title,''];body=[]
 for tag,o in sec:
  if tag=='h':md.extend(['## '+o,'']);body.append('<h2>'+html.escape(o)+'</h2>')
  elif tag=='p':md.extend([o,'']);body.append('<p>'+html.escape(o)+'</p>')
  elif tag=='t':
   hs,rs=o;md.extend(['| '+' | '.join(hs)+' |','|'+'|'.join(['---']*len(hs))+'|']+['| '+' | '.join(row)+' |' for row in rs]+[''])
   body.append('<div class="table"><table><thead><tr>'+''.join('<th>'+html.escape(x)+'</th>' for x in hs)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(x)+'</td>' for x in row)+'</tr>' for row in rs)+'</tbody></table></div>')
  elif tag=='f':
   fn,cap=o;path=base/fn;mime='image/svg+xml' if fn.endswith('.svg') else 'image/png';rel=path.relative_to(folder);md.extend([f'![{cap}]({rel})','',cap,'']);body.append(f'<figure><img alt="{html.escape(cap)}" src="data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"><figcaption>{html.escape(cap)}</figcaption></figure>')
  elif tag=='l':
   n,url=o;md.append(f'- [{n}]({url})');body.append(f'<p><a href="{html.escape(url)}">{html.escape(n)}</a></p>')
 css='body{font-family:system-ui,sans-serif;color:#20313b;background:#f6f8f8;margin:0}main{max-width:1080px;margin:0 auto;padding:36px;background:white}h1{font-size:2rem;line-height:1.35}h2{border-left:5px solid #20897f;padding-left:12px;margin-top:2rem}p{line-height:1.8}figure{margin:24px 0}img{max-width:100%;height:auto;display:block;margin:auto}figcaption{font-size:.9rem;color:#4c5e66;margin:8px 0}.table{overflow:auto}table{border-collapse:collapse;width:100%;font-size:.85rem}th,td{padding:8px;border:1px solid #d9e2e4;text-align:left}th{background:#e8f2f0}a{color:#176c7e}'
 (folder/'TECHNICAL_REPORT_JA.md').write_text('\n'.join(md)+'\n')
 (folder/'TECHNICAL_REPORT_JA.html').write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><style>{css}</style></head><body><main><h1>{html.escape(title)}</h1>'+''.join(body)+'</main></body></html>')
 class Checker(HTMLParser):
  def __init__(self):super().__init__();self.images=0;self.links=[]
  def handle_starttag(self,t,a):
   d=dict(a)
   if t=='img':
    mime,b=d['src'].split(',',1);raw=base64.b64decode(b,validate=True);assert raw.startswith(b'\x89PNG') or raw.startswith(b'<svg');self.images+=1
   if t=='a':self.links.append(d['href'])
 check=Checker();check.feed((folder/'TECHNICAL_REPORT_JA.html').read_text());assert check.images==sum(t=='f' for t,_ in sec);assert check.links==list(sources.values());return {'embedded_images':check.images,'source_links':len(check.links),'static':'PASS','browser':'HOLD Chromium executable unavailable'}
private=render(sections,out,figs,'ES-M02-A03 v0.1 生産性評価：用途面積・条件付き試算（非公開）')
pubsections=[('h','1. 再利用と評価方法'),('p','既存A02の面積とポリゴンID、C11 H27土地利用10m参照を再利用。H27市町所属の一意判定を新規実行。167,245有効格子中167,114でH27参照あり、131欠測。H27既知の市町重複12格子は市町係数を付与せず。'),('f',('PR_workflow.svg','図1 同一格子からの用途別分母と並列評価。')),('h','2. 暫定係数ゲート'),('p','PR-01/02は県・市町別の既存候補。PR-03/05/06は藤沢のみ旧係数による条件付き診断、他市町は欠測。PR-04はK19の保留を維持し、AB施設面積に対する3仮説を別試算。GH-Cは保留。実測収益・付加価値と解釈せず、異なる年度・指標の金額を合算しない。'),('h','3. 検証と保留'),('p','9シナリオの6集計経路で面積・係数カバー面積・条件付き値が一致。入力SHA不変、GISラスタ回読一致。正式採用なし。非公開図版・数値・GISはLibraryへ保管。既存地価・景観区分を変更しない。価格原単位の新承認なし。'),('h','4. 原典')]+[('l',(n,u)) for n,u in sources.items()]
public=render(pubsections,pub,pub,'ES-M02-A03 v0.1 生産性診断：公開方法・検証')
val=json.loads((out/'validation.json').read_text());val['reports']={'private':private,'public':public};(out/'validation.json').write_text(json.dumps(val,indent=2,ensure_ascii=False)+'\n')
(pub/'SUMMARY.json').write_text(json.dumps({'stage':cfg['stage'],'version':cfg['version'],'scenarios':len(cases),'validation':val,'coverage':{k:m[k] for k in ['valid_cells','H27_known_cells','H27_missing_cells','H27_unique_city_in_known_cells','H27_city_overlap_known_cells','H27_city_missing_known_cells','counts_by_series']},'formal_approval':False,'private_values':'not published'},indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'private':private,'public':public},ensure_ascii=False))
