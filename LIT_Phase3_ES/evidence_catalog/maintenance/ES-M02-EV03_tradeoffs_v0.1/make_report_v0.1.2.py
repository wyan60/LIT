from pathlib import Path
import base64,html,json,re,hashlib
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter
D=Path(__file__).resolve().parent;P=D/'private';U=D/'public';F=P/'figures'
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
font_manager.fontManager.addfont(font);plt.rcParams['font.family']=font_manager.FontProperties(fname=font).get_name();plt.rcParams['axes.unicode_minus']=False
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white'})
c=pd.read_csv(P/'CLASS_COMPARISON_PRIVATE.csv');a=pd.read_csv(P/'ASSOCIATIONS_PRIVATE.csv');d=pd.read_csv(P/'FUNCTION_DECOMPOSITION_PRIVATE.csv');s=pd.read_csv(P/'SECONDARY_SUPPORT_PRIVATE.csv')
g=c[c.series=='GH50_polygon'].set_index('class_code'); codes=list(g.index); core=['price','forest_income','paddy_output','GH_output','commerce','industry','carbon','uptake']
labels={'price':'地価代理','forest_income':'林業生産代理','paddy_output':'水田生産代理','GH_output':'施設農業生産代理','commerce':'商業販売代理','industry':'工業出荷代理','carbon':'炭素ストック','uptake':'年間吸収（現行）'}
short={'price':'地価','forest_income':'林業','paddy_output':'水田','GH_output':'施設農','commerce':'商業','industry':'工業','carbon':'炭素蓄積','uptake':'年間吸収'}
def get(x,y,scope,series='GH50_polygon'):
 r=a[(a.series==series)&(a.scope==scope)&(((a.x==x)&(a.y==y))|((a.x==y)&(a.y==x)))]
 assert len(r)==1
 return float(r.rho.iloc[0])
def save(fig,name):fig.savefig(F/name,dpi=160,bbox_inches='tight',pad_inches=.18);plt.close(fig)
def fmt(v,dec=2):return f'{v:,.{dec}f}'
# Figure 1 multi-scale relationship matrices
fig,axs=plt.subplots(1,3,figsize=(17,6.2),layout='constrained')
for ax,scope,t in zip(axs,['class_equal','polygon_pooled','polygon_within_class'],['16景観型（型ごと等重み）','7,255ポリゴン（面積加重）','同型内順位（面積加重）']):
 mat=np.eye(8)
 for i,x in enumerate(core):
  for j,y in enumerate(core):
   if i!=j:mat[i,j]=get(x,y,scope)
 im=ax.imshow(mat,vmin=-1,vmax=1,cmap='RdBu_r')
 ax.set_xticks(range(8),[short[k] for k in core],rotation=50,ha='right');ax.set_yticks(range(8),[short[k] for k in core]);ax.set_title(t,fontweight='bold')
 for i in range(8):
  for j in range(8):ax.text(j,i,f'{mat[i,j]:.2f}',ha='center',va='center',fontsize=9,color='white' if abs(mat[i,j])>.62 else '#222')
fig.colorbar(im,ax=axs,shrink=.75,label='順位相関（因果・独立精度ではない）');fig.suptitle('GH50：集計尺度を変えた相関構造',fontweight='bold',fontsize=16);save(fig,'01_multiscale_matrix_PRIVATE.png')
# Figure 2 focused sensitivity with both series
key=[('price','carbon'),('price','uptake'),('GH_output','carbon'),('commerce','carbon'),('industry','carbon'),('paddy_output','carbon'),('carbon','uptake'),('carbon','forest_income'),('commerce','industry')]
fig,axs=plt.subplots(1,2,figsize=(15,6.7),sharey=True,layout='constrained'); yp=np.arange(len(key))
styles=[('class_equal','型間（等重み）','#1c6484','o'),('class_area_weighted','型間（面積加重）','#5889a0','s'),('polygon_pooled','ポリゴン全体','#b28c3a','^'),('polygon_within_class','同型内','#29856e','D')]
for ax,series in zip(axs,['GH50_polygon','GH75_polygon']):
 for j,(scope,l,col,marker) in enumerate(styles):
  ax.scatter([get(x,y,scope,series) for x,y in key],yp+(j-1.5)*.16,s=55,c=col,marker=marker,label=l,edgecolor='white',linewidth=.45)
 ax.axvline(0,c='#777',lw=1);ax.set_xlim(-1.04,1.04);ax.set_xticks([-1,-.5,0,.5,1]);ax.grid(axis='x',alpha=.25);ax.set_title(series.replace('_polygon',''));ax.set_xlabel('順位相関')
