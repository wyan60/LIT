from pathlib import Path
import csv,html,base64,json,sys,hashlib
from html.parser import HTMLParser
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from osgeo import gdal
gdal.UseExceptions()
d=Path(sys.argv[1]);pub=d/'public';priv=d/'results_PRIVATE';delivery=d/'delivery'
for p in [pub,delivery]:p.mkdir(exist_ok=False)
coeff=list(csv.DictReader((d/'COEFFICIENT_CANDIDATES.csv').open()))
results=list(csv.DictReader((priv/'scenario_summary_PRIVATE.csv').open(encoding='utf-8-sig')))
cities=['Fujisawa','Chigasaki','Ebina','Samukawa'];x=np.arange(4)
fig,ax=plt.subplots(figsize=(9,4.1),layout='constrained')
for j,(ind,label,color) in enumerate([('PR-05','Commerce sales','#277879'),('PR-06','Manufacturing shipments','#b67437')]):
 v=[float(r['coefficient_JPY_m2_year'])/10000 for r in coeff if r['indicator']==ind]; bars=ax.bar(x+(j-.5)*.35,v,.35,label=label,color=color)
 ax.bar_label(bars,fmt='%.1f',padding=3,fontsize=10)
ax.set_xticks(x,cities); ax.set_ylabel('10,000 JPY / m² / year');ax.set_ylim(0,54);ax.legend(frameon=False,loc='upper right');ax.spines[['top','right']].set_visible(False);ax.set_title('2015 municipal coefficient candidates — not approved',loc='left')
fig.savefig(pub/'municipal_coefficients.png',dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(7,3.6),layout='constrained')
prev=[float(r['old_covered_m2'])/float(r['eligible_m2'])*100 for r in results]
new=[float(r['new_covered_m2'])/float(r['eligible_m2'])*100 for r in results]
bars=ax.barh([.17,1.17],prev,.28,label='A03 legacy',color='#a9b7bf');ax.bar_label(bars,fmt='%.1f%%',padding=3)
bars=ax.barh([-.17,.83],new,.28,label='A07 candidate',color='#277879');ax.bar_label(bars,fmt='%.1f%%',padding=3)
ax.set_yticks([0,1],['PR-05 Commerce','PR-06 Industry']);ax.invert_yaxis();ax.set_xlim(0,112);ax.set_xlabel('Eligible area with coefficient (%)');ax.legend(loc='lower right',frameon=False);ax.spines[['top','right']].set_visible(False)
fig.savefig(priv/'coverage_PRIVATE.png',dpi=160);plt.close(fig)
ds=gdal.Open(str(priv/'PR0506_municipal2015_PRIVATE.tif'));g=ds.GetGeoTransform()
extent=(g[0],g[0]+ds.RasterXSize*g[1],g[3]+ds.RasterYSize*g[5],g[3])
fig,axs=plt.subplots(1,2,figsize=(10,5.5),layout='constrained')
for ax,band,label in zip(axs,[2,4],['PR-05 Commerce','PR-06 Industry']):
 v=ds.GetRasterBand(band).ReadAsArray()/1e6;v=np.ma.masked_where(v<0,v)
 im=ax.imshow(v,extent=extent,cmap='viridis',interpolation='nearest');ax.set_title(label);ax.set_xlabel('UTM easting (m)');ax.set_ylabel('UTM northing (m)');ax.ticklabel_format(style='plain',useOffset=False);fig.colorbar(im,ax=ax,shrink=.7,label='million JPY/year per cell')
fig.suptitle('Conditional annual activity proxies | EPSG:32654 | 10 m')
fig.savefig(priv/'PR0506_maps_PRIVATE.png',dpi=160);plt.close(fig)
sources=[('神奈川県 都市計画区域等の土地利用状況 第13表 H27','https://www.pref.kanagawa.jp/documents/46041/2_2_toshi_r4.pdf'),('神奈川県 商業統計・平成28年経済センサス（販売額2015年、p157）','https://www.pref.kanagawa.jp/documents/46041/202209.pdf'),('神奈川県 製造品出荷額等 第14表 H27','https://www.pref.kanagawa.jp/documents/1090/2019gaiyou.pdf'),('総務省 調査対象年の定義','https://www.stat.go.jp/data/e-census/2016/gaiyo.html')]
# Actual land source URL is supplied via config/source receipt below.
sources[0]=(sources[0][0],json.loads((d/'SOURCE_URLS.json').read_text())['landuse'])
intro='A03の10m機能別面積・市町コード・Z03・景観・GH50/75ポリゴンを固定し、2015年市町別の商業販売額・工業出荷額を2015年の純商業用地・重化学＋軽工業用地で除した候補を適用した。既存の係数・ファイルは変更しない。'
limits=['商業は卸売・小売販売額、工業は従業者4人以上の事業所の出荷額。分母と事業所統計の対象範囲は完全には同一でない。','売上・出荷額の面積配賦であり付加価値・利益・生態系サービスの純便益ではない。相互に合算しない。','A03分母の施設農業控除、10m中心セル用途判定、景観年と統計年の差は変更しない。係数の妥当性・正式採用はHOLD。','PR03はv0.1.1の畑分母を維持。他3市町について全市域の施設農業を分けた産出額が未確認であり、ROIだけの施設面積で市町全体の統計を補正しない。EN03/EN04も未計算の根拠を別途確認する。','原単位の8行を抽出する際に工業表の市名の空白分割で初回失敗。数値部分だけ分割するよう修正し再実行。元資料は変更していない。']
headers=['市町','商業面積 ha','商業販売 百万円','商業 円/m²/年','工業面積 ha','工業出荷 百万円','工業 円/m²/年']
rows=[]
for i in range(0,8,2):
 a,b=coeff[i:i+2];rows.append([a['municipality'],a['denominator_ha'],f"{int(a['numerator_million_JPY']):,}",f"{float(a['coefficient_JPY_m2_year']):,.0f}",b['denominator_ha'],f"{int(b['numerator_million_JPY']):,}",f"{float(b['coefficient_JPY_m2_year']):,.0f}"])
