"""Draw audited public figures and owner-only measured figures separately."""
import base64,hashlib,json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import markdown
import numpy as np
import os

os.umask(0o077)
safe=Path(__file__).resolve().parent
run=safe.parent
secret=run/"restricted"
pub=json.loads((safe/"G27E_PUBLIC_DATA.json").read_text())
priv=json.loads((secret/"G27E_PRIVATE_DATA.json").read_text())
assert pub["access"]=="PUBLIC_AGGREGATE" and priv["access"]=="LOCAL_TRUSTED_PRIVATE" and secret.stat().st_mode&0o077==0
prfig=secret/"figures"
prfig.mkdir(mode=0o700)
cm=ListedColormap(["#7abfaf","#d49b68","#90a6d5"])
ink="#173437";teal="#147b70";warm="#b76f47"
def save(f,folder,n):
    for ext in ("png","svg"):f.savefig(folder/(n+"."+ext),dpi=126,bbox_inches="tight")
    plt.close(f)
def choose(data,win):return next(c for c in data["collections"] if c["descriptor"]["window_id"]==win and
        c["descriptor"]["context_mode"]=="TARGET_HIDDEN_GEO_CONTEXT")
def figset(doc,folder,private):
    q1=choose(doc,"Q1_A" if private else "Q1_UNION")
    q3=choose(doc,"Q3_B1")
    pick=q3
    indexes="rows" if private else "macros"
    scorefield="pc_score" if private else "pc_macro_mean"
    colorfield="local_cluster_id" if private else "dominant_local_id"
    f,axs=plt.subplots(1,2,figsize=(7.8,2.8),layout="constrained")
    for a,c in zip(axs,(q1,q3)):
        z=np.array([r[scorefield]["CENTER"] for r in c[indexes]])
        color=[r[colorfield] for r in c[indexes]]
        a.scatter(z[:,0],z[:,1],c=color,cmap=cm,vmin=0,vmax=2,s=22 if private else 72,edgecolor=ink,linewidth=.5)
        a.axhline(0,color="#d3dddb",lw=.8);a.axvline(0,color="#d3dddb",lw=.8)
        a.set(title=c["descriptor"]["window_id"],xlabel="PC1",ylabel="PC2")
    save(f,folder,"FIG01_PCA_SCATTER")
    f,axs=plt.subplots(1,2,figsize=(7.8,2.8),layout="constrained",sharey=True)
    for a,c in zip(axs,(q1,q3)):
        fit=c["fits"]["CENTER"];x=np.arange(1,11)
        a.bar(x,fit["variance"],color=teal,width=.6)
        a.plot(x,fit["variance"],":",color=ink,lw=1)
        a.plot(x,fit["cumulative"],"-o",color=warm,label="Cumulative",ms=3)
        a.set(title=c["descriptor"]["window_id"]+" / rank "+f'{fit["effective_rank"]:.2f}',xlabel="PC",xticks=x,ylim=(0,1.06))
    axs[0].set_ylabel("Explained share")
    axs[1].legend(frameon=False,fontsize=7,loc="center right")
    save(f,folder,"FIG02_VARIANCE")
    f,axs=plt.subplots(1,2,figsize=(7.8,2.8),layout="constrained")
    for a,mode in zip(axs,("RAW","AXIS_ZSCORE")):
        x=np.asarray([r["components" if private else "band_means"][mode] for r in pick[indexes]])
        limit=max(1e-6,float(abs(x).max()))
        im=a.imshow(x,aspect="auto",cmap="RdBu_r",vmin=-limit,vmax=limit,interpolation="nearest")
        a.set(title=mode.replace("_"," "),xlabel="64 latent axes" if private else "8 groups of 8 axes",
              ylabel="Center" if private else "4 × 4 macro")
        f.colorbar(im,ax=a,shrink=.82)
    save(f,folder,"FIG03_COMPONENTS")
    coords="local_rc" if private else "schematic"
    sh=tuple(np.max([r[coords] for r in pick[indexes]],axis=0)+1)
    f,ax=plt.subplots(figsize=(3.5,3.2),layout="constrained")
    grid=np.empty(sh)
    for r in pick[indexes]:grid[tuple(r[coords])]=r[colorfield]
    ax.imshow(grid,cmap=cm,vmin=0,vmax=2,interpolation="nearest")
    for a,b in np.ndindex(sh):ax.text(b,a,str(int(grid[a,b])),ha="center",va="center",fontsize=7)
    ax.scatter(0,0,marker="s",facecolors="none",edgecolors=ink,s=420 if private else 1400)
    ax.set(title="Q3 B1 · local IDs",xticks=[],yticks=[])
    save(f,folder,"FIG04_LOCAL_GRID")
    f,axs=plt.subplots(1,3,figsize=(7.8,2.5),layout="constrained")
    for i,a in enumerate(axs):
        for r in pick[indexes]:grid[tuple(r[coords])]=r[scorefield]["CENTER"][i]
        limit=max(1e-6,float(abs(grid).max()))
        im=a.imshow(grid,cmap="RdBu_r",vmin=-limit,vmax=limit,interpolation="nearest")
        a.set(title=f"PC{i+1}",xticks=[],yticks=[]);f.colorbar(im,ax=a,shrink=.70)
    save(f,folder,"FIG05_SPATIAL_PC")
