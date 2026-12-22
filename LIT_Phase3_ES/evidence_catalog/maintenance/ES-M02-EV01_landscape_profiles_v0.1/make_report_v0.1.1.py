import pandas as pd,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from pathlib import Path
import json,html,base64,hashlib
from html.parser import HTMLParser
D=Path(__file__).resolve().parent;P=D/'private';U=D/'public';F=P/'figures';F.mkdir(exist_ok=True)
p=pd.read_csv(P/'GH50_PROFILE_PRIVATE.csv').set_index('class_code')
r=pd.read_csv(P/'CLASS_METRICS_PRIVATE.csv')
s=pd.read_csv(P/'FUNCTION_BASIS_PRIVATE.csv')
cfg=json.loads((D/'config.json').read_text())
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
if Path(font).exists():
 fm.fontManager.addfont(font)
 plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
plt.rcParams.update({'axes.unicode_minus':False,'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','axes.facecolor':'#f8faf9'})
codes=p.index.tolist(); y=np.arange(len(codes)); names=[str(i)+' '+p.loc[i,'label'] for i in codes]
colors=['#5A7793' if c in (1,2,91,92) else '#B88649' if c in (11,12,60) else '#428366' if c in (30,71,72) else '#7BA6B1' if c==40 else '#BE9A52' if c in (21,22,50,80) else '#905E8F' for c in codes]
def bars(ax,v,title,unit,labels=False):
 v=np.asarray(v,dtype=float); ok=np.isfinite(v)
 ax.barh(y[ok],v[ok],color=np.array(colors)[ok],height=.65)
 ax.scatter(np.zeros((~ok).sum()),y[~ok],marker='x',c='#858585',s=22,clip_on=False)
 ax.set_title(title,loc='left',fontweight='bold',fontsize=11);ax.set_xlabel(unit,fontsize=10)
 ax.set_yticks(y,labels=names if labels else [str(c) for c in codes]);ax.invert_yaxis();ax.grid(axis='x',alpha=.2)
 ax.set_axisbelow(True);ax.set_xlim(left=0)
def save(fig,name):
 fig.savefig(F/name,dpi=155,bbox_inches='tight',facecolor='white');plt.close(fig)
fig,ax=plt.subplots(1,3,figsize=(15,7.2),layout='constrained')
bars(ax[0],p.price_proxy_raw_m2/1e4,'土地価格代理単価','万 raw値 / m²（単位仮定）',True)
bars(ax[1],p.carbon_tC_ha,'炭素ストック','t-C / 土地ha')
bars(ax[2],p.absorption_tCO2_ha_year,'森林年間吸収（符号反転表示）','t-CO2 / 土地ha・年')
fig.suptitle('図1｜経済的価値・自然資本の分布（GH50候補）',fontsize=16,fontweight='bold');save(fig,'01_stock_profiles_PRIVATE.png')

fig,axs=plt.subplots(2,3,figsize=(17,13),layout='constrained')
for k,(col,title,unit,fac) in enumerate([
('forest_income_JPY_ha_year','林業生産代理（2024）','円 / 土地ha・年',1),
('paddy_JPY_ha_year','水田生産代理（2015）','万円 / 土地ha・年',1e4),
('field_legacy_JPY_ha_year','畑作・旧藤沢係数（参考のみ）','万円 / 土地ha・年',1e4),
('GH_JPY_ha_year','施設農業の標準仮説','万円 / 土地ha・年',1e4),
('commerce_JPY_ha_year','商業売上代理（A07）','百万円 / 土地ha・年',1e6),
('industry_JPY_ha_year','工業出荷代理（A07）','百万円 / 土地ha・年',1e6)]):
 bars(axs.flat[k],p[col]/fac,title,unit,k%3==0)
fig.suptitle('図2｜生産性の機能別プロフィール（単位・対象・年度は同一でない）',fontsize=17,fontweight='bold')
save(fig,'02_production_profiles_PRIVATE.png')