ax=axs[0];ax.set_yticks(yp,[short[x]+' × '+short[y] for x,y in key]);ax.invert_yaxis();axs[1].legend(loc='upper center',bbox_to_anchor=(0.5,-.13),ncol=2,fontsize=9,frameon=False)
fig.suptitle('型間関係は、同じ型の内部でも成立するか',fontweight='bold',fontsize=16);save(fig,'02_scale_sensitivity_PRIVATE.png')
# Figure 3 four real-value class scatters; only focus codes labelled; all classes shown and code table in report.
fig,axs=plt.subplots(2,2,figsize=(12,9),layout='constrained')
group={k:('#2b7a56' if k in [30,71,72] else '#528bb5' if k==40 else '#c99b38' if k in [21,22,50,80,160] else '#a75e56') for k in codes}
panels=[('price','carbon',1e4,1,'地価代理（万raw値/m²・単位仮定）','炭素ストック（t-C/ha）',[30,40,71,72,80,92]),('paddy_output','carbon',1e4,1,'水田生産代理（万円/ha/年）','炭素ストック（t-C/ha）',[30,40,71,72,80]),('GH_output','carbon',1e4,1,'施設農業生産代理（万円/ha/年）','炭素ストック（t-C/ha）',[30,40,71,72,80,160]),('commerce','industry',1e8,1e8,'商業販売代理（億円/ha/年）','工業出荷代理（億円/ha/年）',[11,12,22,60,91,92])]
for ax,(x,y,xs,ys,xlab,ylab,focus) in zip(axs.flat,panels):
 ax.scatter(g[x]/xs,g[y]/ys,s=20+g.area_ha*.38,c=[group[k] for k in codes],alpha=.85,edgecolors='white',linewidth=.7)
 for k in focus:
  xx=g.loc[k,x]/xs;yy=g.loc[k,y]/ys
  offset=(5,5) if k not in [30,71,72,91] else ({30:(7,-10),71:(-15,7),72:(7,2),91:(5,-12)}[k])
  ax.annotate(str(k),(xx,yy),xytext=offset,textcoords='offset points',fontsize=10)
 ax.set_xlabel(xlab);ax.set_ylabel(ylab);ax.grid(alpha=.23);ax.margins(.12)
 ax.set_title(labels[x]+' と '+labels[y])
from matplotlib.lines import Line2D
axs[1,1].legend(handles=[Line2D([0],[0],marker='o',color='w',markerfacecolor=co,markersize=8,label=lab) for co,lab in [('#2b7a56','樹林系'),('#528bb5','低地水田系'),('#c99b38','畑作・施設農業系'),('#a75e56','集落・住宅・施設系')]],loc='upper left',fontsize=9,frameon=False)
fig.suptitle('景観型ごとの実数値比較（GH50・点の大きさは型面積に応じる）',fontsize=15,fontweight='bold');save(fig,'03_class_tradeoffs_PRIVATE.png')
# Figure 4 stock-flow distinctions and support
focus=[30,71,72,40,21,80,92,160]; names=[f'{k} {g.loc[k,"label"]}' for k in focus]
fig,axs=plt.subplots(1,3,figsize=(14.5,5.8),sharey=True,layout='constrained')
for ax,k,t,xl,div,col in zip(axs,['carbon','uptake','paddy_output'],['ストック','吸収フロー','生産フロー（水田）'],['t-C/ha','t-CO2/ha/年','万円/ha/年'],[1,1,1e4],['#317c59','#5f97af','#bf9851']):
 ax.barh(np.arange(len(focus)),g.loc[focus,k]/div,color=col);ax.set_yticks(np.arange(len(focus)),names);ax.set_title(t);ax.set_xlabel(xl);ax.grid(axis='x',alpha=.23)
