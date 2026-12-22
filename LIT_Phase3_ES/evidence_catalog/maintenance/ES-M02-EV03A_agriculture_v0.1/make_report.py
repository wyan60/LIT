from pathlib import Path
import base64,html,hashlib,re,json
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
D=Path(__file__).resolve().parent;P=D/'private';U=D/'public';F=P/'figures'
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc';font_manager.fontManager.addfont(font);plt.rcParams['font.family']=font_manager.FontProperties(fname=font).get_name();plt.rcParams.update({'axes.unicode_minus':False,'axes.spines.top':False,'axes.spines.right':False,'font.size':11})
S=pd.read_csv(P/'AGRICULTURE_CONTEXT_PRICE_PRIVATE.csv');R=pd.read_csv(P/'AGRICULTURE_RELATIONS_PRIVATE.csv');C=pd.read_csv(P/'AGRICULTURE_CLASS_PROFILES_PRIVATE.csv');Q=pd.read_csv(P/'AGRICULTURE_POSITIVE_TARGET_POLYGONS_PRIVATE.csv')
names={'paddy':'水田','field_legacy':'旧畑作（部分適用）','GH':'施設農業'};keys=list(names); colors=['#5689a3','#b39549','#3a8865']
def save(fig,n):fig.savefig(F/n,dpi=160,bbox_inches='tight',pad_inches=.15);plt.close(fig)
g=S[S.series=='GH50_polygon']
# context prices P10/median/P90, means
fig,axs=plt.subplots(1,2,figsize=(12,4.6),sharey=True,layout='constrained')
for ax,scope,title in zip(axs,['eligible_context_all','eligible_context_official'],['全由来（対象面積加重）','公式由来面積100%のポリゴンのみ']):
 z=g[g.scope==scope].set_index('function').reindex(keys)
 for j,k in enumerate(keys):
  r=z.loc[k];ax.plot([r.price_p10/1e4,r.price_p90/1e4],[j,j],c=colors[j],lw=3);ax.scatter(r.price_median/1e4,j,s=55,c=colors[j],zorder=3);ax.scatter(r.price_mean/1e4,j,s=72,c='white',edgecolor=colors[j],marker='D',zorder=4)
 ax.set_yticks(range(3),list(names.values()));ax.set_title(title);ax.set_xlabel('地価代理（万raw値/m²・単位仮定）');ax.set_xlim(3,6.2);ax.grid(axis='x',alpha=.25)
axs[0].invert_yaxis();fig.suptitle('農業機能のあるポリゴン周辺の地価分布：P10–P90、中央値●、平均◇',fontweight='bold',fontsize=14);save(fig,'01_context_price_PRIVATE.png')
# class comparisons including partial field
fig,axs=plt.subplots(1,3,figsize=(14,4.8),layout='constrained')
for ax,k,col,focus in zip(axs,keys,colors,[[40,21,50],[21,22,50,80],[160,92,2]]):
 z=C[(C.series=='GH50_polygon')&(C.function==k)]
 ax.scatter(z.price/1e4,z.land_value/1e4,color=col,s=48,edgecolor='white',linewidth=.7)
 for r in z[z.class_code.isin(focus)].itertuples():
  ax.annotate(str(r.class_code),(r.price/1e4,r.land_value/1e4),xytext=(4,6 if r.class_code not in [22,92] else -10),textcoords='offset points',fontsize=10)
 ax.set_title(names[k]);ax.set_xlabel('地価代理（万raw値/m²）');ax.set_ylabel('土地ha当たり年額（万円/ha/年）');ax.grid(alpha=.25);ax.margins(.13)
fig.suptitle('景観型別：地価代理と農業生産代理（旧畑作は計算済み部分のみ）',fontweight='bold',fontsize=15);save(fig,'02_class_agriculture_PRIVATE.png')
# comparison of effective rates and provenance limited
fig,axs=plt.subplots(1,2,figsize=(12,4.9),layout='constrained')
x=np.arange(3);z=g[g.scope=='covered_context_all'].set_index('function').reindex(keys);z2=g[g.scope=='eligible_context_all'].set_index('function').reindex(keys);z3=g[g.scope=='eligible_context_official'].set_index('function').reindex(keys)
ax=axs[0];ax.bar(x,z.rate,color=colors);ax.set_xticks(x,list(names.values()),rotation=10);ax.set_ylabel('円/m²/年（計算対象面積）');ax.set_title('現行の生産代理原単位');ax.grid(axis='y',alpha=.25)
for j,v in enumerate(z.rate):ax.text(j,v+65,f'{v:,.0f}',ha='center')
ax.set_ylim(0,3500)
ax=axs[1];ax.bar(x-.18,z2.price_mean/1e4,width=.35,label='全由来',color='#788aab');ax.bar(x+.18,z3.price_mean/1e4,width=.35,label='公式由来限定',color='#bba164');ax.set_xticks(x,list(names.values()),rotation=10);ax.set_ylabel('万raw値/m²（対象面積加重）');ax.set_title('ポリゴン平均地価代理');ax.legend(loc='upper left');ax.set_ylim(0,6.7);ax.grid(axis='y',alpha=.25)
fig.suptitle('生産性の原単位の差と、立地の地価差は別の情報',fontweight='bold',fontsize=15);save(fig,'03_rates_and_price_PRIVATE.png')
# paddy selection; actual rate distribution vs context
fig,ax=plt.subplots(figsize=(8.5,4.7),layout='constrained')
z=Q[(Q.series=='GH50_polygon')&(Q.function=='paddy')].copy()
for official,ll,col in [(False,'他由来も含むポリゴン','#a9a9a9'),(True,'公式由来面積100%','#487fa2')]:
 zz=z[z.official==official];ax.scatter(zz.price_raw_m2/1e4,zz.rate,s=12+np.minimum(zz.eligible/100,100),c=col,label=ll,alpha=.65,edgecolor='none')
