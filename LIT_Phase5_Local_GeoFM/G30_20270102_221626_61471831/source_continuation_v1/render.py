"""Render reports from the G30 residual-input receipts."""
from pathlib import Path
import base64
import csv
import html
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FuncFormatter, MultipleLocator
d=Path(__file__).resolve().parent
stage=d.parent
run=stage.parent
def rd(n):return json.loads((stage/'safe'/n).read_text())
o=rd('OBJECT_SOURCE_AUDIT.json')
ob=rd('OBJECT_THRESHOLD_DECISION.json')
dem=rd('DEM_EDITION_AUDIT.json')
s=rd('S2_GEE_REQUEST.json')
prev=json.loads((run/'followon_support/safe/REGISTERED_ASSET_CHECK.json').read_text())
blue,teal,ochre,gray='#426da0','#0d786e','#a57a55','#aeafa4'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'text.color':'#1a3b34','font.size':9})
def save(f,base):
    for suffix in ('png','svg'):
        f.savefig(d/(base+'.'+suffix),dpi=145,bbox_inches='tight',facecolor='white')
    plt.close(f)
    return base+'.png'

f,ax=plt.subplots(figsize=(7.8,2.7))
vals=[39270,127975]
b=ax.barh(['Verified inference','Remaining'],vals,color=[teal,gray],height=.5)
ax.invert_yaxis()
ax.bar_label(b,labels=[f'{n:,}' for n in vals],padding=4)
ax.set(xlim=(0,150000),xlabel='10 m centers',title='Mission coverage • no newly admitted centers')
ax.xaxis.set_major_locator(MultipleLocator(25000))
ax.xaxis.set_major_formatter(FuncFormatter(lambda n,k:'0' if n==0 else f'{n/1000:.0f}k'))
f.tight_layout()
fig1=save(f,'FIG01_MISSION')

f,axs=plt.subplots(1,2,figsize=(7.8,3.0))
a,b=axs
p=a.barh(['G7 missing','Overlap QA'],[2748,1911],color=[ochre,blue])
a.bar_label(p,labels=['2,748','1,911'],padding=4)
a.invert_yaxis()
a.set(xlim=(0,3300),title='S2 targeted pixels',xlabel='10 m pixels')
p=b.bar(['Older archive','2023 variant'],[.3894412267807836,dem['rmse_m']],color=[gray,ochre],width=.52)
b.bar_label(p,labels=['0.389','0.142'],padding=5)
b.set(ylim=(0,.46),title='DEM5A vs frozen C11 on overlap',ylabel='RMSE (m)')
f.tight_layout()
fig2=save(f,'FIG02_SOURCES')

f,ax=plt.subplots(figsize=(7.8,3.2))
for row,source in enumerate(('h27','fude2021')):
    v=ob['results'][source]
    for j,key,color in [(0,'distance_m',teal),(1,'nearest_g7_distance_m',ochre)]:
        g=v[key]
        y=3-row*2-j*.72
        ax.plot([g['min'],g['max']],[y,y],'-o',color=color,lw=2.5,ms=4,
                label=('Raw source' if j==0 else 'Frozen G7') if row==0 else None)
ax.axvline(30,color='#55645f',linestyle=':',label='30 m frozen rule')
ax.set(yticks=[2.65,.65],yticklabels=['H27 buildings','Fude2021'],xlabel='Distance to nearest polygon (m)',
       title='16 candidate centers • distance bands cross the fixed rule',xlim=(29.77,30.28))
ax.legend(loc='lower left',bbox_to_anchor=(0,-.48),frameon=False,ncol=3)
f.tight_layout()
fig3=save(f,'FIG03_OBJECT_THRESHOLD')