axs[0].invert_yaxis();fig.suptitle('異なるストックとフローを分けて見る（GH50）',fontweight='bold',fontsize=16);save(fig,'04_stock_flow_PRIVATE.png')
fig,axs=plt.subplots(1,2,figsize=(14.5,8.2),sharey=True,layout='constrained')
for ax,k,t in zip(axs,['field_legacy','electric_CO2'],['旧畑作の係数適用率','事業系電力CO2の対象床面積適用率']):
 for j,series in enumerate(['GH50_polygon','GH75_polygon']):
  z=s[(s.series==series)&(s.metric==k)].set_index('class_code').reindex(codes)
  ax.barh(np.arange(len(codes))+(j-.5)*.32,z.coverage*100,height=.29,label=series.replace('_polygon',''),color=['#477f85','#a58eb2'][j])
 ax.set_yticks(np.arange(len(codes)),[f'{k} {g.loc[k,"label"]}' for k in codes]);ax.set_title(t);ax.set_xlabel('対象面積に対する適用率 (%)');ax.set_xlim(0,100);ax.grid(axis='x',alpha=.25);ax.legend(loc='lower right')
axs[0].invert_yaxis();fig.suptitle('部分推定を低い生産・排出と解釈してはいけない',fontweight='bold',fontsize=16);save(fig,'05_support_limits_PRIVATE.png')
# Figure 6 exact factors, rate not newly estimated
fig,axs=plt.subplots(1,3,figsize=(14.8,4.9),layout='constrained')
for ax,k,title,div in zip(axs,['GH_output','commerce','industry'],['施設農業','商業','工業'],[1e4,1e8,1e8]):
 z=d[(d.series=='GH50_polygon')&(d.metric==k)&(d.covered_m2>0)]
 ax.scatter(z.covered_share*100,z.value_per_land_ha/div,c=[group[i] for i in z.class_code],s=52,edgecolors='white')
 for r in z.nlargest(1 if k=='GH_output' else 3,'covered_share').itertuples():ax.annotate(str(r.class_code),(r.covered_share*100,r.value_per_land_ha/div),xytext=(5,4),textcoords='offset points')
 ax.set_title(title);ax.set_xlabel('土地面積に占める計算対象 (%)');ax.set_ylabel('万円/ha/年' if k=='GH_output' else '億円/ha/年');ax.grid(alpha=.25);ax.margins(.12)