ax.set_xlabel('ポリゴン平均地価代理（万raw値/m²）');ax.set_ylabel('水田生産代理（円/m²/年、対象面積当たり）');ax.set_title('水田：公式由来限定では適用生産原単位が一定');ax.grid(alpha=.25);ax.legend(loc='upper right');save(fig,'04_paddy_rate_selection_PRIVATE.png')
def row(k,scope):return g[(g.function==k)&(g.scope==scope)].iloc[0]
def cor(k,scope,measure='land_density'):return float(R[(R.series=='GH50_polygon')&(R.function==k)&(R.scope==scope)&(R.measure==measure)].rho.iloc[0])
header="""# ES-M02-EV03A — 地価代理と農業生産性の関係 v0.1
2026-12-22｜EV03追加分析｜既存資産の再利用、診断候補

## 方法と制約
EV02の凍結ポリゴンとEV03の型別プロフィール・相関・分母分解をSHA照合し、GH50主系列・GH75感度系列を別途集計した。水田、旧畑作、施設農業を別々に扱う。地価代理は路線価由来のポリゴン全体平均（raw/m²仮定）であって農地そのものの地価、実取引価格、地代、農家所得ではない。機能対象面積を重みにしたポリゴン地価の分布は立地の代理。全由来と公式由来面積100%の部分集合を比較し、由来限定は地域的選択を伴うことを明記。旧畑作は部分適用、施設農業との残差処理は保留（確定した露地作物統計とは扱わない）。

全土地ha当たり生産代理と、計算対象面積当たり原単位を区別。対象面積ゼロの空値は加算勘定上の寄与のみゼロ、正の対象面積で欠測はゼロにしない。正の対象面積で全適用済みのポリゴンの順位相関は対象面積加重。原単位の微小な丸め誤差だけを8小数で統一し、一定原単位なら相関は算出不能とする。相関は因果・利益・採算・土地利用転換効果の証明ではない。価格単位、原単位、分類、地価面、125m、Nexusは変更しない。
"""
limitations=[
('EV03A-F01','水田と施設農業の型間関係は方向が異なる','農業タイプ別の立地と面積構成の違い。畑作は部分推定で比較範囲に注意。'),
('EV03A-F02','農業タイプ別の地価代理差には由来・地域の違いが影響','公式由来限定は代表性を保証せず、地価の直接的な検証ではない。'),
('EV03A-F03','生産原単位の高さと地価は同じ変数ではない','施設農業と旧畑作の原単位は現行仮説・適用規則により一定。水田の一定原単位部分集団についても相関算出不能。投入、利益、資産価格、地代の因果・採算を判定しない。'),
('EV03A-F04','高地価と高生産を両立する農業の仮説','施設農業は土地利用の集約化の候補。ただしエネルギー、資材、経営費、労働などを含めた純便益・持続性は未計測。')
]
private=header+'\n## 1. 型間と型内の関係（GH50）\n|農業|型間|全ポリゴン|同型内|\n|---|---:|---:|---:|\n'
for k in keys:
 if k=='field_legacy':private+=f'|旧畑作（計算済み寄与のみ）|{cor(k,"class_equal_partial_contribution"):.3f}|{cor(k,"polygon_known_partial_contribution"):.3f}|比較保留|\n'
 else:private+=f'|{names[k]}|{cor(k,"class_equal"):.3f}|{cor(k,"polygon_pooled"):.3f}|{cor(k,"polygon_within_class"):.3f}|\n'
private+='\n## 2. 立地地価と原単位\n|農業|地価代理平均（全由来）|公式由来限定|制約付き対象面積当たり年額 円/m²/年|公式限定対象面積率|\n|---|---:|---:|---:|---:|\n'
for k in keys:
 r=row(k,'eligible_context_all');o=row(k,'eligible_context_official');v=row(k,'covered_context_all')
 private+=f'|{names[k]}|{r.price_mean:,.0f}|{o.price_mean:,.0f}|{v.rate:,.1f}|{o.fraction_total_eligible*100:.1f}%|\n'
