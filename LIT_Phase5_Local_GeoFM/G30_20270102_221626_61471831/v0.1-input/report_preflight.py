"""Render the pre-MPS G30 technical release from verified aggregate tables."""
from pathlib import Path
from io import BytesIO
import base64
import csv
import hashlib
import json
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties

root=Path(__file__).resolve().parents[1]
s,p,release=root/'safe',root/'restricted',root/'release_v0_1'
def read(name):return json.loads((s/name).read_text())
def tab(name):
    with (s/name).open() as f:return list(csv.DictReader(f))
t=read('TERRAIN_RESULT.json'); a=read('G30_INPUT_ACCEPTANCE.json')
g=read('DEM_SOURCE_GAP_QA.json'); req=read('DEM_ACQUISITION_SCOPE.json')
pr=tab('PHYSICAL13_PARITY.csv'); causes=tab('COVERAGE_REASONS.csv')
palette=['#137b73','#5f9f86','#6e87ac','#be9062','#b46b67','#aaaaaa','#7c728c']
def save(fig,name):
    fig.savefig(release/(name+'.png'),dpi=145,bbox_inches='tight',facecolor='white')
    fig.savefig(release/(name+'.svg'),bbox_inches='tight',facecolor='white')
    plt.close(fig)
    return name+'.png'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#173f39','text.color':'#173f39','font.size':9})