fig.suptitle('土地当たりの生産代理は、対象面積率と適用原単位の積',fontweight='bold',fontsize=15);save(fig,'06_driver_decomposition_PRIVATE.png')
# Findings: values computed from read-only data, avoid treating association as causal.
r1=get('price','carbon','class_equal'); r2=get('price','carbon','polygon_pooled'); r3=get('price','carbon','polygon_within_class'); r4=get('price','carbon','polygon_official_within_class')
FIND=[
('EV03-F01','経済性と炭素ストックの負の関係は主に景観型間で明瞭',f'地価×炭素ストック順位相関：型間 {r1:.3f}、全ポリゴン {r2:.3f}、同型内 {r3:.3f}、公式由来面積100%のみの同型内 {r4:.3f}。価格由来限定後も同型内で弱い。','景観構成・立地・地価代理の共変動。用途変更で価格が増える、炭素が失われるという因果推定ではない。'),
('EV03-F02','施設農業・商工業と炭素蓄積：型間の負関係を個別地点に外挿しない',f'施設農業×炭素 型間 {get("GH_output","carbon","class_equal"):.3f}、同型内 {get("GH_output","carbon","polygon_within_class"):.3f}。商業×炭素 {get("commerce","carbon","class_equal"):.3f}→{get("commerce","carbon","polygon_within_class"):.3f}、工業×炭素 {get("industry","carbon","class_equal"):.3f}→{get("industry","carbon","polygon_within_class"):.3f}。','対象面積・同一係数の構造、ゼロ寄与を含む順位比較。個々の共存実態や転換効果は別証拠を要する。'),
('EV03-F03','水田では生産と炭素蓄積が両立するプロフィール',f'低地水田系40：生産 {g.loc[40,"paddy_output"]/1e4:.1f}万円/ha/年、炭素 {g.loc[40,"carbon"]:.1f} t-C/ha、年間吸収 {g.loc[40,"uptake"]:.6f} t-CO₂/ha/年。樹林主体30：炭素 {g.loc[30,"carbon"]:.1f}、年間吸収 {g.loc[30,"uptake"]:.3f}。','水田の年間吸収がほぼないのは現行原単位・評価対象の設定による。水田そのもののGHGフラックス実測がゼロという意味ではない。'),
('EV03-F04','樹林のストックと吸収・林業フローの相乗的プロフィール',f'炭素×年間吸収：型間 {get("carbon","uptake","class_equal"):.3f}、同型内 {get("carbon","uptake","polygon_within_class"):.3f}。炭素×林業：型間 {get("carbon","forest_income","class_equal"):.3f}、同型内 {get("carbon","forest_income","polygon_within_class"):.3f}。','共通の森林面積分母/原単位から生じる構造的な正関係。独立観測による相乗効果の実証ではない。林業年額は再生・伐採量を測定しない。'),
('EV03-F05','商工業の共集積と機能別生産性',f'商業×工業：型間 {get("commerce","industry","class_equal"):.3f}、同型内 {get("commerce","industry","polygon_within_class"):.3f}。大型施設12：商業 {g.loc[12,"commerce"]/1e8:.2f}億円/ha/年、工業 {g.loc[12,"industry"]/1e8:.2f}億円/ha/年、対象面積率 {g.loc[12,"commerce_area_share"]*100:.1f}%／{g.loc[12,"industry_area_share"]*100:.1f}%。','市町別原単位では商業＞工業だが、全土地面積当たりは構成が支配する。販売額と出荷額は付加価値ではなく合算しない。'),
('EV03-F06','部分適用による見かけの環境性を排除',f'施設農業型160の事業系電力GFA適用率 {g.loc[160,"electric_CO2_coverage"]*100:.4f}%。旧畑作も全型で部分適用。','未適用はゼロでない。全燃料CO₂、設備・暖房、実世帯、施設農業・露地残差は未確定。125m改善は保留。'),
('EV03-F07','ストック・フロー循環の持続可能性は現状データだけでは判定できない','地代5%は価格の同じ情報を再表現。森林年吸収は年次推定フローであり、ストック維持のための還元・再生・過剰取出しを計測していない。','再投資/自然回復、減耗・劣化、管理取出し、年次ストック変化を別勘定で確認する必要。地域外はNexus段階。')
]
pd.DataFrame(FIND,columns=['id','knowledge_candidate','private_evidence','limitation']).to_csv(P/'KNOWLEDGE_FINDINGS_PRIVATE.csv',index=False)
pd.DataFrame([(i,t,l) for i,t,e,l in FIND],columns=['id','knowledge_candidate','limitation']).to_csv(U/'KNOWLEDGE_CANDIDATES.csv',index=False)
# Simple original conceptual graphic, no private data.
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="850" height="290" viewBox="0 0 850 290"><rect width="850" height="290" fill="#fff"/><g font-family="sans-serif" font-size="17" text-anchor="middle"><rect x="25" y="37" width="250" height="80" rx="9" fill="#e0efe7" stroke="#357451"/><text x="150" y="68">Stock</text><text x="150" y="94">natural / land capital</text><rect x="310" y="37" width="250" height="80" rx="9" fill="#e2edf4" stroke="#477c94"/><text x="435" y="68">Flow</text><text x="435" y="94">regeneration / production</text><rect x="595" y="37" width="230" height="80" rx="9" fill="#f6ece0" stroke="#9a7344"/><text x="710" y="68">Use / withdrawal</text><text x="710" y="94">not observed as a total</text><path d="M275 77H310 M560 77H595" stroke="#334" stroke-width="3" marker-end="url(#a)"/><path d="M435 117V155H210V117" fill="none" stroke="#357451" stroke-width="3" marker-end="url(#a)"/><text x="290" y="179" fill="#357451">return / reinvestment</text><path d="M710 117V223H85V117" fill="none" stroke="#a05245" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#a)"/><text x="480" y="246" fill="#a05245">overshoot / degradation: not quantified</text><text x="425" y="279" fill="#555" font-size="13">Conceptual only — no stock change or external Nexus inferred.</text></g><defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#455"/></marker></defs></svg>'''
(U/'stock_flow_cycle.svg').write_text(svg)
(F/'stock_flow_cycle.svg').write_text(svg)
header="""# ES-M02-EV03 v0.1 — トレードオフ・相乗効果とストック／フロー
2026-12-22｜EV01/EV02凍結資産の再利用｜診断・非承認

## 方法
EV01の32型プロフィール、EV02の14,519ポリゴンと18対照事例を版・ハッシュで固定。両GH系列を別処理し、GH50主系列、GH75感度。地価代理、林業・水田・施設農業・商業販売・工業出荷代理、炭素ストック・年間吸収の8指標を相互に比較。旧畑作・世帯CO₂・事業系電力・地代5%は別扱い。生産フローは全土地ha当たりの既存計算対象寄与、対象面積率×対象面積当たり既存比率に分解する。売上と出荷額を合算しない。異なる単位の指標の合成点、純便益、価格単位確定、外部Nexusは行わない。

景観型間は16型を等重みとするSpearman順位相関、および型面積加重の中順位相関。ポリゴンは面積加重の中順位相関を全体と型内順位（各型で重み付き中順位・中心化後にプール）で比較。地価のみ、公式由来面積100%の部分集合でも感度点検。計算対象面積ゼロで評価値が空のとき、加算勘定上の寄与のみ構造的ゼロとする（機能の実在を断定しない）。正の対象面積で欠測は空のまま。旧畑作と事業系電力は部分適用があるため主相関から除外した。世帯排出も小地域面積均等配分の制約から主相関に入れない。

相関にはゼロの同順位、共有原単位、面積構成、空間的依存を含む。型内比較も因果推定や独立検証ではない。相関の大小は比較のための記述量、検定・採否閾値・政策評価ではない。

"""
private=header+'## 比較結果・知識候補\n\n'+''.join(f'### {i} {t}\n{e}\n\n限界：{l}\n\n' for i,t,e,l in FIND)
private+='## 16景観型のコードと主指標（GH50）\n\n|コード|景観型|土地 ha|地価 raw/m²|炭素 t-C/ha|年間吸収 t-CO₂/ha/年|\n|---|---|---:|---:|---:|---:|\n'+''.join(f'|{i}|{r.label}|{r.area_ha:.2f}|{r.price:,.0f}|{r.carbon:.2f}|{r.uptake:.4f}|\n' for i,r in g.iterrows())
private+='\n## 図版\n\n'
for pic in sorted(F.glob('*.png')):private+=f'![{pic.stem}](figures/{pic.name})\n\n'
private+='![ストックとフローの循環概念](figures/stock_flow_cycle.svg)\n\n## 循環の評価と検証状態\n既存の計算値だけでは自然資本の年次増減・取出し・維持への還元を実証できない。年次観測と管理・再生勘定を将来照合する。ストックと異単位フローを差し引かない。地域外の供給・需要はNexus時に扱う。393機械チェック、6グラフと循環概念図の静的埋め込みと原本一致を確認。独立資料による精度・科学的受入、実ブラウザ表示は未確認。125m・分類・原単位・地価・上流計算は凍結。\n'
pub=header+'## 知識候補\n\n'+''.join(f'### {i} {t}\n限界：{l}\n\n' for i,t,e,l in FIND)+'\n![循環の概念図](stock_flow_cycle.svg)\n\n詳細数値、GIS地点、図表は非公開Library。独立精度検証・実ブラウザ未確認。上流計算を凍結したまま、全検証後に人間が見直し方針を決定する。\n'
(P/'TECHNICAL_REPORT_JA.md').write_text(private);(U/'TECHNICAL_REPORT_JA.md').write_text(pub)
# Markdown -> embedded HTML; avoid external assets; render native tables using markdown package if present
from html.parser import HTMLParser
def simple_md(md):
 parts=[]; tab=[]
 def flush():
  if tab:
   parts.append('<table><thead><tr>'+''.join('<th>'+html.escape(x)+'</th>' for x in tab[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(x)+'</td>' for x in rr)+'</tr>' for rr in tab[2:])+'</tbody></table>');tab.clear()
 for line in md.splitlines():
  if line.startswith('|'): tab.append(line.strip('|').split('|'));continue
  flush()
  if not line:continue
  if line.startswith('#'):
   level=len(line)-len(line.lstrip('#'));parts.append(f'<h{level}>'+html.escape(line[level:].strip())+f'</h{level}>')
  elif line.startswith('!['):
   mo=re.fullmatch(r'!\[([^]]*)\]\(([^)]*)\)',line);assert mo;parts.append('<figure><img alt="'+html.escape(mo[1],quote=True)+'" src="'+html.escape(mo[2],quote=True)+'"></figure>')
  else:parts.append('<p>'+html.escape(line)+'</p>')
 flush()
 return ''.join(parts)