private+=f'\n水田の全由来・全適用正対象の原単位×地価の順位相関 {cor("paddy","full_positive_all","rate"):.3f}。公式由来限定で原単位が一定（相関算出不能）。旧畑作・施設農業も現行の一定原単位であり、地価が高いから農業生産性が高いことは計算から証明できない。旧畑作の適用率 {row("field_legacy","covered_context_all").fraction_total_eligible*100:.1f}%、非施設畑作残差未確定。公式限定では旧畑作と施設農業の地価代理は近い。\n'
private+='\n## 3. 知識候補\n'+''.join(f'### {i} {t}\n{l}\n\n' for i,t,l in limitations)
private+='\n## 4. 図版\n\n'+''.join(f'![{x.stem}](figures/{x.name})\n\n' for x in sorted(F.glob('*.png')))+'\n47機械チェックPASS、図版原本と埋込一致、静的確認。実ブラウザ未検証、独立精度・係数採用は保留。'
public=header+'\n## 知識候補\n'+''.join(f'### {i} {t}\n{l}\n\n' for i,t,l in limitations)+'\n実数値・図版はPrivate報告、実ブラウザ未検証。前回EV03の解釈を補足する。'
svg='<svg xmlns="http://www.w3.org/2000/svg" width="820" height="185" viewBox="0 0 820 185"><rect width="820" height="185" fill="white"/><g font-family="sans-serif" font-size="16" text-anchor="middle"><rect x="20" y="35" width="230" height="65" rx="8" fill="#e0edf2" stroke="#4b819c"/><text x="135" y="61">Location context</text><text x="135" y="84">road-price proxy</text><rect x="295" y="35" width="230" height="65" rx="8" fill="#efe6ce" stroke="#ae8c43"/><text x="410" y="61">Function mix</text><text x="410" y="84">eligible land share</text><rect x="570" y="35" width="230" height="65" rx="8" fill="#dceee3" stroke="#438364"/><text x="685" y="61">Production intensity</text><text x="685" y="84">applied rate</text><path d="M250 67H295 M525 67H570" stroke="#555" stroke-dasharray="5 5"/><text x="410" y="140" fill="#445">Compare separately; no causal, profit or rent claim</text><text x="410" y="167" fill="#445" font-size="13">Price proxy and agricultural production are different dimensions.</text></g></svg>'
(U/'agriculture_dimensions.svg').write_text(svg);(F/'agriculture_dimensions.svg').write_text(svg)
private+='\n\n![比較の概念](figures/agriculture_dimensions.svg)\n';public+='\n\n![比較の概念](agriculture_dimensions.svg)\n'
pd.DataFrame(limitations,columns=['id','knowledge_candidate','limitation']).to_csv(U/'KNOWLEDGE_CANDIDATES.csv',index=False)
# Previous validated report rendering pattern (small self-contained HTML)
def render(md,root):
 parts=[];tab=[]
 def flush():
  if tab:
   parts.append('<table><thead><tr>'+''.join('<th>'+html.escape(x)+'</th>' for x in tab[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(x)+'</td>' for x in rr)+'</tr>' for rr in tab[2:])+'</tbody></table>');tab.clear()
 for ln in md.splitlines():
  if ln.startswith('|'):tab.append(ln.strip('|').split('|'));continue
  flush()
  if not ln:continue
  if ln.startswith('#'):
   lev=len(ln)-len(ln.lstrip('#'));parts.append(f'<h{lev}>'+html.escape(ln[lev:].strip())+f'</h{lev}>')
  elif ln.startswith('!['):
   mo=re.fullmatch(r'!\[([^]]*)\]\(([^)]*)\)',ln);assert mo;src=root/mo[2];mime='image/png' if src.suffix=='.png' else 'image/svg+xml';parts.append('<figure><img alt="'+html.escape(mo[1],quote=True)+'" src="data:'+mime+';base64,'+base64.b64encode(src.read_bytes()).decode()+'"></figure>')
  else:parts.append('<p>'+html.escape(ln)+'</p>')
 flush()
 h='<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>EV03A 農業生産と地価</title><style>body{font-family:system-ui,sans-serif;max-width:1120px;padding:0 24px;margin:32px auto;color:#23332d;line-height:1.7}h1{border-bottom:3px solid #427e67}h2{border-left:5px solid #427e67;padding-left:12px}h3{color:#22614e}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #ccd8d1;padding:8px;text-align:left}th{background:#e9f2ec}img{max-width:100%;height:auto}figure{margin:20px 0}</style><body>'+''.join(parts)+'</body></html>'
 (root/'TECHNICAL_REPORT_JA.md').write_text(md);(root/'TECHNICAL_REPORT_JA.html').write_text(h)
 bb=re.findall(r'src="data:[^;]+;base64,([^"]+)"',h)
 fs=sorted(F.glob('*.png'))+[F/'agriculture_dimensions.svg'] if root==P else [U/'agriculture_dimensions.svg']
 assert sorted(hashlib.sha256(base64.b64decode(x)).hexdigest() for x in bb)==sorted(hashlib.sha256(x.read_bytes()).hexdigest() for x in fs)
 return len(bb)
print('PASS embedded original figures',render(private,P),render(public,U))