f,axs=plt.subplots(1,2,figsize=(7.9,3.1))
labels=['Nominal ROI','500m + 560m extent','Valid terrain halo','Input QA (total)','G28 inferred']
vals=[t['nominal'],t['nominal_complete_kernel_extent'],t['nominal_all_terrain_halo_valid'],a['g28_reused']+a['additional'],a['g28_reused']]
bars=axs[0].barh(labels[::-1],vals[::-1],color=palette[:5][::-1])
axs[0].bar_label(bars,labels=[f'{v:,}' for v in vals[::-1]],padding=3,fontsize=8)
axs[0].set(xlim=(0,199000),title='Observed support and current inference',xlabel='10 m centers')
why=['Edge extent','Terrain mask','S2 support','Object evidence']
counts=[int(causes[i]['exclusive']) for i in [2,3,4,6]]
b=axs[1].barh(why[::-1],counts[::-1],color=[palette[i] for i in [2,3,4,6]][::-1])
axs[1].bar_label(b,labels=[f'{v:,}' for v in counts[::-1]],padding=3,fontsize=8)
axs[1].set(xlim=(0,132000),title='Exclusive residual blockers',xlabel='10 m centers')
f.tight_layout()
fig1=save(f,'FIG01_INPUT_SUPPORT')
f,ax=plt.subplots(figsize=(7.9,3.0))
labels=['TPI 150','TPI 500','Elevation SD 50']
vals=[float(pr[i]['max_abs']) for i in [5,6,7]]
bars=ax.barh(labels,vals,color=[palette[0],palette[1],palette[2]])
ax.set(xlim=(0,5.9e-7),title='Physical13 replay · maximum absolute differences',xlabel='Numerical error (native variable units)')
ax.bar_label(bars,labels=[f'{v:.2e}' for v in vals],padding=3)
ax.text(.04,-.32,'Other 10 bands: exact numerical agreement. All 13 band masks: zero disagreements.',transform=ax.transAxes,fontsize=8)
f.tight_layout()
fig2=save(f,'FIG02_PARITY')
m=np.load(p/'NATIVE_INPUT.npz',allow_pickle=False)['reason']
n=np.load(p/'SOURCE_SUPPORT.npz',allow_pickle=False)
nom=n['nominal']; h,w=nom.shape
r,c=np.indices(nom.shape); blocks=4*(r*4//h)+(c*4//w)
frac=[]
for j in range(16):
    group=nom&(blocks==j)
    ans=int(group.sum())
    frac.append([(int((group&layer).sum())/ans if ans>=128 else np.nan) for layer in (n['geometric'],n['terrain_supported'],m==2)])
f,axs=plt.subplots(1,3,figsize=(7.9,2.8))
for j,(ax,name) in enumerate(zip(axs,['Kernel extent','Valid terrain context','Additional input QA'])):
    z=np.array(frac)[:,j].reshape(4,4)
    ax.imshow(z,vmin=0,vmax=1,cmap='YlGn')
    ax.set(xticks=[],yticks=[],title=name)
    for (i,k),v in np.ndenumerate(z):
        if np.isfinite(v):ax.text(k,i,f'{v:.0%}',ha='center',va='center',color='white' if v>.55 else '#1b3e38',fontsize=8)
f.tight_layout()
fig3=save(f,'FIG03_COARSE_SUPPORT')

sections=[
('入力支持の拡張',[
'候補ROIは167,245セル。G28で推論済みの28,494セルを引き継いだ。保存済み5m広域DEMと56セル地形窓・500m円形演算を実格子で合成した。地形支持を満たす中心は52,038、地形と2017年S2支持を満たす追加候補は19,589。','既存G10の幾何・全体支持条件で確認できたH27建物とFude2021の両方に正リンクを持つ10,776セルを新規入力として固定した。リンクのないセルを観測上の地物ゼロに置き換えていない。追加群のうちQ1訓練地理近傍と重なるのは5,805、保留安全への追加は0。','G16D/G28既存96中心の13×36入力・マスクと32重複の一致を回読した。CodexではPyTorch Xbyak Error 11が発生。通常Mac MPS用の単一ランナーに固定した。追加本処理85回とパリティ3回を予定し、この版の追加実行数は0。'],fig1,'図1　入力の適格範囲と、追加推論の適格条件を満たさない原因。'),
('Physical13の数値再現',[
'Drive上のC11完全版から、1,261×1,203の5m DEM、431×402の元13バンドとT1b・T4bを回収し、登録SHAに一致した。5m有限差分、50・150・500m円形近傍、各5m子セルの90%基準、4画素の10m集約、TR比のSD500下限0.1を再現した。','既存フットプリントでは13バンドのマスク差0。10バンドは数値の完全一致。残り3バンドの最大差は4.77×10⁻⁷。既存値と無効マスクを維持し、フットプリント外で13バンド有効の10mセル96,003を閉域GeoTIFFに生成した。','地形条件の元定義は近傍有効率90%。500m核に実測欠損が一つもない厳密条件は別フラグで保持した。ROI外の値を直接補間したり、原DEMに存在しない画素を有効と見なしたりしていない。'],fig2,'図2　アーカイブ元のPhysical13に対する全13バンドのパリティ。'),
('残る観測不足と取得範囲',[
f"56セルと500m核の合成幾何では、必要5m画素のうち既存DEM矩形外が{g['required_outside_extent']:,}、矩形内無効が{g['required_inside_extent_invalid']:,}。対象3次メッシュ{req['selected_third_meshes']}件と不足マスクは閉域に保存した。",
f"既存の03・13メッシュの別版GMLを53件回収し、C11と同じUTM格子へ再投影した。重複{g['paired_overlap']:,}画素でRMSEは{g['rmse_difference_m']:.3f}m、最大差{g['max_abs_difference_m']:.2f}m。調製版もC11と異なり、追加ソースとしては採用を保留した。",
'次の原本はC11の2025-06-20調製版か、標高基準と重複数値の互換性を確認できるDEM5A。既存GEE登録はCodexのネットワークから回読不能。国土地理院の標準配布は最新提供版のため、2025-06-20版の取得を確認済みとは扱わない。','DEMだけでなく、残るS2近傍と建物・農地筆観測支持を別に解消する必要がある。G30の全域ミッションはMISSION_OPEN。G14独立景観境界なし、分類精度NOT_TESTED、採用HOLD。実ブラウザはGUI_NOT_VERIFIED。'],fig3,'図3　4×4粗集計。正確な座標と調達メッシュはMac閉域。'),
]
title='G30｜Physical13広域再現と追加推論の入力検収'
css='body{background:#edf4ef;color:#183d36;font:16px/1.8 system-ui}main{margin:auto;padding:2rem;max-width:960px;background:white}img{max-width:100%}h1,h2{color:#0b6b60}'
def embedded(n):return base64.b64encode((release/n).read_bytes()).decode()
head='<!doctype html><html lang="ja"><meta charset="UTF-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>'+css+'</style><main>'
body=f'<h1>{title}</h1><p>{root.name} · 入力検収版 · MISSION_OPEN</p>'
md=f'# {title}\n\n{root.name} · 入力検収版 · MISSION_OPEN\n'
for label,paras,pic,cap in sections:
    body+=f'<h2>{label}</h2>'+''.join(f'<p>{q}</p>' for q in paras)+f'<figure><img alt="{cap}" src="data:image/png;base64,{embedded(pic)}"><figcaption>{cap}</figcaption></figure>'
    md+=f'\n## {label}\n\n'+'\n\n'.join(paras)+f'\n\n![{cap}]({pic})\n'
(refs:='国土地理院配布条件 https://service.gsi.go.jp/kiban/app/faq/')
md+='\n'+refs+'\n'
(release/'G30_INPUT_REPORT_JA.md').write_text(md)
(release/'G30_INPUT_REPORT_JA.html').write_text(head+body+f'<p>{refs}</p></main></html>\n')
(release/'G30_SUPPORT_VIEWER_PUBLIC.html').write_text(head+'<h1>G30 入力支持 Viewer</h1><p>入力適格と推論済みを区別した4×4粗集計。</p>'+''.join(f'<details><summary>{cap}</summary><img alt="{cap}" src="data:image/png;base64,{embedded(pic)}"></details>' for _,_,pic,cap in sections)+'</main></html>\n')
# Private display is exact on the nominal grid; its PNG never enters release.
from PIL import Image
arr=np.zeros((*nom.shape,4),np.uint8)
for i,col in enumerate(palette,1):
    arr[m==i]=[*(int(col[k:k+2],16) for k in (1,3,5)),255]
buf=BytesIO()
Image.fromarray(arr).save(buf,format='PNG')
legend=''.join(f'<li><b style="color:{col}">■</b> {row["state"]} {row["exclusive"]}</li>' for col,row in zip(palette,causes))
(p/'G30_SUPPORT_VIEWER_PRIVATE.html').write_text(head+f'<h1>G30 閉域 入力支持</h1><p>10m格子。追加適格は推論結果と区別。</p><img style="width:680px;image-rendering:pixelated" alt="入力支持" src="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"><ul>{legend}</ul></main></html>\n')
font=FontProperties(fname='/System/Library/Fonts/Supplemental/Arial Unicode.ttf')
matplotlib.rcParams['pdf.fonttype']=42
with PdfPages(release/'G30_INPUT_REPORT_JA.pdf',metadata={'Title':title,'Subject':root.name}) as pdf:
    for i,(label,paras,pic,cap) in enumerate(sections,1):
        f=plt.figure(figsize=(8.27,11.69))
        f.text(.09,.95,'LIT Phase5 / G30 INPUT ACCEPTANCE',fontsize=12,color='#137b73')
        f.text(.09,.907,label,fontproperties=font,fontsize=23,color='#183c36')
        f.text(.09,.872,root.name,fontsize=9)
        y=.827
        for para in paras:
            line='';width=0
            for ch in para:
                step=2 if ord(ch)>127 else 1
                if width+step>88:
                    f.text(.09,y,line,fontproperties=font,fontsize=10.5)
                    y-=.023
                    line='';width=0
                line+=ch;width+=step
            f.text(.09,y,line,fontproperties=font,fontsize=10.5)
            y-=.046
        low=.115; top=min(.54,y-.025)
        a=f.add_axes([.09,low,.82,top-low])
        a.imshow(plt.imread(release/pic));a.axis('off')
        f.text(.09,.09,cap,fontproperties=font,fontsize=8.6)
        f.text(.91,.048,f'{i} / {len(sections)}',ha='right',fontsize=8.6)
        pdf.savefig(f);plt.close(f)
