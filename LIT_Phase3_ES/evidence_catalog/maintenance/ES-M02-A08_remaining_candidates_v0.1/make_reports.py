from pathlib import Path
import csv,html,json,base64,sys
from html.parser import HTMLParser
from osgeo import gdal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
root=Path(sys.argv[1]);p=root/'results_PRIVATE';pub=root/'public';delivery=root/'delivery'
pub.mkdir(exist_ok=False);delivery.mkdir(exist_ok=False)
s=json.loads((p/'SUMMARY_PRIVATE.json').read_text());r=list(csv.DictReader((p/'PR03_SOURCE_AUDIT.csv').open()))
# Public diagram contains only official municipal gross totals/areas (not evaluation values).
fig,ax=plt.subplots(figsize=(9,4.3),layout='constrained')
names=['Fujisawa','Chigasaki','Ebina','Samukawa'];x=np.arange(4)
a=np.array([int(v['vegetables_total_JPY'])/1e8 for v in r]);b=np.array([int(v['flowers_total_JPY'])/1e8 for v in r])
ax.bar(x,a,color='#518775',label='Vegetables: open + facility')
ax.bar(x,b,bottom=a,color='#bb8460',label='Flowers: open + facility')
for i,y in enumerate(a+b):ax.text(i,y+.4,f'{y:.1f}',ha='center',fontsize=10)
ax.set_ylim(0,44);ax.set_xticks(x,names);ax.set_ylabel('100 million JPY / year');ax.set_title('2015 gross crop output — not separated by cultivation type',loc='left');ax.legend(frameon=False);ax.spines[['top','right']].set_visible(False)
fig.savefig(pub/'municipal_gross_crop_output.png',dpi=150);plt.close(fig)
# Private maps retain original 10m support, no interpolation.
g=gdal.Open(str(p/'EN03_EN04_increment_PRIVATE.tif'));gt=g.GetGeoTransform();extent=[gt[0],gt[0]+g.RasterXSize*gt[1],gt[3]+g.RasterYSize*gt[5],gt[3]]
fig,axs=plt.subplots(1,2,figsize=(10.5,5.4),layout='constrained')
for ax,band,title,unit,cmap in zip(axs,[2,5],['EN03 — Household emissions','EN04 — Electricity emissions'],['t-CO₂ / year / 10 m cell','t-CO₂ / year / 10 m cell'],['YlGnBu','magma']):
 v=g.GetRasterBand(band).ReadAsArray();v=np.ma.masked_less(v,0);im=ax.imshow(v,extent=extent,interpolation='nearest',cmap=cmap);ax.set_title(title,loc='left');ax.set_xlabel('UTM easting (m)');ax.set_ylabel('UTM northing (m)');ax.ticklabel_format(style='plain',useOffset=False);fig.colorbar(im,ax=ax,shrink=.70,label=unit)