def render(md,root,fn):
 out=simple_md(md)
 for path in re.findall(r'src="([^"]+)"',out):
  src=root/path; ext=src.suffix; raw=src.read_bytes(); mime='image/svg+xml' if ext=='.svg' else 'image/png'
  out=out.replace(f'src="{path}"',f'src="data:{mime};base64,{base64.b64encode(raw).decode()}"')
 body='<!doctype html><html lang="ja"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ES-M02-EV03</title><style>body{font-family:system-ui,"Noto Sans CJK JP",sans-serif;max-width:1160px;margin:36px auto;color:#22312e;padding:0 24px;line-height:1.65}h1{font-size:1.85rem;line-height:1.35;border-bottom:3px solid #427e67;padding-bottom:12px}h2{border-left:5px solid #427e67;padding-left:12px;margin:32px 0 14px}h3{font-size:1.09rem;color:#22614e}img{max-width:100%;height:auto;border:1px solid #dde3df}table{border-collapse:collapse;width:100%;font-size:.95rem}th,td{border-bottom:1px solid #dde3df;padding:7px 10px}th{background:#e9f2ec;text-align:left}p{max-width:106ch}</style></head><body>'+out+'</body></html>'
 fn.write_text(body)
 imgs=re.findall(r'<img[^>]+src="data:[^;]+;base64,([^"]+)"',body)
 raw=sorted(hashlib.sha256(base64.b64decode(i)).hexdigest() for i in imgs)
 expected=sorted(hashlib.sha256(x.read_bytes()).hexdigest() for x in (sorted(F.glob('*.png'))+[F/'stock_flow_cycle.svg'] if root==P else [U/'stock_flow_cycle.svg']))
 assert raw==expected
 for anchor in re.findall(r'href="#([^"]+)"',body):assert f'id="{anchor}"' in body
 return len(imgs)
n=render(private,P,P/'TECHNICAL_REPORT_JA.html');k=render(pub,U,U/'TECHNICAL_REPORT_JA.html')
print(f'PASS {n} private figures and {k} public SVG exact embedded bytes; HTML links checked; 7 knowledge candidates')
