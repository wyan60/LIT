"""Render saved PCA scores, coarse geographic maps, and support statistics."""
import base64
import csv
import html
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FuncFormatter, MultipleLocator

d=Path(__file__).resolve().parent
run=d.parent
def rows(name):
    with (d/name).open() as f:
        return list(csv.DictReader(f))
def source_rows(filename):
    with filename.open() as f:
        return list(csv.DictReader(f))
pc=rows('PCA_VARIANCE.csv')
sp=rows('SPATIAL_MATCH.csv')
rgb=rows('COARSE_RGB.csv')
joint=source_rows(run/'continuation_v0_2/public/JOINT_SOURCE_SUPPORT.csv')
m=json.loads((d/'G30_FINAL_RUN_MANIFEST.json').read_text())
C=['#416a9b','#ac7448','#097c70']
INK='#1a3934'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'font.size':9,'text.color':INK,'axes.labelcolor':INK})
def save(f,n):
    for ext in ('png','svg'):
        f.savefig(d/(n+'.'+ext),dpi=145,bbox_inches='tight',facecolor='white')
    plt.close(f)
    return n+'.png'

f,axs=plt.subplots(1,2,figsize=(8,3.2),sharey=True)
for ax,mode in zip(axs,('CENTER','ZSCORE')):
    for source,col in zip(('S2','AE','GEO'),C):
        for pop,ls in [('G30_MERGED','-'),('G30_ADDITIONS','--')]:
            s=[a for a in pc if (a['population'],a['source'],a['policy'])==(pop,source,mode)]
            ax.plot([int(w['pc']) for w in s],[100*float(w['cumulative']) for w in s],ls,color=col,
                    label=source+(' merged' if pop=='G30_MERGED' else ' additions'))
    ax.set(title=mode,xlabel='Principal component',xlim=(1,10),ylim=(15,101))
    ax.grid(axis='y',alpha=.24)
axs[0].set_ylabel('Cumulative variance (%)')
axs[1].legend(fontsize=7,loc='lower right',frameon=False,ncol=2)
f.tight_layout()
fig1=save(f,'FIG01_CUMULATIVE_PCA')

f,axs=plt.subplots(2,3,figsize=(8,4.6))
for i,(pop,title) in enumerate((('G30_MERGED','Merged'),('G30_ADDITIONS','New MPS cells'))):
    for j,s in enumerate(('S2','AE','GEO')):
        ax=axs[i,j]
        mat=np.full((16,3),239,np.uint8)
        group=[a for a in rgb if (a['population'],a['source'],a['policy'])==(pop,s,'CENTER')]
        for a in group:
            if a['r']!='':
                mat[int(a['block'])]=[int(a[k]) for k in ('r','g','b')]
        ax.imshow(mat.reshape(4,4,3),interpolation='nearest')
        ax.set(xticks=[],yticks=[])
        if i==0:
            ax.set_title(s)
        if j==0:
            ax.set_ylabel(title)
f.suptitle('PCA-RGB • coarse 4 × 4 blocks • independent scales')
f.tight_layout()
fig2=save(f,'FIG02_COARSE_PCA_RGB')

f,axs=plt.subplots(1,3,figsize=(8,3.0),gridspec_kw={'width_ratios':[1,1,1.35]})
for ax,mode in zip(axs[:2],('CENTER','ZSCORE')):
    vals=[float(a['pearson']) for a in sp if (a['population'],a['policy'])==('G30_MERGED',mode)]
    all_r=np.array(vals).reshape((3,3))
    im=ax.imshow(all_r,vmin=-1,vmax=1,cmap='RdBu_r')
    for (i,j),v in np.ndenumerate(all_r):
        ax.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=9,color='white' if abs(v)>.60 else INK)
    ax.set(xticks=range(3),yticks=range(3),xticklabels=['PC1','PC2','PC3'],yticklabels=['PC1','PC2','PC3'],title=mode,xlabel='GEO')