fig.suptitle('EPSG:32654 | 10 m | Conditional diagnostic, different activity scopes')
fig.savefig(p/'EN03_EN04_maps_PRIVATE.png',dpi=150);plt.close(fig)
z=list(csv.DictReader((p/'K14_zone_readback_PRIVATE.csv').open(encoding='utf-8-sig')))
fig,axs=plt.subplots(2,1,figsize=(9,5.5),layout='constrained',height_ratios=[2,1]);xx=np.arange(len(z));v=np.array([float(a['K14_households'])for a in z]);u=np.array([float(a['A08_households'])for a in z]);axs[0].bar(xx,v,color='#b8c8c8',label='K14 archived');axs[0].scatter(xx,u,s=10,color='#1f7a80',label='A08 reallocated');axs[0].set_ylabel('Estimated main households');axs[0].legend(frameon=False);axs[0].set_title('Independent source allocation reproduces archived Z03 totals',loc='left')
axs[1].bar(xx,(u-v)*1e10,color='#a4683a');axs[1].set_ylabel('Difference × 10⁻¹⁰');axs[1].set_xlabel('Z03 zone');axs[1].set_xticks(xx,[a['zone']for a in z],fontsize=8);axs[0].set_xticks([]);axs[1].axhline(0,color='gray',lw=.6)
for ax in axs:ax.spines[['top','right']].set_visible(False)
fig.savefig(p/'K14_zone_conservation_PRIVATE.png',dpi=150);plt.close(fig)
(p/'municipal_gross_crop_output.png').write_bytes((pub/'municipal_gross_crop_output.png').read_bytes())
sources=json.loads((root/'SOURCE_URLS.json').read_text())
source_names={'census_table8':'2015国勢調査第8表・CSV','census_catalog':'国勢調査小地域集計一覧','census_boundary':'2015年神奈川県小地域境界ZIP','boundary_definition':'統計GIS境界利用条件','electric_factor':'環境省・2015年度電気事業者別係数PDF','electric_press':'環境省発表','household_factor':'環境省・家庭CO₂地方別','ag_croparea':'2015年農林業センサス作付面積XLS','ag_output':'2015年市町村別農業産出額PDF','H27_land_area':'県・H27土地利用面積第13表'}
def mdt(h,r):return '| '+' | '.join(h)+' |\n| '+' | '.join(['---']*len(h))+' |\n'+'\n'.join('| '+' | '.join(map(str,row))+' |' for row in r)
def table(h,r):return '<table><thead><tr>'+''.join('<th>'+html.escape(v)+'</th>'for v in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>'for v in a)+'</tr>'for a in r)+'</tbody></table>'
def image(q,cap):
 with Image.open(q)as im:im.verify()
 return '<figure><img src="data:image/png;base64,'+base64.b64encode(q.read_bytes()).decode()+'" alt="'+html.escape(cap)+'"><figcaption>'+html.escape(cap)+'</figcaption></figure>'
class Check(HTMLParser):
 def __init__(self):super().__init__();self.images=[];self.links=[]
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='img':self.images.append(base64.b64decode(a['src'].split(',',1)[1]))
  if t=='a':self.links.append(a['href'])
intro='A08は残る3指標の再開工程。既存A02固定格子・A03訂正畑面積・A04非住宅電力・K14既存Z03・A07市町別畑面積を再利用し、EN03の小地域から同質景観への配分、EN04電力由来CO₂換算、PR03原資料の確認だけを実行した。'
notes=[
 'EN03：第8表の最細行471から秘匿統合3組を和集合として扱い、468統計領域を作成。全市町の住宅主世帯総数を照合し、元領域面積を分母として10mセルに厳密配分。旧K14と数値一致したが、町丁内の均等分布仮定・2015世帯と2023年原単位の差・K19系譜不一致は残る。住宅実際の位置・個別世帯観測ではない。',
 'EN04：2015年度東京電力EPの公表係数0.500 kg-CO₂/kWhを既存A04の電力原単位Q1・中央値・Q3に適用した供給者仮定。DECC年次・実際の契約不明、全燃料や全非住宅排出ではない。全燃料CO₂は欠測を維持し、家庭CO₂と合算しない。',
 'PR03：野菜＋花きの全市町産出額は確認したが、2015施設野菜の作付面積が4市町ともX（秘匿）。秘匿を逆算せず、当該2品目の総額÷H27畑面積のみを参考上限とし、施設分離された原単位欄は空欄を保持。全畑作の上限ではない。PR04と合算禁止、A03の畑面積二重控除を再導入しない。',
 '正式係数の承認・統合A05/A06の更新・独立科学検証はまだ実施しない。EN04非電力燃料データや全形状分母未入手。Macの原資料は未アクセス。'
]
heads=['市町','野菜全額 億円','花き全額 億円','露地野菜 ha','施設野菜 ha','露地花き ha','施設花き ha','H27畑 ha','2品目参考上限 円/m²/年']
rows=[[a['municipality'],f"{float(a['vegetables_total_JPY'])/1e8:.1f}",f"{float(a['flowers_total_JPY'])/1e8:.1f}",a['open_veg_ha'],a['facility_veg_ha'],a['open_flowers_ha'],a['facility_flowers_ha'],a['H27_field_ha'],f"{float(a['veg_flower_gross_only_ceiling_JPY_m2_year']):.1f}"]for a in r]
title='ES-M02-A08 v0.1 — EN03・EN04補完、PR03原資料監査'
for private in [False,True]:
 loc=p if private else pub
 md=f'# {title}\n\n2026-12-22｜診断候補・正式承認前\n\n{intro}\n\n## PR03 公式統計（2015）\n\n'+mdt(heads,rows)+'\n\nXは秘匿。参考上限は野菜・花きの合計を畑面積で除しただけの検討値。評価に採用しない。\n'
 body='<h1>'+title+'</h1><p>2026-12-22｜診断候補・正式承認前</p><p>'+intro+'</p><h2>PR03 公式統計（2015）</h2>'+table(heads,rows)+'<p>Xは秘匿。参考上限は野菜・花きに限定した検討値。評価に採用しない。</p>'
 figs=[(loc/'municipal_gross_crop_output.png','図1 2015年の施設・露地合計の産出額。露地のみの値ではない。')]
 if private:
  a=s['totals'];hh=['指標','条件付き算出値','適用条件']
  rr=[['EN03','{:,.3f} 世帯'.format(a[0]),'2015住宅主世帯、面積配分'],['EN03','{:,.2f} t-CO₂/年'.format(a[1]),'関東甲信2023年2.38 t/世帯年'],['EN04','{:,.2f} m²'.format(a[2]),'A04条件付き電力の延床面積'],['EN04','{:,.2f} / {:,.2f} / {:,.2f} t-CO₂/年'.format(*a[3:]),'電力のみ Q1/中央値/Q3、2015供給者仮定'],['EN04','欠測','全燃料']]
  md+='\n## 非公開実計算\n\n'+mdt(hh,rr)+'\n\nK14最大ゾーン差 '+format(s['max_zone_delta_households'],'.3g')+' 世帯。最大セル面積残差 '+format(s['max_cell_area_gap_m2'],'.3g')+' m²。\n'
  body+='<h2>非公開実計算</h2>'+table(hh,rr)+'<p>K14最大ゾーン差 '+format(s['max_zone_delta_households'],'.3g')+' 世帯。最大セル面積残差 '+format(s['max_cell_area_gap_m2'],'.3g')+' m²。</p>'
  figs.extend([(p/'K14_zone_conservation_PRIVATE.png','図2 旧K14と新規配分のZ03全ゾーン比較。下段は機械精度の残差。'),(p/'EN03_EN04_maps_PRIVATE.png','図3 10m条件付きCO₂分布。左は小地域面積配賦、右は電力のみ。')])
 else:
  md+='\n## 実行結果\n\n既存K14の全ゾーン再現、6集計系列・6バンド回読合格。非公開ROIの地図・結果はPrivate Libraryに保存。\n'
  body+='<h2>実行結果</h2><p>既存K14全ゾーン再現、6集計系列・6バンド回読合格。非公開ROIの地図・結果はPrivate Libraryに保存。</p>'
 for q,cap in figs:md+='\n!['+cap+']('+q.name+')\n';body+=image(q,cap)
 md+='\n## 判断・残課題\n\n'+'\n'.join('- '+n for n in notes)+'\n'
 body+='<h2>判断・残課題</h2><ul>'+''.join('<li>'+n+'</li>'for n in notes)+'</ul>'
 val='出典の実データ取得・元データハッシュ、K14の31ゾーン再現、6系列総量保存、6バンド回読一致、PNGデコード・HTML埋込原本バイト一致・外部リンクの既取得出典照合を確認。Chromium実体欠落のため実ブラウザ描画は未検証。'
 md+='\n## 検証\n\n'+val+'\n\n## 出典\n\n'+'\n'.join(f'- [{source_names[k]}]({u})' for k,u in sources.items())+'\n'
 body+='<h2>検証</h2><p>'+val+'</p><h2>出典</h2><ul>'+''.join(f'<li><a href="{html.escape(u,quote=True)}">{source_names[k]}</a></li>'for k,u in sources.items())+'</ul>'
 doc='<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>body{font-family:system-ui,sans-serif;max-width:1050px;padding:0 22px;margin:40px auto;color:#23353a;line-height:1.7}h1,h2{color:#165c61}table{width:100%;border-collapse:collapse;font-size:13px}th,td{text-align:right;border-bottom:1px solid #b9ccca;padding:7px}th{background:#edf5f2}td:first-child{text-align:left}figure{margin:24px 0}img{max-width:100%;height:auto}figcaption{font-size:14px;color:#4e5d64}a{color:#166d84}</style></head><body>'+body+'</body></html>'
 (loc/'TECHNICAL_REPORT_JA.md').write_text(md);(loc/'TECHNICAL_REPORT_JA.html').write_text(doc)
 qa=Check();qa.feed(doc);assert qa.images==[q.read_bytes()for q,_ in figs] and qa.links==list(sources.values())
 print('PRIVATE'if private else 'PUBLIC',len(figs),'embedded originals and',len(qa.links),'source links PASS')
(delivery/'ES-M02-A08_PRIVATE_remaining_report_v0.1.html').write_bytes((p/'TECHNICAL_REPORT_JA.html').read_bytes())
