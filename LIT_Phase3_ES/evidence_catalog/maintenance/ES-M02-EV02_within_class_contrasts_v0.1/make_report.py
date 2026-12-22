import pandas as pd,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.font_manager as fm
from pathlib import Path
import html,json,base64,hashlib
from html.parser import HTMLParser
D=Path(__file__).resolve().parent;P=D/'private';U=D/'public';F=P/'figures'
cfg=json.loads((D/'config.json').read_text())
d=pd.read_csv(P/'POLYGON_PROFILES_PRIVATE.csv',low_memory=False);w=pd.read_csv(P/'WITHIN_CLASS_DISTRIBUTIONS_PRIVATE.csv');pairs=pd.read_csv(P/'PAIR_SELECTION_PRIVATE.csv');cases=pd.read_csv(P/'PAIR_CASES_PRIVATE.csv',low_memory=False);ref=pd.read_csv(P/'CASE_H27_COMPOSITION_PRIVATE.csv');qa=json.loads((P/'GIS_QA.json').read_text())
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
if Path(font).exists():fm.fontManager.addfont(font);plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
plt.rcParams.update({'axes.unicode_minus':False,'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
codes=sorted(d.class_code.unique());label={k:d[d.class_code==k].label.iloc[0] for k in codes}
drv={int(k):v for k,v in cfg['primary_driver_by_class'].items()}
names={'forest_share':'森林面積率','industry_share':'工業対象面積率','field_legacy_share':'旧畑作対象面積率','paddy_share':'水田面積率','commerce_share':'商業対象面積率','GH_AB_share':'GH A/B面積率','price_raw_m2':'地価代理単価'}
drows=[]
for (series,k),g in d.groupby(['series','class_code']):
 m=drv[k];a=g.area_m2;v=g[m];assert v.notna().all()
 drows.append(dict(series=series,class_code=k,label=label[k],driver=m,mean_area_weighted_share=(a*v).sum()/a.sum(),land_share_zero_target=a[v==0].sum()/a.sum(),land_share_numeric=a[v.notna()].sum()/a.sum(),n_zero_polygons=int((v==0).sum())))
b=pd.DataFrame(drows);b.to_csv(P/'DRIVER_ABSENCE_SUMMARY_PRIVATE.csv',index=False)
yd=np.arange(len(codes))
def save(fig,name):fig.savefig(F/name,dpi=155,bbox_inches='tight',facecolor='white');plt.close(fig)
def interval(ax,metric_fun,title,axis_label,scale=1,show_label=True):
 for s,shift,c in [('GH50_polygon',-.14,'#477E6C'),('GH75_polygon',.14,'#9467A1')]:
  a=[]
  for k in codes:
   row=w[(w.series==s)&(w.class_code==k)&(w.metric==metric_fun(k))].iloc[0];a.append(row)
  a=pd.DataFrame(a);mid=a.weighted_p50.to_numpy()/scale;lo=a.weighted_p10.to_numpy()/scale;hi=a.weighted_p90.to_numpy()/scale
  ax.errorbar(mid,yd+shift,xerr=np.stack([mid-lo,hi-mid]),fmt='o',ms=4,color=c,capsize=2,lw=1.4,label=s[:4])
 ax.set_yticks(yd,[f'{k} {label[k]}' if show_label else str(k) for k in codes]);ax.invert_yaxis();ax.set_title(title,loc='left',fontweight='bold');ax.set_xlabel(axis_label);ax.grid(axis='x',alpha=.25);ax.legend(loc='lower right',fontsize=9)
fig,axs=plt.subplots(1,2,figsize=(14,8),layout='constrained')
interval(axs[0],lambda _: 'price_raw_m2','地価代理の型内分布','万 raw値/m²（単位仮定）',1e4)
interval(axs[1],lambda k:drv[k],'型ごとに選んだ機能分母の型内分布','土地面積率（0–1）',1,False)
fig.suptitle('面積加重P10–P90と中央値（GH50/GH75は独立系列）',fontsize=16,fontweight='bold')
save(fig,'distribution_intervals_PRIVATE.png')
fig,ax=plt.subplots(figsize=(10,7.4),layout='constrained')
for s,shift,c in [('GH50_polygon',-.18,'#477E6C'),('GH75_polygon',.18,'#9467A1')]:
 a=b[b.series==s].set_index('class_code').reindex(codes)
 ax.barh(yd+shift,a.land_share_zero_target*100,height=.32,color=c,label=s[:4])
ax.set_yticks(yd,[f'{k} {label[k]}｜{names[drv[k]]}' for k in codes]);ax.invert_yaxis();ax.set_xlabel('比較対象の機能分母がゼロのポリゴンに属する面積 / 型全土地面積 (%)');ax.set_title('計算対象面積がゼロのポリゴンの面積割合（分類誤差率ではない）',loc='left',fontweight='bold');ax.grid(axis='x',alpha=.25);ax.legend();save(fig,'functional_absence_PRIVATE.png')
# Private interpretation data, each with explicit source/uncertainty and next independent check.
def row(pair,side):return cases[(cases.pair_id==pair)&(cases.side==side)].iloc[0]
def h27(pid):return '、'.join(f'{r.label} {r.share_of_polygon_cells*100:.1f}%' for r in ref[ref.pid==pid].sort_values('share_of_polygon_cells',ascending=False).itertuples())
def area0(k):
 return b[(b.series=='GH50_polygon')&(b.class_code==k)].land_share_zero_target.iloc[0]*100
def case_text(pair):
 h,l=row(pair,'high'),row(pair,'low')
 return f'GH50 PID {int(h.unit_id)} / {int(l.unit_id)}（面積 {h.area_m2:,.0f} / {l.area_m2:,.0f} m²）、H27：{h27(h.unit_id)} ／ {h27(l.unit_id)}。'
findings=[
('EV02-F01','同じ景観型は同じ機能を意味しない','F92 / P92',case_text('F92')+f' 商業対象率 {row("F92","high").commerce_share*100:.1f}% / 0%、工業対象率 0% / {row("F92","low").industry_share*100:.1f}%。','2017景観の類似性と2015土地用途は異なる。選択極端例であり住宅集積型全体が商工業という意味でない。','独立同時期画像や用地境界、建物用途を点検。景観名のスケール・用途純度を検討。'),
('EV02-F02','価格代理の型内差は景観分類だけでは説明できない','P21 / P92',case_text('P21')+f' 価格代理 {row("P21","high").price_raw_m2:,.0f} / {row("P21","low").price_raw_m2:,.0f} raw値/m²。P92も {row("P92","high").price_raw_m2:,.0f} / {row("P92","low").price_raw_m2:,.0f}、両組は全公式由来面積の同面積対照。','価格差は道路距離・立地・土地利用・年次等の複合結果。土地用途変換の因果効果、実取引価格または価格単位承認ではない。P21/F21とP92/F92は同じ2組を再解釈（追加独立事例ではない）。','路線価原典・道路近接・都市計画・周辺地物を同時点で照合。原単位満たす条件は後工程。'),
('EV02-F03','樹林景観の型名と統計上の森林機能を区別','F30 / F71 / F72',case_text('F30')+f' 30の森林対象率は{row("F30","high").forest_share*100:.1f}% / 0%。森林機能分母0のポリゴンが占める面積は30:{area0(30):.1f}%、71:{area0(71):.1f}%、72:{area0(72):.1f}%。','EN01/02はH27森林/水田分母と原単位に由来する。森林分母がないことは2017樹林不在・炭素ゼロの観測ではない。H27平坦地山林が斜面樹林型に入る例もある。','2015/2017独立判読、地形斜面・樹冠と土地用途範囲を区別。型名/尺度/時点の整合性を点検。'),
('EV02-F04','低地水田系の中には水面・荒地もある','F40',case_text('F40')+f' 水田対象率 {row("F40","high").paddy_share*100:.1f}% / 0%；水田分母0のポリゴンの面積割合{area0(40):.1f}%。','低地景観の空間的類似と水田そのものの用途が同じとは限らない。炭素・生産代理差は原単位・対象設定による。','河川・低地地形・水田・非水田を独立画像/時点で照合。'),
('EV02-F05','大型施設景観には製造以外の機能も存在','F12 / F60',case_text('F12')+f' 工業対象率 100% / 0%。大型施設型12で工業分母0のポリゴン面積は{area0(12):.1f}%。','大型施設＝工場ではない。商業・業務・公共施設などの機能と、施設の形態・規模を区別する。工業出荷代理は原単位×対象面積。','施設用途・事業所情報・建物形状を照合して機能細分が必要か後工程で判断。'),
('EV02-F06','施設農業型のABC候補とA/B計算対象の不一致','F160',case_text('F160')+f' GH A/B分母率 {row("F160","high").GH_AB_share*100:.1f}% / 0%。GH50の160型でA/B分母0ポリゴンが占める面積{area0(160):.1f}%。','160はABC候補、PR04はA/Bのみ。C保留・2015/2017時点差・候補誤分類などを区別し、A/Bゼロを施設農業なし又は誤分類と即断しない。','既存GH候補台帳のB/C及び2015/2017独立画像で照合。GH50/75の閾値・生産性は凍結。'),
('EV02-F07','農住混合型内の商業・工業・樹林の混在','F91',case_text('F91')+f' 商業対象率 {row("F91","high").commerce_share*100:.1f}% / 0%；低側には工業対象率 {row("F91","low").industry_share*100:.1f}%が存在。','景観は形態/空間構成の型であり、農・住・商・工等の機能は異なる。居住便益を直接測っていない現行生産代理で居住価値を判断しない。','EV03で機能構成と指標の関係を明示。独立用途・居住の情報で判読。'),
('EV02-F08','EN03/04は機能の推定範囲が制約されている','F92 / F160',f'F92工業側にも配分世帯 {row("F92","low").allocated_households_per_land_ha:.1f}世帯代理/ha が入る。F160高GH側のEN04適用率 {row("F160","high").GFA_support_ratio*100:.1f}%。','面積均等配分・原単位未適用による現行推定の限界。実世帯/実排出や低環境負荷ではない。125m資料を受領済みだが本工程では未使用。','全検証後に125m候補等の見直し方針を人間が決定。施設農業エネルギー等も保留。'),
('EV02-F09','型内分布はGH50/75で概ね似るが施設農業は閾値依存','分布512行',f'住宅集積型の価格代理面積加重P10–P90はGH50 {w[(w.series=="GH50_polygon")&(w.class_code==92)&(w.metric=="price_raw_m2")].weighted_p10.iloc[0]:,.0f}–{w[(w.series=="GH50_polygon")&(w.class_code==92)&(w.metric=="price_raw_m2")].weighted_p90.iloc[0]:,.0f} raw値/m²。森林系・水田系の主要分母分布は両系列で近い。','GH50/GH75は別ポリゴン系列。同じセル・原典が多い感度比較であり独立検証ではない。GH160の平均A/B分母率変化は前工程と整合。','同型別の分布・混在構造を維持し、閾値をこの段階で変更しない。')]
pd.DataFrame(findings,columns=['finding_id','theme','case_ref','diagnostic_observation','limits','next_independent_check']).to_csv(P/'KNOWLEDGE_FINDINGS_PRIVATE.csv',index=False)
# Future independent manual review ledger by unique polygon, preserving separate hypotheses and no outcomes.
rev=[]
for i,g in cases.groupby('unit_id'):
 r=g.iloc[0];rev.append(dict(series=r.series,pid=int(i),class_code=int(r.class_code),label=r.label,case_roles=';'.join(g.pair_id+':'+g.side),reference_needed='2015/2017同期画像・独立用途/地形・現地資料の該当するもの',reference_date='',reference_locator='',reviewer='',observation='',uncertainty='',independent_acceptance='NOT_PERFORMED'))
pd.DataFrame(rev).to_csv(P/'INDEPENDENT_REVIEW_QUEUE_PRIVATE.csv',index=False)
# Extra evidence: source code and exact selected original geometry, already captured by map script.
qa_pub=json.loads((U/'VALIDATION.json').read_text());qa_pub.update({'GIS_QA_checks':qa['checks'],'unique_case_polygons':qa['selected_unique_polygons'],'case_geometry_CRS':qa['grid_crs'],'private_figures':len(list(F.glob('*.png'))),'case_pair_selection_not_probability_sample':True,'independent_reference_review':'NOT_PERFORMED','rendered_map_label_source':'H27 land-use reused source'})
(U/'VALIDATION.json').write_text(json.dumps(qa_pub,ensure_ascii=False,indent=2)+'\n')
header='''# ES-M02-EV02 v0.1 同じ景観型の内部に存在する機能差
2026-12-22｜診断と知識解釈｜EV01の説明可能性を継続検証

## 検証設計
DM01カタログの既存A02/A04/A05/A07/A08成果を固定。既存GH50 7,255・GH75 7,264ポリゴン（計14,519）を系列別に照合し、同一型内の機能分母、土地ha当たり代理値、価格出典率、エネルギー適用率を比較した。面積加重P10/P50/P90の比較512行。対象機能分母が実際に0の場合だけ分母率0として扱い、欠測評価値をゼロ補完しない。GH50主系列で各型の面積上位四分位から、面積比2以内・指定分母の差が最大の事例対を16組選定。さらに公式由来面積率100%の21/92で地価代理の高低2組（機能比較と同一2組を再参照）、全18対照スロット・32固有ポリゴン。これらは反例発見用であり、無作為精度標本ではない。GH75を別系列の分布感度として保持。

## 証拠と限界
H27 2015土地利用参照を保存済み固定10m格子のまま表示し、2017景観クラスの元ポリゴンを重ねて選択地の用途構成を点検した。ケース地図は同一行の縮尺を揃えた。元A02ポリゴン形状をそのまま抽出したEPSG:32654のGeoPackage（32件）、WKB読み戻し一致。H27は評価の入力でもあり、独立した検証ではない。ラスタの中心コード比とA04厳密交差の分母が一致しない場合がある。年代・分類スケール・建物/土地用途・原資料の違いを区別する。価格はraw値で単位仮定、商業売上/工業出荷は付加価値ではない。年次の差は時間変化の証明ではない。

125mメッシュ国勢調査原本、PR03非施設農業残差、EN04全燃料CO2等の見直しはHOLD。水田の年間吸収の小値は現行原単位と対象の設定に由来し、GHG実測ゼロではない（EV01解釈追記）。ユーザー確認済みEV01の商工業と農住混合型の解釈も維持する。分類・価格面・原単位・計算結果を変更せず、知識候補を次の検証へ渡す。
'''
private_md=header+'\n## 9つの知識候補\n'+''.join(f'### {i} {theme}\n対象：{pair}\n\n{obs}\n\n限界：{lim}\n\n次：{nxt}\n\n' for i,theme,pair,obs,lim,nxt in findings)
private_md+='\n## 対照18組\n| 対照 | 景観型 | 比較対象 | 高側PID | 低側PID | 高側値 | 低側値 | 面積比 |\n|---|---|---|---:|---:|---:|---:|---:|\n'
for a in pairs.itertuples():
 fmt=lambda v:f'{v:,.0f} raw/m²' if a.driver=='price_raw_m2' else f'{v*100:.1f}%'
 private_md+=f'| {a.pair_id} | {a.class_label} | {names[a.driver]} | {int(a.high_pid)} | {int(a.low_pid)} | {fmt(a.high_value)} | {fmt(a.low_value)} | {a.area_ratio:.2f} |\n'
imgs=[F/'distribution_intervals_PRIVATE.png',F/'functional_absence_PRIVATE.png',F/'overview_PRIVATE.png']+sorted(F.glob('cases_*.png'))
private_md+='\n## 図版\n'+''.join(f'![{f.stem}](figures/{f.name})\n\n' for f in imgs)
private_md+='\n## 検証状態・次\n85機械チェック、GIS/表示8チェック、32 WKB一致、図版8点。独立精度検証は未実施。独立参照の候補を32件台帳で保留。EV03では経済性・生産性・環境性の関係を機能分母と原単位に分解して検討する。HTML静的埋込・内部リンクは確認、実ブラウザは未確認。\n'
(P/'TECHNICAL_REPORT_JA.md').write_text(private_md)
# Public metadata no numerical ROI values or private coordinates, and public concept SVG not private maps.
pub_rows=[dict(finding_id=i,theme=theme,limits=lim,next_independent_check=nxt,status='DIAGNOSTIC_CANDIDATE') for i,theme,pair,obs,lim,nxt in findings]
pd.DataFrame(pub_rows).to_csv(U/'KNOWLEDGE_CANDIDATES.csv',index=False)
public_md=header+'\n## 知識候補（詳細の数値・地点はPrivate報告）\n'+''.join(f'### {i} {theme}\n限界：{lim}\n\n次：{nxt}\n\n' for i,theme,pair,obs,lim,nxt in findings)+'\n![検証フロー](contrast_flow.svg)\n\n独立参照の検証は未実施、実ブラウザ未確認。\n'
(U/'TECHNICAL_REPORT_JA.md').write_text(public_md)
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="940" height="250" viewBox="0 0 940 250"><rect width="940" height="250" fill="#f5f8f6"/><g fill="#24453a" font-family="sans-serif"><text x="25" y="34" font-size="23" font-weight="bold">EV02 | Same landscape class, different functions</text><g fill="#dbece3" stroke="#628b79"><rect x="25" y="66" width="255" height="137" rx="10"/><rect x="342" y="66" width="255" height="137" rx="10"/><rect x="659" y="66" width="255" height="137" rx="10"/></g><g font-size="17" font-weight="bold"><text x="43" y="96">Frozen polygon results</text><text x="360" y="96">Matched-area contrasts</text><text x="677" y="96">Knowledge &amp; limits</text></g><g font-size="14"><text x="43" y="125">14,519 profiles</text><text x="43" y="151">Separate GH50 / GH75</text><text x="43" y="177">Explicit support ratios</text><text x="360" y="125">18 pair slots / 32 originals</text><text x="360" y="151">Existing H27 map display</text><text x="360" y="177">Not independent truth</text><text x="677" y="125">Composition and location</text><text x="677" y="151">Proxy and date limitations</text><text x="677" y="177">Independent review next</text></g><path d="M286 135H335l-10-7m10 7-10 7M603 135H652l-10-7m10 7-10 7" stroke="#628b79" fill="none" stroke-width="3"/><text x="25" y="232" font-size="14">No upstream rerun • No classification adoption • No causal land-use effect</text></g></svg>'''
(U/'contrast_flow.svg').write_text(svg)
esc=lambda x:html.escape(str(x))
def embed(f):
 mime='image/svg+xml' if f.suffix=='.svg' else 'image/png'
 return '<figure><img src="data:'+mime+';base64,'+base64.b64encode(f.read_bytes()).decode()+'" alt="'+esc(f.stem)+'"><figcaption>'+esc(f.name)+'</figcaption></figure>'
for private in (True,False):
 out=P if private else U; figures=imgs if private else [U/'contrast_flow.svg']
 body='<h2 id="method">検証方法</h2>'+''.join('<p>'+esc(x)+'</p>' for x in header.splitlines() if x and not x.startswith('#'))
 body+='<h2 id="findings">知識候補</h2>'
 for i,theme,pair,obs,lim,nxt in findings:body+='<section><h3>'+esc(i+' '+theme)+'</h3>'+('<p>'+esc(pair)+'：'+esc(obs)+'</p>' if private else '')+'<p><strong>限界：</strong>'+esc(lim)+'</p><p><strong>次の照合：</strong>'+esc(nxt)+'</p></section>'
 if private:
  body+='<h2 id="pairs">対照18組の索引</h2><table><tr><th>対照</th><th>景観型</th><th>比較対象</th><th>高側PID・値</th><th>低側PID・値</th><th>面積比</th></tr>'
  for a in pairs.itertuples():
   fmt=lambda v:f'{v:,.0f} raw/m²' if a.driver=='price_raw_m2' else f'{v*100:.1f}%'
   body+=f'<tr><td>{a.pair_id}</td><td>{esc(a.class_label)}</td><td>{esc(names[a.driver])}</td><td>{int(a.high_pid)}：{fmt(a.high_value)}</td><td>{int(a.low_pid)}：{fmt(a.low_value)}</td><td>{a.area_ratio:.2f}</td></tr>'
  body+='</table>'
 body+='<h2 id="figures">図版</h2>'+''.join(embed(f) for f in figures)+'<p>地図の輪郭は既存の同質景観ポリゴン。H27参照は計算根拠の再表示で独立真値ではありません。図版・内部リンク静的照合済。実ブラウザ未確認。</p>'
 page='<!doctype html><html lang="ja"><meta charset="utf-8"><title>EV02 同型内景観の機能差</title><style>body{font:16px/1.7 system-ui,sans-serif;max-width:1260px;padding:0 20px;margin:30px auto;color:#17382e}h1,h2,h3{color:#20563f}section{border-left:4px solid #aac7b7;padding-left:16px;margin:20px 0}table{width:100%;border-collapse:collapse}td,th{border:1px solid #d7e4dc;padding:8px;vertical-align:top}th{background:#dcebe2}tr:nth-child(even){background:#f4f8f5}img{max-width:100%;height:auto}figure{margin:24px 0}figcaption{color:#597063}nav a{margin-right:20px;color:#20563f}</style><h1>EV02｜同一景観型の機能差と反例</h1><nav><a href="#method">方法</a><a href="#findings">知識候補</a>'+('<a href="#pairs">対照索引</a>' if private else '')+'<a href="#figures">図版</a></nav>'+body+'</html>'
 (out/'TECHNICAL_REPORT_JA.html').write_text(page)
 class Parser(HTMLParser):
  def __init__(self):super().__init__();self.ids=set();self.href=[];self.img=[]
  def handle_starttag(self,t,attrs):
   a=dict(attrs)
   if 'id' in a:self.ids.add(a['id'])
   if t=='a':self.href.append(a['href'])
   if t=='img':self.img.append(a['src'])
 p=Parser();p.feed(page);assert all(h[1:] in p.ids for h in p.href);assert [base64.b64decode(x.split(',',1)[1]) for x in p.img]==[f.read_bytes() for f in figures]
print('PASS 8 private figures and 1 public SVG embedded byte equal; anchors valid; 9 hypotheses; 32 independent review slots NOT_PERFORMED')