axs[0].set_ylabel('S2')
a=axs[2]
x=np.arange(2)
cp=[w for w in sp if w['s2_pc']==w['geo_pc']=='1' and w['policy']=='CENTER']
a.bar(x-.16,[float(w['linear_RV']) for w in cp],.32,label='Raw',color=C[2])
a.bar(x+.16,[float(w['conditional_RV']) for w in cp],.32,label='Conditioned',color=C[1])
a.set(xticks=x,xticklabels=['Merged','Additions'],ylabel='Linear RV',ylim=(0,.26),title='Centered')
a.legend(frameon=False,fontsize=7)
f.tight_layout()
fig3=save(f,'FIG03_S2_GEO_SPATIAL_MATCH')

f,axs=plt.subplots(1,2,figsize=(8,3.1))
vals=[28494,10776,127975]
l=['G28 reused','New MPS','Still unsupported']
bars=axs[0].barh(l,vals,color=[C[0],C[2],'#adad9e'])
axs[0].invert_yaxis()
axs[0].bar_label(bars,labels=[f'{v:,}' for v in vals],padding=3,fontsize=8)
axs[0].set(title='G30 coverage',xlabel='10 m centers',xlim=(0,155000))
labels=['Objects','Terrain','S2','Terrain + S2']
values=[int(w['n']) for w in joint]
bars=axs[1].barh(labels,values,color=['#8a7099',C[1],C[0],'#9a8d79'])
axs[1].invert_yaxis()
axs[1].bar_label(bars,labels=[f'{v:,}' for v in values],padding=3,fontsize=8)
axs[1].set(title='Remaining input support',xlabel='10 m centers',xlim=(0,124000))
for a in axs:
    a.xaxis.set_major_locator(MultipleLocator(50000))
    a.xaxis.set_major_formatter(FuncFormatter(lambda n, _: ('0' if n==0 else f'{n/1000:.0f}k')))
f.tight_layout()
fig4=save(f,'FIG04_MISSION_SUPPORT')