figset(pub,safe,False)
figset(priv,prfig,True)
f,ax=plt.subplots(figsize=(7.8,1.6),layout="constrained")
ax.axis("off")
for i,(name,sub) in enumerate([("Data Adapter","Frozen arrays"),("Analysis Engine","PCA per window"),("Visualization","Linked selection"),("Integration Bridge","Read-only contract")]):
    ax.text(.12+i*.25,.63,name,ha="center",color=ink,weight="bold",transform=ax.transAxes,fontsize=9)
    ax.text(.12+i*.25,.36,sub,ha="center",transform=ax.transAxes,fontsize=8)
    if i<3:ax.text(.245+i*.25,.51,"→",transform=ax.transAxes,ha="center",color=teal,fontsize=13)
save(f,safe,"FIG06_BOUNDARY")
sections=[
 ("独立研究モジュールと実測の再利用",[
 "G17 Q1は96中心の和集合と元の8×8窓2つを表示でき、可視・GEO・全遮断を選べる。G18-2 Q3はGEOの8×8窓4つ。密な中心のユニーク数は352。部分窓は和集合と重複するため独立標本に数えない。",
 "Data Adapterは保存済み配列、マスク、G23局所ID、G26の根拠、G27の来歴をSHAで固定した。既存G27、Workbench、原本は不変。学習、モデル推論とも0回。"
 ],["FIG06_BOUNDARY"]),
 ("PCAと寄与率の数値検収",[
 "13集合の中心化・軸標準化で計26 fit。中心化Q1 GEOの有効ランク1.330、可視2.616。Q3 GEOの窓内は1.307〜2.028。全遮断はランク0で寄与率・累積値・スコアを未定義とした。",
 "各窓・各文脈でSVDを独立に計算。共分散固有値、直交性、寄与率総和、累積の単調性、PCスコア分散を照合した。主成分の符号は任意。既存AEの軸や入力因子の因果寄与と対応付けていない。"
 ],["FIG01_PCA_SCATTER","FIG02_VARIANCE"]),
 ("閉域のセル連動と配布版の集計",[
 "Mac閉域版は散布点・相対格子・64成分行をマウスとキーボードで連動し、PCスコア、局所ID、観測枠と実使用マスク、G26の根拠を表示する。ヒートマップのraw／軸z-scoreとPCA前処理は別制御。",
 "配布版の散布点・PC図は16中心の粗集計。ヒートマップは8成分ずつまとめた8群を粗集計し、個別行・座標・64D値を含まない。図の輪郭は集計セルの例で、景観境界を示さない。閉域版の原図はMacのrestrictedに保存。"
 ],["FIG03_COMPONENTS","FIG04_LOCAL_GRID","FIG05_SPATIAL_PC"]),
 ("統合契約・再現・判定",[
 "Integration Bridgeは窓とデータセットを明示した照会、選択と切替のコールバック、未確認の文脈をNULLに保つ手渡し契約を提供。公開版にraw APIはない。現在のViewerは自己完結・読み取り専用で、外部通信は行わない。",
 "両版のDOM試験で窓・マスク・PCA・選択連動を確認し、公開投影への点ID、全次元行、重複部分窓、点別PC値の挿入を拒否した。別経路のブラウザ接続は制限により未検収。",
 "PROVISIONAL、INDEPENDENT_REFERENCE_UNAVAILABLE、分類精度NOT_TESTED、正式採用HOLD。将来のWorkbench導入は別ゲート。READMEに配布版の再生成と、Mac閉域版を開いて点を選ぶ1手順を記載した。"
 ],[])
]
names={"FIG01_PCA_SCATTER":"PC1×PC2。点は模式区画の平均、色は窓内最多ID。",
       "FIG02_VARIANCE":"PC1〜PC10の寄与率、累積率、scree。",
       "FIG03_COMPONENTS":"raw／軸z-score。配布版は16中心×8成分群の集計。",
       "FIG04_LOCAL_GRID":"局所IDと選択例。配布版は4×4セルごとの最多ID。",
       "FIG05_SPATIAL_PC":"PC1/2/3の空間表示。配布版は16中心ごとの平均。",
       "FIG06_BOUNDARY":"独立4層と検収境界。根拠は固定後に接続する。"}