sects=[
('全域進捗と今回の採否',[
'G30 final_v1の39,270セルと報告をGitHubから回読した。PARTIAL_INFERENCE_PASSと実測版ARCHIVE_PASSは継承。全域167,245セルに対し既存実推論39,270セル、残127,975セル。今回の追補は原本探索と互換性検査で、追加MPS実行・学習更新とも0。','既存の固定Q1重み、G28〜30の埋め込み、C11/C12の検収は再実行していない。共通セル集合が変わらないため、三者PCA、PCA-RGB、S2–GEO対応はG30 finalの保存値を引き継いだ。保留安全は既存6,360セルで、学習地理との重なりフラグは既存区分のまま維持。','全域ミッションはMISSION_OPEN。独立景観境界未取得、区分精度NOT_TESTED、正式採用HOLD。GUI検収は別扱い。'],fig1,'図1｜適用済みと未適用の実数。公開図にセル位置を含めていない。'),
('S2とDEM5Aの原本探索',[
'S2は他の入力支持が揃う1,507中心について、不足2,748画素と値照合用1,911画素を閉域の取得マスクで固定した。Mac/Driveの既存C11 TIFFは不足範囲に有効な追加画素を持たない。登録C11 GEE資産は現在のエージェント環境から認証サーバーの名前解決に失敗し、値の回読は未実施。','取得コードは既存GEE資産のバンド名、10m格子、出力の品質マスクを確認し、既存画素との10バンド数値照合に渡す。2017年L1C・54日・Cloud Score+ cs_cdf 0.60以上・最低15有効日のC11出力を優先。元Code Editorの生成スクリプトを実体確認できない場合は独自生成へ切り替えない。','DEM5A不足37メッシュに対し、所有者アーカイブから2023-11-13調製主体の別版を追加発見。必要範囲の49原GMLをC11格子に合わせた。既存C11との重複1,506,576画素でRMSE 0.142m、最大6.63m。候補は欠測29,088画素に達するが、数値・標高基準の同等性が成立していないため採用0。以前のRMSE 0.389mの版も混合していない。'
],fig2,'図2｜S2取得対象とDEM5A版差。DEMの欠測位置はMac閉域。'),
('地物観測支持と採用バイアス',[
'地形・S2が揃う8,813中心を診断した。Fude2021は4市町の原版、H27は3市町の原版を回読。H27原版で正リンクがない中心のうち3,013中心は同年LAND2015の地物面が30m窓を覆う。ただし土地利用図の面被覆は、建物の悉皆性や実在しないことを証明しない。Fudeも市町村別配布だけでは現地の筆の不存在は確認できない。','原版でG7リンクが見つからなかった正リンクはH27で12、Fudeで8。元の全形状支持と既存のもう一方の正リンクが揃う候補はH27・Fudeが各8中心。全例で既存G7地物と95.8%以上重なり、元形状の距離は29.83〜30.00m未満、保存済みG7側では30.01〜30.24m。いずれも2cm以内の形状一致を満たさず、閾値をまたぐ置換は保留した。','両地物の正リンクは現行の追加対象を限定する採用条件。地物が混在する地点を選びやすく、景観の土地利用正解や代表性の保証には使えない。今後は調査フットプリント、未観測、観測済み未記載を区別して診断する。固定モデルと学習時のmask semanticsは維持する。'
],fig3,'図3｜正リンク候補16中心の距離帯。閾値をまたぐ元形状の差を可視化。')
]
title='G30継続｜不足原本の探索と追加入力ゲート'
md=f'# {title}\n\nRun `{run.name}` · MISSION_OPEN\n'
out=f'<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{title}</title><style>body{{background:#eef5f1;color:#153b35;font:17px/1.75 system-ui}}main{{max-width:850px;margin:auto;padding:2rem;background:white}}img{{max-width:100%}}h1,h2{{color:#09766a}}</style><main><h1>{title}</h1><p>{run.name} · MISSION_OPEN</p>'
for head,paras,fig,cap in sects:
    md+=f'\n## {head}\n\n'+'\n\n'.join(paras)+f'\n\n![{cap}]({fig})\n'
    img=base64.b64encode((d/fig).read_bytes()).decode()
    out+=f'<h2>{head}</h2>'+''.join(f'<p>{html.escape(p)}</p>' for p in paras)+f'<figure><img alt="{html.escape(cap)}" src="data:image/png;base64,{img}"><figcaption>{cap}</figcaption></figure>'
links=[('C11 2017分光仕様','https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/spectral/C11_Spectral2017_technical_report.md'),('Earth Engine画素取得','https://developers.google.com/earth-engine/apidocs/ee-data-computepixels'),('農林水産省 筆ポリゴン資料','https://www.maff.go.jp/j/tokei/porigon/')]
(d/'REPORT_JA.md').write_text(md+'\n'+'\n'.join(f'- [{a}]({b})' for a,b in links)+'\n')
(d/'REPORT_JA.html').write_text(out+'<ul>'+''.join(f'<li><a href="{b}">{a}</a></li>' for a,b in links)+'</ul></main></html>\n')
font=FontProperties(fname='/System/Library/Fonts/Supplemental/Arial Unicode.ttf')
matplotlib.rcParams['pdf.fonttype']=42
with PdfPages(d/'REPORT_JA.pdf',metadata={'Title':title}) as pdf:
    for j,(h,paras,fig,cap) in enumerate(sects,1):
        f=plt.figure(figsize=(8.27,11.69))
        f.text(.09,.95,'LIT Phase5 / G30 RESIDUAL SOURCE ACCEPTANCE',fontsize=11,color=teal)
        f.text(.09,.907,h,fontproperties=font,fontsize=22)
        f.text(.09,.87,run.name,fontsize=9)
        y=.83
        for p in paras:
            line='';w=0
            for ch in p:
                q=2 if ord(ch)>127 else 1
                if w+q>89:
                    f.text(.09,y,line,fontproperties=font,fontsize=10.4)
                    y-=.022;line='';w=0
                line+=ch;w+=q
            f.text(.09,y,line,fontproperties=font,fontsize=10.4)
            y-=.043
        lo=.105;hi=min(.52,y-.02)
        if hi<=.23:raise ValueError('PDF figure space')
        a=f.add_axes([.09,lo,.82,hi-lo])
        a.imshow(plt.imread(d/fig));a.axis('off')
        f.text(.09,.077,cap,fontproperties=font,fontsize=8.9)
        f.text(.91,.048,f'{j} / {len(sects)}',ha='right',fontsize=9)
        pdf.savefig(f);plt.close(f)