sects=[
('Mac MPS実測と適用範囲',[
'固定Q1モデルで10,776セルを追加推論し、既存G28の28,494セルとUIDで結合した。共通39,270セルは候補167,245セルの23.48%。既存セルと新規セルは別のID集合で、64Dの値は保存済み配列と一致した。','MPS呼び出し88回の内訳は追加85回とパリティ3回。保存済みA・B・結合窓の最大絶対差は0。32重複セルの一致と、64バンドGeoTIFFのUID整列・マスク・NaN除外を回読した。新規学習0、今回の回収で新規推論0。','保留安全は既存の6,360セルで、追加は0。新規セルの5,805は元モデルの訓練地理近傍と重なる。追加範囲は地域内の記述的適用として扱う。物理支持が得られたセルだけを表示し、未適用セルはNoData。'
],fig4,'図1｜実推論の適用範囲と、未準備セルの入力支持不足。'),
('39,270セルの三者PCA',[
'同じ39,270セルでPC1〜3累積寄与率は、中心化でS2 95.15%、AE 56.20%、GeoFM GEO 96.52%。軸標準化後は94.82%、49.54%、92.53%。中心化の有効ランクは順に2.51、13.26、2.49。GEOの軸標準化後は3.38。','追加10,776セルに限ると中心化GEOのPC1〜3累積は97.44%、有効ランクは1.94。既存G28の共通集合とは分布と支持条件が異なるので、差をモデル改善や一般化の指標として扱わない。','S2とAEの全域167,245セルでの既存比較はG29参照用に残した。今回の主要比較は、GeoFMまで観測支持が揃う39,270セル。保存済みPCAの寄与率・累積値を回読し、新たな基底適合を行っていない。'
],fig1,'図2｜PC1〜10の累積寄与率。実線は結合集合、破線は追加のみ。'),
('10m分布図とPCA-RGB',[
'閉域Viewerは結合・追加の各集合、中心化・軸標準化の各条件について、S2・AE・GEOの10m PCA-RGBとPC1〜3の単独分布を収録している。保存済みPNG48枚と12パネルの整合を検査した。公開Viewerと図版は4×4区画の粗集計。128セル未満の区画は色を抑制した。','PCA基底と対称分位点スケールは表現ごとに独立。PC1→R、PC2→G、PC3→Bと表示し、RGB色や同番号PCに表現間の同じ意味を付与しない。個別64D・原座標・精密地図はMac閉域。実ブラウザ検収は未実施。'
],fig2,'図3｜中心化PCA-RGB。白灰色は表示抑制。精密図は閉域Viewer。'),
('S2–GEOの同地点対応',[
'39,270セルの中心化PC1同地点Pearson r=0.425。表現全体の対応を表すlinear RVは0.191、地形と建物・農地筆リンクの要約を線形残差化すると0.020。追加セルだけではRVが0.133から0.003。軸標準化時の結合集合PC1 rは−0.230で、独立基底の並びと向きにも依存する。','類似した累積寄与率の下でも、変動の空間配置は部分的に対応する。条件付けは入力に由来する共変動への感度を記述するもので、地形や地物の因果効果を識別しない。固定GEOは推論時に近傍S2を隠すが、学習目標はS2再構成。','G14の独立景観境界は未取得。景観分類精度NOT_TESTED、モデル採用HOLD。全域ミッションはMISSION_OPEN。残る127,975セルは地形・S2・地物の各支持と同時欠落を別管理する。'
],fig3,'図4｜独立PC基底の同地点相関と、条件付けによるRV感度。')
]
title='G30｜39,270共通セルの三者PCAとS2–GEO対応'
css='body{margin:0;background:#edf4f0;color:#183b35;font:16px/1.75 system-ui}main{max-width:940px;margin:auto;padding:2rem;background:white}img{max-width:100%}h1,h2{color:#09736b}'
doc=f'<!doctype html><html lang="ja"><meta charset="utf-8"><title>{title}</title><style>{css}</style><main><h1>{title}</h1><p>{run.name} · MISSION_OPEN</p>'
md=f'# {title}\n\nRun `{run.name}` · MISSION_OPEN\n'
for h,paras,n,cap in sects:
    md+=f'\n## {h}\n\n'+'\n\n'.join(paras)+f'\n\n![{cap}]({n})\n'
    b=base64.b64encode((d/n).read_bytes()).decode()
    doc+=f'<h2>{h}</h2>'+''.join(f'<p>{html.escape(q)}</p>' for q in paras)+f'<figure><img alt="{html.escape(cap)}" src="data:image/png;base64,{b}"><figcaption>{cap}</figcaption></figure>'
(d/'G30_FINAL_REPORT_JA.md').write_text(md)
(d/'G30_FINAL_REPORT_JA.html').write_text(doc+'</main></html>\n')
font=FontProperties(fname='/System/Library/Fonts/Supplemental/Arial Unicode.ttf')
matplotlib.rcParams['pdf.fonttype']=42
with PdfPages(d/'G30_FINAL_REPORT_JA.pdf',metadata={'Title':title,'Subject':run.name}) as pdf:
    for j,(head,paras,n,cap) in enumerate(sects,1):
        f=plt.figure(figsize=(8.27,11.69))
        f.text(.09,.95,'LIT Phase5 / G30 FINAL PARTIAL INFERENCE',fontsize=12,color='#097c70')
        f.text(.09,.908,head,fontproperties=font,fontsize=23)
        f.text(.09,.87,run.name,fontsize=9)
        y=.83
        for para in paras:
            line='';w=0
            for ch in para:
                step=2 if ord(ch)>127 else 1
                if w+step>88:
                    f.text(.09,y,line,fontproperties=font,fontsize=10.5)
                    line='';w=0;y-=.023
                line+=ch;w+=step
            f.text(.09,y,line,fontproperties=font,fontsize=10.5);y-=.046
        low=.107;top=min(.54,y-.03)
        assert top>.22
        a=f.add_axes([.09,low,.82,top-low])
        a.imshow(plt.imread(d/n));a.axis('off')
        f.text(.09,.078,cap,fontproperties=font,fontsize=8.9)
        f.text(.91,.049,f'{j} / {len(sects)}',ha='right',fontsize=8.8)
        pdf.savefig(f);plt.close(f)