def mdtable(h,r):return '| '+' | '.join(h)+' |\n| '+' | '.join(['---']*len(h))+' |\n'+'\n'.join('| '+' | '.join(map(str,a))+' |' for a in r)
def table(h,r):return '<table><thead><tr>'+''.join('<th>'+html.escape(s)+'</th>' for s in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(s))+'</td>' for s in a)+'</tr>' for a in r)+'</tbody></table>'
def img(p,caption):return '<figure><img alt="'+html.escape(caption)+'" src="data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()+'"><figcaption>'+html.escape(caption)+'</figcaption></figure>'
class Verify(HTMLParser):
 def __init__(self):super().__init__();self.imgs=[];self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='img':self.imgs.append(base64.b64decode(a['src'].split(',',1)[1]))
  if tag=='a':self.links.append(a['href'])
for private in [False,True]:
 loc=priv if private else pub
 figs=[(pub/'municipal_coefficients.png','図1 4市町の同年候補原単位（万円/㎡/年）')]
 title='ES-M02-A07 v0.1 — 商業・工業の欠測補完'
 md=f'# {title}\n\n2026-12-22｜診断候補・非承認\n\n{intro}\n\n## 原単位候補\n\n'+mdtable(headers,rows)+'\n'
 content='<h1>'+title+'</h1><p>2026-12-22｜診断候補・非承認</p><p>'+intro+'</p><h2>原単位候補</h2>'+table(headers,rows)
 if private:
  hh=['指標','対象 ha','旧適用率','新適用率','条件付き年額 億円']
  rr=[[r['indicator'],f"{float(r['eligible_m2'])/10000:.4f}",f"{float(r['old_covered_m2'])/float(r['eligible_m2'])*100:.1f}%",'100.0%',f"{float(r['conditional_JPY_year'])/1e8:,.2f}"] for r in results]
  md+='\n## 既存ROIでの実計算（非公開）\n\n'+mdtable(hh,rr)+'\n'
  content+='<h2>既存ROIでの実計算（非公開）</h2>'+table(hh,rr)
  figs.extend([(priv/'coverage_PRIVATE.png','図2 原単位の適用面積率の比較'),(priv/'PR0506_maps_PRIVATE.png','図3 条件付き年間活動額の10m格子分布。空白は非適用。')])
 else:
  md+='\n## 実行結果\n\nPR05・PR06の10m候補算定を実行。元の分母を6系列で一致検証。非公開ROIの数値・GIS・図版はPrivate Libraryのみ。\n'
  content+='<h2>実行結果</h2><p>PR05・PR06の10m候補算定を実行。元の分母を6系列で一致検証。非公開ROIの数値・GIS・図版はPrivate Libraryのみ。</p>'
 for p,cap in figs:
  if private and p.parent!=priv:
   (priv/p.name).write_bytes(p.read_bytes())
  md+='\n!['+cap+']('+p.name+')\n';content+=img(p,cap)
 md+='\n## 判断・制約・残課題\n\n'+'\n'.join('- '+s for s in limits)
 content+='<h2>判断・制約・残課題</h2><ul>'+''.join('<li>'+s+'</li>' for s in limits)+'</ul>'
 verification='12組の集計（2指標×6系列）は既存分母と全グループ一致し、面積・条件付き年額保存を確認。GeoTIFF 4バンドの回読一致。入力SHA不変。HTMLの埋込図版は原本とバイト一致、外部出典URLは既取得公式資料に照合。Chromiumランチャーのみで本体欠落のため実ブラウザ表示は未検証。'
 md+='\n\n## 検証\n\n'+verification+'\n\n## 出典\n\n'+'\n'.join(f'- [{n}]({u})' for n,u in sources)+'\n'
 content+='<h2>検証</h2><p>'+verification+'</p><h2>出典</h2><ul>'+''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in sources)+'</ul>'
 body='<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>body{font-family:system-ui,sans-serif;color:#20333b;max-width:1020px;margin:40px auto;padding:0 20px;line-height:1.7}h1,h2{color:#165c61}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:right;border-bottom:1px solid #b9ccca;padding:8px}th{background:#edf5f2}td:first-child{text-align:left}figure{margin:28px 0}img{max-width:100%;height:auto}figcaption{font-size:14px;color:#4e5d64}a{color:#166d84}</style></head><body>'+content+'</body></html>'
 (loc/'TECHNICAL_REPORT_JA.md').write_text(md)
 (loc/'TECHNICAL_REPORT_JA.html').write_text(body)
 parser=Verify();parser.feed(body);assert parser.imgs==[p.read_bytes() for p,_ in figs];assert parser.links==[u for n,u in sources]
 print('PRIVATE' if private else 'PUBLIC','embedded figures',len(figs),'exact PASS; links',len(parser.links),'static PASS')
(delivery/'ES-M02-A07_PRIVATE_PR0506_report_v0.1.html').write_bytes((priv/'TECHNICAL_REPORT_JA.html').read_bytes())
