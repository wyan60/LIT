"""Build the G29 report and viewers from fixed result tables."""
from pathlib import Path
from io import BytesIO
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
from PIL import Image

RUN=Path(__file__).resolve().parents[1]
S,P=RUN/'safe',RUN/'restricted'
G28=RUN.parent.parent/'LIT_Phase5_G28_Runs/G28_20270102_203203_16f87ef6'
TEAL,INK,BLUE,OCHRE='#007d77','#153934','#426ca0','#b47647'

def rows(n):
    with (S/n).open() as f:
        return list(csv.DictReader(f))
def load(n):
    return json.loads((S/n).read_text())
def image64(raw):
    return 'data:image/png;base64,'+base64.b64encode(raw).decode()
def png(arr):
    b=BytesIO()
    Image.fromarray(arr).save(b,format='PNG',optimize=True)
    return image64(b.getvalue())
def save(fig,n):
    fig.savefig(S/(n+'.png'),dpi=145,bbox_inches='tight',facecolor='white')
    fig.savefig(S/(n+'.svg'),bbox_inches='tight',facecolor='white')
    plt.close(fig)
    return n+'.png'

coverage=load('G29_COVERAGE.json')
run=load('G29_RUN_MANIFEST.json')
prim=rows('SUPPORT_PRIMARY.csv')
blocks=rows('COVERAGE_BLOCKS.csv')
assoc=rows('SPATIAL_ASSOCIATION.csv')
block_eval=[r for r in rows('BUFFERED_BLOCKS.csv') if r['state']=='DESCRIPTIVE_BUFFERED']
pca=rows('PCA_SUMMARY.csv')
pc=rows('PCA_VARIANCE.csv')
coarse=rows('COARSE_RGB.csv')
full='FULL_NOMINAL_ROI_PAIRED_S2_AE'
common='DENSE_COMMON'
origins=('S2_10B','AE_RAW64','GEO_Q1')
names={'S2_10B':'S2 · 10 bands','AE_RAW64':'AE · Raw64','GEO_Q1':'GeoFM · GEO'}
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'font.size':9,'axes.labelcolor':INK,'text.color':INK})

f,axs=plt.subplots(1,2,figsize=(7.7,3.2),gridspec_kw={'width_ratios':[1.3,1]})
labels=['Grid edge','Invalid center','Invalid terrain neighbor']
values=[int(r['unsupported']) for r in prim[:3]]
bars=axs[0].barh(labels[::-1],values[::-1],color=[OCHRE,'#ad5d56',BLUE])
axs[0].bar_label(bars,labels=[f'{n:,}' for n in values[::-1]],padding=4)
axs[0].set(xlim=(0,90000),title='Exclusive exclusion causes',xlabel='10 m centers')
a=np.array([int(b['strict'])/int(b['n_roi']) if int(b['n_roi']) else np.nan for b in blocks]).reshape(4,4)
im=axs[1].imshow(a,vmin=0,vmax=1,cmap='YlGn',interpolation='nearest')
axs[1].set(xticks=[],yticks=[],title='Eligible fraction · coarse blocks')
for (i,j),v in np.ndenumerate(a):
    if np.isfinite(v): axs[1].text(j,i,f'{v:.0%}',ha='center',va='center',color='white' if v>.55 else INK)
f.colorbar(im,ax=axs[1],fraction=.05)
f.tight_layout()
fig1=save(f,'FIG01_COVERAGE')

f,axs=plt.subplots(1,2,figsize=(7.7,3.2),sharey=True)
for a,policy in zip(axs,['CENTER','ZSCORE']):
    for src,col in zip(origins,[BLUE,OCHRE,TEAL]):
        for pop,stroke in [(common,'-'),(full,'--')]:
            rr=[r for r in pc if r['origin']==src and r['policy']==policy and r['population']==pop]
            if not rr: continue
            a.plot([int(r['pc']) for r in rr],[100*float(r['cumulative']) for r in rr],stroke,color=col,label=names[src]+(' full ROI' if pop==full else ' common'))
    a.set(xlim=(1,10),ylim=(20,101),xlabel='PC count',title=policy)
    a.grid(axis='y',alpha=.25)
axs[0].set_ylabel('Cumulative variance (%)')
axs[1].legend(loc='lower right',fontsize=6.5,frameon=False)
f.tight_layout()
fig2=save(f,'FIG02_VARIANCE')