b=s[s.series=='GH50_polygon'].set_index('class_code')
fig,axs=plt.subplots(2,3,figsize=(17,13),layout='constrained')
for k,(col,label) in enumerate([('forest_share','森林対象面積'),('paddy_share','水田対象面積'),('field_legacy_area_share','畑作旧分母（重複未確定）'),('GH_AB_footprint_share','GH A/B有効フットプリント'),('commerce_area_share','商業対象面積'),('industry_area_share','工業対象面積')]):
 bars(axs.flat[k],b[col]*100,label,'対象面積 / 景観土地面積 (%)',k%3==0)
fig.suptitle('図3｜生産と環境評価の分母（非排他的、合計しない）',fontsize=17,fontweight='bold')
save(fig,'03_function_basis_PRIVATE.png')

fig,ax=plt.subplots(1,3,figsize=(15,7.3),layout='constrained')
bars(ax[0],p.households_alloc_ha,'面積均等配分世帯数','世帯代理 / 土地ha',True)
bars(ax[1],p.electric_CO2_supported_t_ha_year,'電力CO2（対象範囲だけ）','t-CO2 / 土地ha・年')
bars(ax[2],p.EN04_coverage*100,'EN04原単位適用率','対象GFA中の適用GFA (%)')
fig.suptitle('図4｜環境負荷：推定の割付と欠測を明示（GH50候補）',fontsize=16,fontweight='bold')
save(fig,'04_environment_support_PRIVATE.png')

g=r[r.metric_key=='PR04_GH_standard'].groupby('series').value.sum()
t=r[(r.metric_key=='PR04_GH_standard')&(r.profile_id==160)].set_index('series')
g50='GH50_polygon';g75='GH75_polygon'
fig,ax=plt.subplots(1,3,figsize=(12,4.2),layout='constrained')
for a,vals,title,unit in [(ax[0],t.area_ha,'施設農業クラス面積','ha'),(ax[1],t.eligible_quantity/t.area_ha/1e4*100,'クラス内GH A/B面積率','%'),(ax[2],t.value/g*100,'全GH生産代理のうち160に入る比率','%')]:
 vals=vals.reindex([g50,g75]);bars_=a.bar(['GH50','GH75'],vals,color=['#628F7D','#AB79A3']);a.bar_label(bars_,fmt='%.1f',padding=3);a.set_ylim(0,max(vals)*1.22);a.set_title(title,fontsize=11,fontweight='bold');a.set_ylabel(unit);a.grid(axis='y',alpha=.2)