md=f"# G27-E｜Local GeoFM Embedding Explorer\n\nRun `{run.name}`\n"
for heading,text,figures in sections:
    md+="\n## "+heading+"\n\n"+"\n\n".join(text)+"\n"
    for name in figures:md+=f"\n![{names[name]}]({name}.png)\n\n{names[name]}\n"
md+="\n## 保存と契約\n\n- [Issue #87](https://github.com/wyan60/LIT/issues/87)\n- [実装規程](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G27E_EMBEDDING_EXPLORER_MODULAR_LIT_INTEGRATION_SPEC_20270102.md)\n"
stem="G27E_REPORT_JA"
(safe/(stem+".md")).write_text(md)
h=markdown.markdown(md)
for name in names:
    b=(safe/(name+".png")).read_bytes()
    h=h.replace(f'src="{name}.png"','src="data:image/png;base64,'+base64.b64encode(b).decode()+f'" data-source-sha256="{hashlib.sha256(b).hexdigest()}"')
(safe/(stem+".html")).write_text("""<!doctype html><html lang="ja"><meta charset="utf-8"><title>G27-E 技術報告</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{background:#f0f5f2;color:#153b37;font:16px/1.8 system-ui}main{max-width:850px;margin:2rem auto;padding:2rem;background:white}img{max-width:100%}h2{color:#096c63}</style><main>"""+h+"</main></html>\n")
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
with PdfPages(safe/(stem+".pdf"),metadata={"Title":"G27-E Embedding Explorer","Subject":run.name}) as pdf:
    for i,(title,paras,images) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.954,"LIT Phase5  /  G27-E",color=teal,fontsize=11)
        fig.text(.09,.91,title,fontproperties=font,fontsize=22,color=ink)
        fig.text(.09,.873,run.name,fontsize=9)
        y=.825
        for para in paras:
            s="";w=0
            for c in para:
                v=1 if ord(c)<128 else 2
                if w+v>75:
                    fig.text(.09,y,s,fontproperties=font,fontsize=10.8,color=ink);y-=.023;s="";w=0
                s+=c;w+=v
            fig.text(.09,y,s,fontproperties=font,fontsize=10.8,color=ink);y-=.043
        placements=([(0.09,.16,.82,.28)] if len(images)==1 else [(0.09,.38,.82,.20),(0.09,.13,.82,.20)] if len(images)==2
                else [(0.09,.38,.82,.19),(.11,.15,.27,.17),(.41,.135,.49,.18)])
        for name,(x,y0,w,h0) in zip(images,placements):
            ax=fig.add_axes([x,y0,w,h0]);ax.imshow(plt.imread(safe/(name+".png")));ax.axis("off")
            caption=names[name] if len(images)<3 else {"FIG03_COMPONENTS":"成分群 raw / z-score","FIG04_LOCAL_GRID":"局所ID","FIG05_SPATIAL_PC":"PC1–3の模式配置"}[name]
            fig.text(x,y0-.017,caption,fontproperties=font,fontsize=8,color=ink)
        fig.text(.91,.053,f"{i} / 4",ha="right",fontsize=8)
        pdf.savefig(fig);plt.close(fig)