def matrix(pop,src,policy):
    group=[r for r in coarse if (r['population'],r['origin'],r['policy'])==(pop,src,policy)]
    arr=np.full((16,3),235,dtype=np.uint8)
    for r in group:
        if r['r']!='':
            arr[int(r['block'])]=[int(r[k]) for k in ('r','g','b')]
    return arr.reshape(4,4,3)

f,axs=plt.subplots(2,3,figsize=(7.7,4))
for j,src in enumerate(origins):
    for i,pop in enumerate((full,common)):
        a=axs[i,j]
        if i==0 and j==2:
            a.text(.5,.5,'No full ROI\nGeoFM embedding',ha='center',va='center',transform=a.transAxes,color='#55716e')
        else:
            a.imshow(matrix(pop,src,'CENTER'),interpolation='nearest')
        a.set(xticks=[],yticks=[])
        if i==0:a.set_title(names[src])
        if j==0:a.set_ylabel('Full ROI' if i==0 else 'Common 28,494')
f.tight_layout()
fig3=save(f,'FIG03_RGB')

f,axs=plt.subplots(1,2,figsize=(7.7,3.25))
xs=np.arange(2)
for j,(k,lab,col) in enumerate([('rv_raw','Raw',TEAL),('rv_conditioned','Conditioned',OCHRE),('rv_zscore','Axis z-score',BLUE)]):
    axs[0].bar(xs+(j-1)*.23,[float(r[k]) for r in assoc],.23,label=lab,color=col)
axs[0].set(xticks=xs,xticklabels=['Common','Heldout-safe'],ylabel='Linear RV',ylim=(0,.3),title='GEO–S2 correspondence')
axs[0].legend(frameon=False,fontsize=7)
x=np.arange(len(block_eval))
for j,(k,lab,col) in enumerate([('r2_geo','GEO',TEAL),('r2_terrain_object','Terrain + links',OCHRE),('r2_combined','Combined',BLUE)]):
    axs[1].bar(x+(j-1)*.23,[float(r[k]) for r in block_eval],.23,label=lab,color=col)
axs[1].set(xticks=x,xticklabels=[f"B{int(r['block'])+1:02}" for r in block_eval],ylabel='Skill vs training mean',ylim=(0,.47),title='Buffered heldout blocks')
axs[1].legend(frameon=False,fontsize=7)
f.tight_layout()
fig4=save(f,'FIG04_ASSOCIATION')