fig.suptitle('図5｜施設農業：純度と捕捉範囲のトレードオフ（精度評価ではない）',fontsize=15,fontweight='bold')
save(fig,'05_GH_sensitivity_PRIVATE.png')
# Numeric statements with machine-computed sources.
rr=r[r.series.eq(g50)]; val=lambda k:rr[rr.metric_key.eq(k)].set_index('profile_id').value
forest=[30,71,72]; facility=[11,12,60]
forest_area=p.loc[forest,'area_ha'].sum()/p.area_ha.sum()*100
forest_st=val('EN01').loc[forest].sum()/val('EN01').sum()*100
facility_area=p.loc[facility,'area_ha'].sum()/p.area_ha.sum()*100
comm=val('PR05_Municipal2015').loc[facility].sum()/val('PR05_Municipal2015').sum()*100
ind=val('PR06_Municipal2015').loc[facility].sum()/val('PR06_Municipal2015').sum()*100
landp=p.price_proxy_raw_m2; frac40=val('EN01').loc[40]/val('EN01').sum()*100
ef=rr[rr.metric_key.eq('EN04_ElectricCO2_median')].set_index('profile_id')
gh=rr[rr.metric_key.eq('PR04_GH_standard')].set_index('profile_id')
hh=val('EN03_Households2015')
gh75=r[(r.series==g75)&(r.profile_id==160)&(r.metric_key=='EN04_ElectricCO2_median')].iloc[0]
findings=[
('EV01-F01','施設系への生産代理の集中',f'11・12・60は面積{facility_area:.1f}%で、商業売上代理の{comm:.1f}%、工業出荷代理の{ind:.1f}%を占める。大型施設12は工業代理面積当たりが最大。','A07地域別係数×H27用途分母との対応が主因。実売上・実出荷、利益率、労働生産性ではない。','独立施設用途・事業所/統計の対象差を点検。施設12/11/60から反例を選ぶ。'),
('EV01-F02','自然資本ストックと地価代理の非一致',f'30・71・72は面積{forest_area:.1f}%で炭素ストック代理の{forest_st:.1f}%を占める。斜面樹林71は{p.loc[71,"carbon_tC_ha"]:.1f} t-C/ha、住宅92は{p.loc[92,"carbon_tC_ha"]:.2f} t-C/ha。地価代理は71が{landp[71]:,.0f}、92が{landp[92]:,.0f} raw値/m²。','森林・水田面積に係数を掛けた計算結果。価格単位仮定、71は公式由来面積比41%程度。市場価値による自然資本の貨幣評価や開発効果ではない。','独立森林・水田判読、路線価距離・出典差を層別に確認。'),
('EV01-F03','低地水田の環境機能は森林とは別',f'40の炭素ストック代理は{p.loc[40,"carbon_tC_ha"]:.1f} t-C/ha、全体の{frac40:.1f}%。森林年間吸収代理はほぼゼロ。水田2015生産代理は{p.loc[40,"paddy_JPY_ha_year"]/1e4:.1f}万円/ha年。','EN01は森林・水田、EN02は森林のみ。吸収対象外をゼロ観測と読むことは不可。水田CH4・土壌変化・水管理はここでは測っていない。','水田専用の環境機能は後日知識台帳で検討。現行指標を水田GHG総評価としない。'),
('EV01-F04','施設農業分類の機能的分離',f'160のGH50面積{t.loc[g50,"area_ha"]:.2f}ha、GH A/B面積率{t.loc[g50,"eligible_quantity"]/t.loc[g50,"area_ha"]/100:.1f}%。GH標準生産代理の{t.loc[g50,"value"]/g[g50]*100:.1f}%を捕捉。GH75では面積{t.loc[g75,"area_ha"]:.2f}ha、面積率{t.loc[g75,"eligible_quantity"]/t.loc[g75,"area_ha"]/100:.1f}%、捕捉{t.loc[g75,"value"]/g[g75]*100:.1f}%。','同じGHフットプリントを閾値別分類と生産計算に使うため自己整合性。GH75がより正確という結論ではない。','独立GH A/B/C現地/画像判読。取りこぼしと混入を評価し目的別に閾値を選ぶ。'),
('EV01-F05','施設農業の環境負荷は未評価に近い',f'160のEN04適用GFAは{ef.loc[160,"covered_quantity"]:.2f}m²/対象{ef.loc[160,"eligible_quantity"]:,.0f}m²（{ef.loc[160,"coverage_ratio"]*100:.4f}%）。GH75では数値対象なし。','低電力CO2は環境効率ではなく原単位適用不足。全燃料CO2欠測。','施設農業専用エネルギー分母と原単位の必要性を知識課題に追加。今回は再計算しない。'),
('EV01-F06','住宅CO2の割付限界',f'面積配分世帯は92で{p.loc[92,"households_alloc_ha"]:.1f}世帯/haだが、森林3型にも全配分世帯の{hh.loc[forest].sum()/hh.sum()*100:.1f}%、低地水田40に{hh[40]:.1f}世帯代理、施設農業160に{hh[160]:.1f}世帯代理が割付。','国勢調査小地域内の均等面積配分。住宅があることを示さない。Z03の再現は分類単位での正確性とは別。','建物/住宅用途の参照で空間割付妥当性調査。現時点のGH class比較は注意扱い。'),
('EV01-F07','畑作系の内部差と統計境界',f'旧畑作値の土地ha当たりは21が{p.loc[21,"field_legacy_JPY_ha_year"]/1e4:.1f}万円、50が{p.loc[50,"field_legacy_JPY_ha_year"]/1e4:.1f}万円、80が{p.loc[80,"field_legacy_JPY_ha_year"]/1e4:.1f}万円。ただし21の係数適用率は{rr[(rr.metric_key=="PR03_FieldLegacy")&(rr.profile_id==21)].coverage_ratio.iloc[0]*100:.1f}%。','旧藤沢係数の条件付結果。非施設残差はHOLD。GH生産と合算不可。','畑作類の現況作付・施設混在・市町別分母を独立点検。'),
('EV01-F08','混合景観の機能的異質性',f'91農住混合の商業代理は{p.loc[91,"commerce_JPY_ha_year"]/1e6:.1f}百万円/ha年、92住宅集積は{p.loc[92,"commerce_JPY_ha_year"]/1e6:.1f}百万円/ha年。60は商工業とも高くEN04適用率{p.loc[60,"EN04_coverage"]*100:.1f}%。','分類名は土地機能の純粋カテゴリではない。用途混在・面積比・立地を内訳として説明する必要がある。','EV02で同型ポリゴンを高低・異常抽出。分類名の妥当性は独立参照を介して評価。')]
pd.DataFrame(findings,columns=['finding_id','theme','observed_diagnostic','interpretation_limit','next_verification']).to_csv(P/'KNOWLEDGE_FINDINGS_PRIVATE.csv',index=False)
profile_text={
1:'谷戸集落の農地・住宅・小規模施設の混在。経済代理も環境代理も中間で、土地用途の複合性を点検。',
2:'住宅系だが起伏地に伴う樹林参加がある。工業・商業代理はゼロでなく、名称だけで用途純度は決められない。',
11:'価格代理が高く商工業の集積、道路と施設の立地関係を検証。エネルギーは部分適用。',
12:'商業・工業の土地ha当たり代理が最大。H27工業対象面積と大型施設の有無が主因。GHクラスとの分離を検証。',
21:'旧畑生産代理が最も高い。PR03非施設残差未解決のため参考。低いEN04代理を低負荷と断定しない。',
22:'畑作集積21より商工業代理と地価代理が高い。施設・道路との混在による差を検証。',
30:'高い森林面積率と炭素ストック、吸収。市場価値との差を示すが価格出典の差に注意。',
40:'水田生産が卓越。水田由来炭素ストックが大きい一方、森林吸収対象ではない。',
50:'旧畑作生産に加え水田・森林の参加。畑作と植生混合の内訳を読む。',
60:'商工業・住宅が同居する機能混合型。部分電力CO2の高さと面積・適用率を分けて検証。',
71:'炭素ストック・森林吸収代理が最も高い。路線価の公式由来面積比が低めで価格差は要照合。',
72:'炭素ストック・森林吸収は30/71より低いが高水準。農地混在の分母が説明候補。',
80:'面積最大の型。旧畑作・施設住宅・樹林が混在し、個別機能の総量寄与を読む。',
91:'住宅集積92より商業代理が高い。農住混合という見た目と商業用途参加を照合。',
92:'地価代理・面積配分世帯密度が高い。EN03は実住宅配分でなく、商工業混在も独立確認。',
160:'施設農業の生産機能が際立つがEN04はほぼ未計算。低負荷や高効率は未証明。'
}
pd.DataFrame([{'class_code':c,'label':p.loc[c,'label'],'interpretation':profile_text[c],'status':'DIAGNOSTIC_HYPOTHESIS'} for c in codes]).to_csv(P/'CLASS_INTERPRETATIONS_PRIVATE.csv',index=False)
header='''# ES-M02-EV01 v0.1 景観16型の機能的プロフィール
2026-12-22｜評価検証第1工程｜診断・解釈であり科学的受入ではない

## 目的と方法
計算を凍結し、DM01 v2.0で検索したA05/A06/A07/A08保存済み成果だけを参照。GH50とGH75は各々のポリゴンIDで16景観へ集約し別系列を保持。A06旧集計は再利用し、A07商工業・A08家庭配分・電力CO2を既存値の集計として追加。GH50を説明用主系列としGH75を感度に置く（採否ではない）。2系列×16型×36指標・シナリオ=1,152行、92技術チェック合格。上流計算、原単位修正、GIS再処理はなし。

土地ha当たり値は景観全体の面積で割る。原単位適用範囲は別記し、値/適用量も保存。NULLは欠測・非適用を識別し、0置換しない。価格はraw代理（単位仮定）、EC02は固定率5%仮説と3/7%感度、PR03旧値は参考・非加算、PR04はGH-A/Bの3仮説。PR05/06は売上/出荷代理で付加価値・純収益ではない。EN01森林/水田のストック、EN02森林年間吸収、EN03均等配分家庭CO2、EN04部分電力と対象GFAを区別する。年次は2015土地利用、2017景観、各係数年など混在し時間変化ではない。

## 検証の意味
「期待した分類名と計算された機能が一致する」だけでは独立精度を証明しない。原単位×分母から必然的に得られる関係、計算から示唆される空間構造、独立証拠で検証が必要な関係を区別する。経済性・生産性・環境性の合算、総合点、因果的な開発トレードオフ、外部Nexus評価は行わない。
'''
private_sections=[('検証で得られた8つの知識候補',findings)]
private_md=header+'\n## 16景観型の解釈\n'+''.join(f'- **{c} {p.loc[c,"label"]}**：{profile_text[c]}\n' for c in codes)+'\n## 知識候補・限界・次の照合\n'+''.join(f'### {i} {theme}\n{obs}\n\n限界：{lim}\n\n次：{nxt}\n\n' for i,theme,obs,lim,nxt in findings)
imgs=sorted(F.glob('*.png'))
private_md+='\n## 図版\n'+''.join(f'![{f.stem}](figures/{f.name})\n\n' for f in imgs)
private_md+='\n## 次の工程\nEV02は同一景観内の高低・異常をポリゴンで比較する。独立参照を先に設計し、代表群と反例群を選ぶ。分類閾値・原単位・計算は今回更新しない。HTML静的図版・内部リンクを確認、実ブラウザは未確認。\n'
(P/'TECHNICAL_REPORT_JA.md').write_text(private_md)
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="260" viewBox="0 0 960 260"><rect width="960" height="260" fill="#f5f8f6"/><g font-family="sans-serif" fill="#24433b"><text x="25" y="35" font-size="23" font-weight="bold">EV01 | From calculated results to landscape knowledge</text><g fill="#deece5" stroke="#678f7e"><rect x="25" y="65" width="270" height="140" rx="12"/><rect x="345" y="65" width="270" height="140" rx="12"/><rect x="665" y="65" width="270" height="140" rx="12"/></g><g font-size="18" font-weight="bold"><text x="42" y="96">Frozen results</text><text x="362" y="96">Class profiles</text><text x="682" y="96">Knowledge candidates</text></g><g font-size="14"><text x="42" y="125">A06 baseline; A07/A08 update</text><text x="42" y="152">Separate GH50 / GH75</text><text x="42" y="178">No upstream recalculation</text><text x="362" y="125">16 classes × 36 metric rows</text><text x="362" y="152">Land intensity + coverage</text><text x="362" y="178">No aggregate score</text><text x="682" y="125">Observed model structure</text><text x="682" y="152">Limits and dependencies</text><text x="682" y="178">Independent verification next</text></g><path d="M301 135H337l-10-7m10 7-10 7M621 135H657l-10-7m10 7-10 7" stroke="#678f7e" stroke-width="3" fill="none"/><text x="25" y="238" font-size="15">Interpretation does not confer scientific approval or prove land-use causal effects.</text></g></svg>'''
(U/'knowledge_flow.svg').write_text(svg)
public_md=header+'\n## 知識候補（非公開実数はPrivate報告）\n'+''.join(f'### {i} {theme}\n限界：{lim}\n\n次の照合：{nxt}\n\n' for i,theme,obs,lim,nxt in findings)+'\n![検証の流れ](knowledge_flow.svg)\n\n実ブラウザ表示は未確認。\n'
(U/'TECHNICAL_REPORT_JA.md').write_text(public_md)
public_find=[dict(finding_id=i,theme=t,interpretation_limit=lim,next_verification=nxt,status='DIAGNOSTIC_HYPOTHESIS') for i,t,o,lim,nxt in findings]
pd.DataFrame(public_find).to_csv(U/'KNOWLEDGE_CANDIDATES.csv',index=False)
def embed(f):
 mime='image/svg+xml' if f.suffix=='.svg' else 'image/png'
 return '<figure><img src="data:'+mime+';base64,'+base64.b64encode(f.read_bytes()).decode()+'" alt="'+html.escape(f.stem)+'"><figcaption>'+html.escape(f.name)+'</figcaption></figure>'
def esc(x):return html.escape(str(x))
for is_private in [True,False]:
 out=P if is_private else U; figs=imgs if is_private else [U/'knowledge_flow.svg']
 intro=''.join('<p>'+esc(line)+'</p>' for line in header.splitlines() if line and not line.startswith('#'))
 body='<h2 id="method">目的・方法</h2>'+intro+'<h2 id="findings">8つの知識候補</h2>'
 for i,theme,obs,lim,nxt in findings:
  body+='<section><h3>'+esc(i+' '+theme)+'</h3>'+('<p>'+esc(obs)+'</p>' if is_private else '')+'<p><strong>限界：</strong>'+esc(lim)+'</p><p><strong>次の照合：</strong>'+esc(nxt)+'</p></section>'
 if is_private:
  body+='<h2 id="profiles">16型の機能的プロフィール</h2><table><thead><tr><th>景観型</th><th>面積 ha</th><th>路線価 raw値/m²</th><th>炭素 t-C/ha</th><th>EN04適用率</th><th>解釈</th></tr></thead><tbody>'
  for c in codes:
   x=p.loc[c];body+=f'<tr><td>{c} {esc(x.label)}</td><td>{x.area_ha:.2f}</td><td>{x.price_proxy_raw_m2:,.0f}</td><td>{x.carbon_tC_ha:.2f}</td><td>{x.EN04_coverage*100:.2f}%</td><td>{esc(profile_text[c])}</td></tr>'
  body+='</tbody></table>'
 body+='<h2 id="figures">図版</h2>'+''.join(embed(f) for f in figs)+'<p>図中の×は非適用または欠測、値のゼロではない。静的検証済み、実ブラウザ未確認。</p>'
 page='<!doctype html><html lang="ja"><meta charset="utf-8"><title>ES-M02-EV01 景観の素顔</title><style>body{font:16px/1.7 system-ui,sans-serif;max-width:1360px;margin:32px auto;padding:0 20px;color:#17382e}h1,h2,h3{color:#20563f}section{border-left:4px solid #a1bfae;padding-left:16px;margin:22px 0}table{width:100%;border-collapse:collapse}td,th{border:1px solid #d4e1d8;padding:8px;vertical-align:top}th{background:#dcebe1}tr:nth-child(even){background:#f5f8f5}img{width:100%;height:auto}figure{margin:22px 0}figcaption{color:#506b5b}nav a{color:#20563f;margin-right:20px}</style><h1>EV01｜景観16型の機能的プロフィール</h1><nav><a href="#method">方法</a><a href="#findings">知識候補</a>'+('<a href="#profiles">16型</a>' if is_private else '')+'<a href="#figures">図版</a></nav>'+body+'</html>'
 (out/'TECHNICAL_REPORT_JA.html').write_text(page)
 class Parser(HTMLParser):
  def __init__(self):super().__init__();self.ids=set();self.href=[];self.img=[]
  def handle_starttag(self,tag,attrs):
   a=dict(attrs)
   if 'id' in a:self.ids.add(a['id'])
   if tag=='a':self.href.append(a['href'])
   if tag=='img':self.img.append(a['src'])
 par=Parser();par.feed(page);assert all(h[1:] in par.ids for h in par.href)
 assert [base64.b64decode(s.split(',',1)[1]) for s in par.img]==[f.read_bytes() for f in figs]
 for f in figs: assert f.exists()
print('PASS 5 private PNG figures / 1 public concept SVG, exact HTML embed and internal anchors; 8 knowledge hypotheses; browser NOT VERIFIED')
