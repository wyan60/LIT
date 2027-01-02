"""Render final G28 interpretation and coarse graphics from frozen native results."""
import base64,csv,hashlib,json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import markdown
import numpy as np

d=Path(__file__).resolve().parent
root=d.parent
m=json.loads((d/"G28_FINAL_RUN_MANIFEST.json").read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def csvrows(name):
    with (d/name).open(newline="") as f:return list(csv.DictReader(f))
def outcsv(name,values):
    with (d/name).open("x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(values[0]));w.writeheader();w.writerows(values)
saved=root/"restricted/native_maps/PRIVATE_PCA_MAPS.npz"
assert sha(saved)==m["private_output_sha256"][saved.name]
summary=csvrows("PCA_SUMMARY.csv")
geo=csvrows("SPATIAL_DIAGNOSTICS.csv")
ink="#193838";teal="#197d72";amber="#b6784d";steel="#5679ad"
primary=("S2_10B","AE_RAW64","GEO_Q1")
figs={}
def save(f,n):
    for ext in ("png","svg"):f.savefig(d/(n+"."+ext),dpi=126,bbox_inches="tight")
    plt.close(f)
    figs[n]=d/(n+".png")
cells=[]
with np.load(saved,allow_pickle=False) as p:
    sh=tuple(p["shape"])
    for scope in ("DENSE_COMMON","HELDOUT_SAFE"):
        for method in ("CENTER","ZSCORE"):
            for source in (*primary,"VISIBLE_Q1"):
                prefix=f"{scope}_{source}_{method}"
                ids=p[prefix+"_uid"];u=p[prefix+"_pc"]
                r,c=np.unravel_index(ids,sh)
                ix=(r*4//sh[0])*4+(c*4//sh[1])
                for block in range(16):
                    v=u[ix==block]
                    # Fixed 4x4 display bins. Only broad groups with >=128 centers
                    # contribute RGB; no UID, raster origin, or geographic coordinates.
                    allowed=len(v)>=128
                    ave=np.round(v.mean(0,dtype=float),3) if allowed else None
                    rgb=np.rint(np.clip(127.5*(ave+1),0,255)).astype(int) if allowed else None
                    cells.append(dict(scope=scope,policy=method,source=source,coarse_index=block+1,
                        n_centers=len(v),public_state="AGGREGATED" if allowed else "SUPPRESSED_LT128",
                        pc1_norm=ave[0] if allowed else "",pc2_norm=ave[1] if allowed else "",pc3_norm=ave[2] if allowed else "",
                        r=int(rgb[0]) if allowed else "",g=int(rgb[1]) if allowed else "",b=int(rgb[2]) if allowed else ""))
outcsv("G28_COARSE_PCA_RGB.csv",cells)
fig,axes=plt.subplots(1,3,figsize=(7.8,2.65),layout="constrained")
for source,ax in zip(primary,axes):
    a=np.full((4,4,3),.94)
    for x in cells:
        if (x["scope"],x["policy"],x["source"],x["public_state"])==("DENSE_COMMON","CENTER",source,"AGGREGATED"):
            a.reshape(16,3)[x["coarse_index"]-1]=np.array([x[k] for k in "rgb"])/255
    ax.imshow(a,interpolation="nearest");ax.set(title=source,xticks=[],yticks=[])
fig.suptitle("PCA RGB on matched cells · coarse 4 × 4 blocks",fontsize=11,color=ink)
save(fig,"FIG04_COARSE_RGB")

fig,axs=plt.subplots(1,2,figsize=(7.8,2.7),layout="constrained",sharey=True)
for ax,population in zip(axs,("DENSE_COMMON","HELDOUT_SAFE")):
    for pos,policy,col in ((-.16,"CENTER",teal),(.16,"ZSCORE",amber)):
        r=[next(x for x in geo if x["population"]==population and x["origin"]==name and x["policy"]==policy and x["band"]=="LE100") for name in (*primary,"VISIBLE_Q1")]
        ax.bar([i+pos for i in range(4)],[100*float(x["pca3_distance_4nn_retained"]) for x in r],.30,color=col,label=policy)
    ax.set(xticks=range(4),xticklabels=["S2","AE","GEO","Visible"],ylim=(0,75),title=population.replace("_"," "))
    ax.spines[["top","right"]].set_visible(False)
axs[0].set_ylabel("Latent 4-NN retained by PCA3 (%)")
axs[1].legend(frameon=False,fontsize=7)
save(fig,"FIG05_NEIGHBOR_RETENTION")

fig,axes=plt.subplots(1,3,figsize=(7.7,2.55),layout="constrained")
for ax,j in zip(axes,(1,2,3)):
    grid=np.full((4,4),np.nan)
    for x in cells:
        if (x["scope"],x["policy"],x["source"],x["public_state"])==("DENSE_COMMON","CENTER","GEO_Q1","AGGREGATED"):
            grid.ravel()[x["coarse_index"]-1]=x[f"pc{j}_norm"]
    im=ax.imshow(grid,cmap="RdBu_r",interpolation="nearest",vmin=-1,vmax=1)
    ax.set(title=f"Q1 GEO · PC{j}",xticks=[],yticks=[])
fig.colorbar(im,ax=list(axes),shrink=.7,label="Coarse normalized mean")
save(fig,"FIG06_COARSE_PC")

ps=[
("ネイティブ実測と評価支持",[
 "固定Q1 Transformer（学習アンカー342）を、候補ROI 167,245セルのうち支持条件に合格した28,494セルに適用した。ROIの17.04%。GEOと可視の両モードを同一セル順で取得。学習更新0回で、この回収でもモデル推論・PCA・元資料検収を繰り返していない。",
 f"Mac MPS 480 forwardの内訳は本処理446回、パリティ34回。7チャンクをSHAとUIDで閉じ、14検査の最大絶対差は{m['max_abs_diff']:.0f}。MPSセッションの記録時刻差は{m['native_session_wall_seconds']:.3f}秒。前処理や報告生成はこの時間に含めない。",
 "Q1の保留支持が完全な6,360セルを別集計。22,017セルは訓練地理の近傍支持と重なる。全域比較は同一地域内の有効セルでの記述的適用で、外部地域の性能検証を含まない。"
 ],"FIG01_SUPPORT","図1｜全域候補、入力適格、保留域内で支持が完結するセル。"),
("三者の寄与率と表現の集中",[
 "同一28,494セル上のPC1〜3累積寄与率は、中心化でS2 95.07%、AE 53.88%、GeoFM GEO 96.35%。軸標準化後は94.74%、47.92%、92.34%。中心化GEOの有効ランクは2.60、軸標準化2.98ではなく3.45。AEは13.97／16.00。",
 "GEOの保留安全支持6,360セルではPC1〜3累積96.60%／92.50%、有効ランク2.63／3.34。中心化GEOの4粗ブロックでは有効ランク1.64〜2.69。G17局所96中心の1.33より全適格集合の値が高く、地理的支持と前処理への感度がある。",
 "中心化した可視GeoFMはPC1〜3累積91.45%、有効ランク3.04。可視入力に近傍S2を含むので、副比較として扱う。旧C11のS2全域軸標準化96.0617%は別母集団の歴史参照。"
 ],"FIG02_VARIANCE","図2｜主比較三者の累積寄与率。中心化と軸z-score後を分離。"),
("RGBと空間分布の読み方",[
 "三者は同一セルを使い、PCAの基底は表現ごとに別計算した。PC1→R、PC2→G、PC3→B。各軸の符号と対称分位点スケールを固定し、色は各表現内の相対分布を示す。別表現のRGB色とPC番号に直接対応する意味を付与しない。",
 "閉域Viewerには整列済みの10m PCA-RGB、PC1〜3単独図、支持・訓練近傍マスクを収録した。配布版では4×4の広域ブロック平均を表示し、128中心未満の色を抑制した。精密地図、点別64D、重みは閉域。"
 ],"FIG04_COARSE_RGB","図3｜三者の中心化PCA-RGBの粗集計。各図で独立の色尺度。"),
("近傍構造と研究判断",[
 "固定1024中心で、中心化GEOの全64DとPC1〜3の距離順位相関は0.9988。一方、埋め込み内の4近傍保持は42.6%（保留安全支持48.7%）。これは縮約前後の近傍保持で、地理的な分類精度を測る指標ではない。",
 "中心化の4近傍保持はS2 47.4%、AE 18.0%、GeoFM可視46.2%。軸標準化後のGEOは39.5%。累積寄与率・距離順位・局所近傍の一致には異なる感度がある。分散集中を情報量や地理的意味の優劣に換算しない。",
 "G14/G24の独立参照未取得、景観分類精度NOT_TESTED、正式採用HOLD。G25はLIT全体の次期地域展開。既存G27-E・Workbenchは無変更。実ブラウザ検収は別。"
 ],"FIG05_NEIGHBOR_RETENTION","図4｜PCA3が元の埋め込み4近傍を保持した割合。")]
# The report is a new derivative of numeric evidence. Historical tables, fit
# and archived rasters remain byte-identical.
ps[1][1][0]=ps[1][1][0].replace("軸標準化2.98ではなく3.45","軸標準化後は3.45")
ps.append(("GeoFM GEOのPC1〜3分布",[
 "中心化GEOのPC1、PC2、PC3を個別に表示する。数表は同一足場、前処理、地理区分ごとに固定済みの分散・距離診断・RGB尺度を揃えた。観測地物とモデル出力の関連は入力共有を伴い、独立検証には使わない。",
 "候補の82.96%は今回の入力支持条件で推論対象外。欠測域を補間していない。保留支持は限定域のため、候補ROI全面への一般化は未検証。"
 ],"FIG06_COARSE_PC","図5｜GEO PC1〜3の正規化済み粗集計。"))
t="| 対象 | 前処理 | セル | 有効ランク | PC1 | PC1〜3 |\n|---|---|---:|---:|---:|---:|\n"
for x in summary:
    if x["population"] not in ("DENSE_COMMON","HELDOUT_SAFE"):continue
    t+=f"| {x['population']} {x['origin']} | {x['policy']} | {int(x['n']):,} | {float(x['effective_rank']):.3f} | {float(x['pc1_pct']):.2f}% | {float(x['pc3_cumulative_pct']):.2f}% |\n"
md=f"# G28｜固定Q1とS2・AEの共通セルPCA 最終報告\n\nRun `{root.name}`\n"
for title,paras,image,cap in ps:
    md+="\n## "+title+"\n\n"+"\n\n".join(paras)+f"\n\n![{cap}]({image}.png)\n\n{cap}\n"
md+="\n## PCA実測表\n\n"+t+"\n## 参照\n\n- [G28実行規程とIssue #88](https://github.com/wyan60/LIT/issues/88#issuecomment-8305797540)\n"
(d/"G28_FINAL_REPORT_JA.md").write_text(md)
h=markdown.markdown(md,extensions=["tables"])
for _,_,name,_ in ps:
    p=d/(name+".png"); enc=base64.b64encode(p.read_bytes()).decode()
    h=h.replace(f'src="{p.name}"',f'src="data:image/png;base64,{enc}" data-source-sha256="{sha(p)}"')
(d/"G28_FINAL_REPORT_JA.html").write_text("""<!doctype html><html lang="ja"><meta charset="utf-8"><title>G28 最終報告</title><meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{background:#eef5f0;color:#193838;font:16px/1.8 system-ui}main{background:white;max-width:850px;margin:1.5rem auto;padding:2rem}img{max-width:100%;display:block}h1,h2{color:#09665b}table{border-collapse:collapse}th,td{border-bottom:1px solid #bdd4c8;padding:.3em .6em}</style><main>"""+h+"</main></html>\n")
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
with PdfPages(d/"G28_FINAL_REPORT_JA.pdf",metadata={"Title":"G28 final report","Subject":root.name}) as pdf:
    for i,(h,paras,name,caption) in enumerate(ps,1):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.952,"LIT Phase5  /  G28 FINAL",color=teal,fontsize=12)
        fig.text(.09,.904,h,fontproperties=font,fontsize=23,color=ink)
        fig.text(.09,.87,root.name,fontsize=9)
        y=.824
        for para in paras:
            line="";w=0
            for c in para:
                u=1 if ord(c)<128 else 2
                if w+u>72:
                    fig.text(.09,y,line,fontproperties=font,fontsize=10.6,color=ink);y-=.024;line="";w=0
                line+=c; w+=u
            fig.text(.09,y,line,fontproperties=font,fontsize=10.6,color=ink);y-=.046
        box=fig.add_axes([.075,.145,.85,.31]);box.imshow(plt.imread(d/(name+".png")));box.axis("off")
        fig.text(.09,.12,caption,fontproperties=font,fontsize=9,color=ink)
        fig.text(.91,.05,f"{i} / {len(ps)}",ha="right",fontsize=9)
        pdf.savefig(fig);plt.close(fig)