a,b=assoc
fs=[r for r in pca if r['population']==full and r['policy']=='CENTER']
sections=[
('全域候補の入力支持',[
'候補167,245セルのうち、再利用できる固定Q1 GeoFMは28,494セル（17.04%）。残る138,751セルを排他的に数えると、56セル窓が格子外に出る74,735、中心のPhysical13が無効1,286、近傍Physical13が無効62,730。S2が単独主因のセルは0。重複フラグは別表。','既存格子のROI外で全13バンドが有効なのは6セル。これらを含む実在データで56セル支持を適用しても適格集合は同一だった。登録済み1,000mバッファは標高DEM。凍結モデルに対応する拡張Physical13は選択照合した登録資産から確認できなかった。','建物・農地筆のリンクなしは観測上の不在と判定しない。入力成立とQ1評価purgeを分離し、保留域内で支持が完結する6,360セルを別扱い。G16DとG28の96中心と32重複の保存済み入力・潜在を照合した。'],fig1,'図1　欠落主因と適格率。全セル分布は閉域Viewerに収録。'),
('同一セルのPCAと比較範囲',[
f"名目ROIの全167,245セルでS2とAEの同一セル比較を新規実施。中心化のPC1〜3累積はS2 {float(fs[0]['pc3_cumulative_pct']):.2f}%、AE {float(fs[1]['pc3_cumulative_pct']):.2f}%。軸標準化、各PCの寄与と有効ランクは数表に収録。",
'G28共通28,494セルの三者は、中心化でS2 95.07%、AE 53.88%、GEO 96.35%。有効ランクは順に2.53、13.97、2.60。母集団が変わらないためG28のPCA基底・表・空間図を再利用した。全域GeoFMの列は欠測扱いとし、残域の補間は行わなかった。','S2は取得時の10m／20m帯域を持つ2017年派生10m格子。GEOは推論時に近傍S2を遮断しているが、S2再構成を学習目標にした固定モデルである。'],fig2,'図2　実線は共通28,494、破線は全域S2・AE。PC1〜10の累積。'),
('PC地図とRGB',[
'PC1→R、PC2→G、PC3→B。最大絶対負荷量を正に固定し、軸ごとの2〜98パーセンタイルから得た対称範囲で色を割り当てた。別母集団・表現ごとに独立な色尺度で、色の一致から地理的構造の対応は判定しない。','閉域Viewerは全域S2・AEと共通支持三者について、中心化／軸標準化のRGBマップとPC1〜3単独図を表示する。公開版の色は4×4区画の平均。128セル未満は表示を抑制した。'],fig3,'図3　中心化PCA-RGB。全域のGeoFMは未取得。'),
('GeoFMとS2の空間対応',[
f"共通セルのPC1同地点Pearson r={float(a['pc1_r']):.3f}、原軸linear RV={float(a['rv_raw']):.3f}。地形13とH27／農地筆リンクの個数・形状要約で線形残差化するとRVは{float(a['rv_conditioned']):.3f}。保留安全集合でも{float(b['rv_raw']):.3f}から{float(b['rv_conditioned']):.3f}。寄与率の近さに比べ位置対応は限定的で、条件付けに敏感だった。",
'地形と地物はモデル入力であり、残差化は因果寄与の推定ではない。保存PCの非クリップ範囲から元スコアを復元し、分散と表示値の一致を検証した。距離帯別比較では同じセルが複数ペアに現れるため、記述統計を報告した。','保留安全6,360セルを4ブロックで評価。各ブロックの線形写像はテストから112セル超の学習点で推定し、同じデータから求めた学習平均と比較した。GEO単独のスコアは0.049〜0.357。空間依存、元モデルの重複学習域、地物時点差を理由に独立な一般化は主張できない。'],fig4,'図4　RVの条件付き感度と、テストから560m支持を相互に分離した回帰診断。')
]
notes='G29-0はPASS。G29-Aは新規適格0のためNOT_RUN、学習更新・追加forwardとも0。G29-Bは共通支持の三者と全域二者で完了。完全な全域三者比較には、同一定義・同一格子の観測済みPhysical13の拡張、2017年S2支持、H27／2021農地筆の観測フットプリントが必要。独立景観境界未取得、分類精度NOT_TESTED、科学的採用HOLD。実ブラウザ検収はGUI_NOT_VERIFIED。'
css="body{margin:0;background:#eaf2ef;color:#153934;font:16px/1.75 system-ui}main{padding:2rem;max-width:960px;margin:auto;background:white}h1,h2{color:#00736b}img{max-width:100%;height:auto}figure{margin:1.6rem 0}table{border-collapse:collapse;width:100%}td,th{padding:.45rem;border-bottom:1px solid #b6cbc6;text-align:left}details{border-bottom:1px solid #b6cbc6;padding:.8rem}summary{cursor:pointer;color:#155f58}.mapgrid{display:grid;gap:.75rem;grid-template-columns:repeat(auto-fit,minmax(190px,1fr))}.mapgrid img{width:100%;image-rendering:pixelated}"
def page(title,body):
    return f'<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><style>{css}</style><main>{body}</main></html>\n'
def figure(f,cap):
    return f'<figure><img alt="{html.escape(cap)}" src="{image64((S/f).read_bytes())}"><figcaption>{html.escape(cap)}</figcaption></figure>'

title='G29｜全域10m入力支持とGeoFM–S2対応'
md=f'# {title}\n\nRun `{RUN.name}`\n'
h=f'<h1>{title}</h1><p>Run <code>{RUN.name}</code></p>'
for heading,paras,f,cap in sections:
    md+=f'\n## {heading}\n\n'+'\n\n'.join(paras)+f'\n\n![{cap}]({f})\n'
    h+=f'<section><h2>{heading}</h2>'+''.join(f'<p>{html.escape(p)}</p>' for p in paras)+figure(f,cap)+'</section>'
md+='\n## 判定\n\n'+notes+'\n'
h+='<h2>判定</h2><p>'+notes+'</p>'
(S/'G29_REPORT_JA.md').write_text(md)
(S/'G29_REPORT_JA.html').write_text(page(title,h))
public='<h1>G29 空間比較 Viewer</h1><p>公開集計 · 各図の色尺度は独立。10m共通支持と全域を分けて表示。</p>'
for pop,label in ((full,'全域 S2・AE'),(common,'共通28,494セル'),('HELDOUT_SAFE','保留安全6,360セル')):
    for policy in ('CENTER','ZSCORE'):
        public+=f'<details><summary>{label} · {policy}</summary><div class="mapgrid">'
        for src in origins:
            if pop==full and src=='GEO_Q1':continue
            public+=f'<figure><img alt="{names[src]}" src="{png(matrix(pop,src,policy))}"><figcaption>{names[src]}</figcaption></figure>'
        public+='</div></details>'
(S/'G29_VIEWER_PUBLIC.html').write_text(page('G29 公開 Viewer',public+figure(fig1,sections[0][3])))

sp=np.load(P/'G29_SUPPORT.npz',allow_pickle=False)
fm=np.load(P/'G29_FULL_SOURCE_PCA.npz',allow_pickle=False)
gm=np.load(G28/'restricted/native_maps/PRIVATE_PCA_MAPS.npz',allow_pickle=False)
shape=sp['roi'].shape
def native_layer(values,ids,is_pc=False):
    colors=np.rint((np.clip(values,-1,1)+1)*127.5).astype(np.uint8) if is_pc else values
    canvas=np.zeros((np.prod(shape),4),dtype=np.uint8)
    if is_pc: colors=np.repeat(colors[:,None],3,axis=1)
    canvas[ids,:3]=colors
    canvas[ids,3]=255
    return png(canvas.reshape(shape+(4,)))
def tile(label,uri):
    return f'<figure><img alt="{label}" src="{uri}"><figcaption>{label}</figcaption></figure>'
support=np.zeros(shape+(4,),dtype=np.uint8)
support[sp['roi']]=[170,170,170,255]
support[sp['primary']==1]=[79,112,155,255]
support[sp['primary']==2]=[174,99,86,255]
support[sp['primary']==3]=[180,133,79,255]
support[sp['strict']]=[0,124,112,255]
support[sp['heldout']]=[37,72,76,255]
private='<h1>G29 閉域 10m Viewer</h1><p>青＝外縁。赤＝中心地形欠損。茶＝近傍地形欠損。青緑＝適格、濃緑＝保留安全。各母集団・各表現のRGB尺度は独立。</p>'+tile('10m入力支持と保留域',png(support))
for pop,label,store in ((full,'全域 二者',fm),(common,'共通 28,494',gm),('HELDOUT_SAFE','保留安全 6,360',gm)):
    for policy in ('CENTER','ZSCORE'):
        for src in origins:
            if pop==full and src=='GEO_Q1':continue
            k=f'{pop}_{src}_{policy}'
            ids=store['uid'] if pop==full else store[k+'_uid']
            private+=f'<details><summary>{label} · {policy} · {names[src]}</summary><div class="mapgrid">'
            private+=tile('PCA-RGB',native_layer(store[k+'_rgb'],ids))
            values=store[k+'_pc']
            private+=''.join(tile('PC'+str(j+1),native_layer(values[:,j],ids,True)) for j in range(3))+'</div></details>'
(P/'G29_VIEWER_PRIVATE.html').write_text(page('G29 閉域 Viewer',private))
font=FontProperties(fname='/System/Library/Fonts/Supplemental/Arial Unicode.ttf')
matplotlib.rcParams['pdf.fonttype']=42
with PdfPages(S/'G29_REPORT_JA.pdf',metadata={'Title':title,'Subject':RUN.name}) as pdf:
    for j,(heading,paras,fig,caption) in enumerate(sections,1):
        f=plt.figure(figsize=(8.27,11.69))
        f.text(.09,.95,'LIT Phase5 / G29',fontsize=12,color=TEAL)
        f.text(.09,.906,heading,fontproperties=font,fontsize=23,color=INK)
        f.text(.09,.869,RUN.name,fontsize=9)
        body=paras+([notes] if j==4 else [])
        y=.83
        for para in body:
            line=''
            width=0
            for ch in para:
                weight=2 if ord(ch)>127 else 1
                if width+weight>88:
                    f.text(.09,y,line,fontproperties=font,fontsize=10.4,color=INK)
                    line=''
                    width=0
                    y-=.023
                line+=ch
                width+=weight
            f.text(.09,y,line,fontproperties=font,fontsize=10.4,color=INK)
            y-=.045
        low=.10
        top=min(.52,y-.022)
        if top<=.24: raise ValueError('report layout')
        a=f.add_axes([.09,low,.82,top-low])
        a.imshow(plt.imread(S/fig))
        a.axis('off')
        f.text(.09,.075,caption,fontproperties=font,fontsize=8.5,color=INK)
        f.text(.91,.045,f'{j} / {len(sections)}',ha='right',fontsize=9)
        pdf.savefig(f)
        plt.close(f)
