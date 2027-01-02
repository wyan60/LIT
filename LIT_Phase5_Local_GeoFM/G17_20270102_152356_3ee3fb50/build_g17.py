"""Build aggregate G17 publication and private spatial panels from frozen results."""
import base64
import csv
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import unicodedata
import zipfile

import markdown
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Rectangle
import numpy as np

os.umask(0o077)
root=Path(sys.argv[1])
safe,private=root/"safe",root/"restricted"

def read(path):
    return json.loads(path.read_text())

def csvread(name):
    with (safe/name).open() as f:return list(csv.DictReader(f))

def sha(b):
    return hashlib.sha256(b).hexdigest()

def put(name,content):
    (safe/name).write_text(content.rstrip()+"\n")

a=read(safe/"G17A_LOCK.json")
b=read(safe/"G17B_RUN_RECEIPT.json")
cfg=read(safe/"G17_ANALYSIS_PROTOCOL.json")
run_id=cfg["run_id"]
assert b["g17a_lock_sha"]==sha((safe/"G17A_LOCK.json").read_bytes()) and a["n"]==96
assert all(sha((safe/n).read_bytes())==x for n,x in a["measured_sha256"].items())
contexts=cfg["scope"]["contexts"]
visible,geo,blind=contexts
ink="#162d40";green="#147e71";colors=["#4a7197","#14867a"]
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
mpl.rcParams.update({"svg.fonttype":"path","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False})

def figs(fig,name,directory=safe):
    for ext in ("png","svg"):
        fig.savefig(directory/(name+"."+ext),dpi=118,facecolor="white")
    plt.close(fig)

stats=csvread("G17A_CONDITIONS.csv")
dist=csvread("G17A_DISTANCE_BANDS.csv")
blocks=csvread("G17A_COARSE_BLOCKS.csv")
b_values=csvread("G17B_INPUT_ASSOCIATIONS.csv")
labels=["Visible neighbors","GEO masked S2"]

with np.load(private/"G17A_PRIVATE_PCA.npz",allow_pickle=False) as x:
    rc=x["row_col"]
    arrays={n:x[n+"_pca"].reshape(8,12,3) for n in contexts[:2]}
    gradients={n:x[n+"_local_gradient"].reshape(8,12) for n in contexts[:2]}
extent=[rc[:,1].min()-.5,rc[:,1].max()+.5,rc[:,0].max()+.5,rc[:,0].min()-.5]
fig,axs=plt.subplots(2,4,figsize=(12,5.3),layout="constrained")
for row,m in enumerate(contexts[:2]):
    for col in range(4):
        ax=axs[row,col]
        values=arrays[m][:,:,col]/arrays[m][:,:,col].std() if col<3 else gradients[m]
        im=ax.imshow(values,extent=extent,origin="upper",cmap="BrBG" if col<3 else "magma",
                     vmin=-2 if col<3 else 0,vmax=2 if col<3 else 1.8)
        ax.set_title(labels[row]+" | "+(f"PC{col+1}" if col<3 else "10m edge change"),fontsize=9)
        ax.set_xlabel("grid column");ax.set_ylabel("grid row")
        fig.colorbar(im,ax=ax,shrink=.68)
figs(fig,"G17_PRIVATE_CELL_PCA_AND_EDGES",private)

fig,axes=plt.subplots(2,4,figsize=(9,4.2),layout="constrained",gridspec_kw={"width_ratios":[.95,1,1,1]})
for row,m in enumerate(contexts[:2]):
    l=axes[row,0];l.set_axis_off()
    l.text(.02,.75,labels[row],transform=l.transAxes,fontsize=10,fontweight="bold",color=colors[row])
    if row==0:
        l.add_patch(Rectangle((.04,.30),.63,.32,color="#4a7197",alpha=.52,transform=l.transAxes))
        l.add_patch(Rectangle((.34,.30),.63,.32,color="#36a38a",alpha=.50,transform=l.transAxes))
        l.text(.08,.19,"96 unique cells",transform=l.transAxes,fontsize=8)
        l.text(.08,.10,"32 shared cells",transform=l.transAxes,fontsize=8)
    else:
        l.text(.02,.46,"Six local blocks",transform=l.transAxes,fontsize=9)
        l.text(.02,.32,"16 cells per block",transform=l.transAxes,fontsize=8)
        l.text(.02,.18,"No site coordinates",transform=l.transAxes,fontsize=8)
    subset=[r for r in blocks if r["context"]==m]
    for j in range(3):
        ax=axes[row,j+1]
        mat=np.zeros((2,3))
        for v in subset:
            mat[int(v["relative_block_row"]),int(v["relative_block_col"])]=float(v[f"pc{j+1}_mean_sd"])
        im=ax.imshow(mat,cmap="BrBG",vmin=-1.5,vmax=1.5)
        ax.set(xticks=[],yticks=[],title=f"PC{j+1} block mean (SD)")
        for i in range(2):
            for k in range(3):ax.text(k,i,f"{mat[i,k]:.2f}",ha="center",va="center",fontsize=8)
        for spine in ax.spines.values():spine.set_visible(False)
fig.colorbar(im,ax=axes[:,1:].ravel().tolist(),location="bottom",shrink=.6,pad=.04,
             label="Within-condition centered score, averaged over each block")
figs(fig,"G17_PCA_BLOCKS")

fig,axes=plt.subplots(1,2,figsize=(8.4,3.5),layout="constrained")
for m,label,col in zip(contexts[:2],labels,colors):
    vals=[v for v in dist if v["context"]==m]
    X=list(range(5))
    axes[0].plot(X,[float(v["rms_euclidean_median"]) for v in vals],"-o",label=label,color=col)
    axes[0].fill_between(X,[float(v["rms_euclidean_p10"]) for v in vals],[float(v["rms_euclidean_p90"]) for v in vals],
                       alpha=.13,color=col)
axes[0].set(xticks=range(5),xticklabels=["10","10–20","20–40","40–60",">60"],xlabel="Geographic distance (m)",
            ylabel="Latent Euclidean / RMS",title="Median and 10th–90th percentiles")
axes[0].legend(frameon=False,fontsize=8)
obs=[float(v["hit_10m_in_latent_4nn"])*100 for v in stats if v["status"]=="MEASURED"]
null=[float(v["hit_null_mean"])*100 for v in stats if v["status"]=="MEASURED"]
axes[1].bar([-.16,.84],obs,width=.31,color=colors,label="Observed")
axes[1].bar([.16,1.16],null,width=.31,color="#a0aab1",label="Location permutation")
axes[1].set(xticks=[0,1],xticklabels=["Visible","GEO"],ylabel="Geographic 10m hits (%)",
            title="Among the four latent neighbors",ylim=(0,42))
axes[1].legend(frameon=False,fontsize=8,loc="upper left")
for ax in axes:ax.grid(axis="y",alpha=.19);ax.set_axisbelow(True)
figs(fig,"G17_LOCAL_DISTANCE")

fig,ax=plt.subplots(figsize=(8.3,3.4),layout="constrained")
for j,(m,label,col) in enumerate(zip(contexts[:2],labels,colors)):
    fields=[v for v in b_values if v["context"]==m]
    vals=[float(r["distance_bin_centered_rank_r"]) for r in fields]
    bars=ax.bar(np.arange(4)+(j-.5)*.27,vals,width=.25,color=col,label=label)
    ax.bar_label(bars,labels=[f"{v:.3f}" for v in vals],padding=2,fontsize=8)
ax.set(xticks=range(4),xticklabels=["Terrain13","S2 neighbors","H27 geometry","Fude geometry"],
       ylim=(0,.72),ylabel="Within-distance-band rank correlation",
       title="Input association diagnostic on frozen embeddings")
ax.legend(frameon=False);ax.grid(axis="y",alpha=.2);ax.set_axisbelow(True)
figs(fig,"G17_POSTHOC_ASSOCIATION")

sections=[
("96中心で見えた潜在空間",[
"G16Dの2タイルと結合窓から、32重複を一度だけ数えて96中心を確認。入力・マスク・3条件の64Dは保存済みの結合窓と完全一致した。追加学習・再推論は0回。G17-Aの結果を先にSHAで固定した。",
"有効ランクは可視条件2.62、地理文脈のみのGEO条件1.33。分散の第1主成分比は可視68.1%、GEO94.6%だった。全遮断では全点が同じベクトルとなり、PCA・距離順位・近傍を非定義とした。",
"PCA3は全64Dの距離順位を可視ρ 0.991、GEOρ 0.993で保存した一方、4近傍Jaccardは0.744、0.551。GEOで4×4ブロックを一つ外すと、PC1の最悪方向一致は0.998、3次元部分空間は0.795だった。",
"可視とGEOの距離順位はρ 0.778、潜在4近傍集合の一致は0.192。可視S2の有無で近傍構造が変わる。各条件のPCA軸は独立に推定し、符号・軸は共通の地理意味を持たない。図は16中心ずつの粗集計。"],
"G17_PCA_BLOCKS"),
("近接・不連続と空間支持",[
"10 m隣接が潜在4近傍に含まれる割合は、可視29.4%、GEO35.9%。999回の位置置換による平均は約3.8%。PC1のMoran Iは可視0.559、GEO0.564。位置置換はこの窓内の配置の記述的対照。",
"GEOでは10 mペアの距離中央値0.092に対し60 m超は0.922（各条件内RMS単位）。ただし10 m距離の90パーセンタイルは1.053で、近接していても大きく異なる点がある。",
"水平方向のタイル所属切替でのGEO距離中央値は0.072、その他の水平エッジは0.093。可視では0.271と0.220。タイルの切替線に両条件共通の跳躍は見られない。景観境界を測った値ではない。",
"G15のQ1複合同時GEOは約100 m疎点で有効ランク2.69、100 m隣接ヒット12.5%。G17は混合地物の文脈を意図的に含む10 m小窓。距離尺度・対象選択が違うため、数値差を解像度の効果に帰属しない。"],
"G17_LOCAL_DISTANCE"),
("事後照合と一般性の限界",[
"距離帯を揃えた潜在距離との順位相関は、GEOで農地筆0.583、地形0.536、建物0.090。近傍S2は可視0.274からGEO0.050に低下し、GEOの10 m限定では−0.119。単一の分光構造が保たれるという説明と整合しない。",
"地形・農地筆は学習入力由来。GEOでの関係はこの窓の説明候補だが、因果や独立精度は未検証。選定条件、年次の違い、地形と農地筆の同時変化が残る。建物の関連が弱いことから建物の寄与がないとは判断できない。",
"Knowledge Coreの谷戸地形、LIT-LIの歴史土地利用と航空写真、G2-04の指標別評価設計を事後回読。旧資料の時点・支持は一致せず、96中心に真値を結合していない。G2-04のNDVI標本内回帰を景観・炭素の精度や係数へ移用していない。",
"次の識別課題は、別地点を事前に選び、地形差を揃えた農地筆の対照でこの対応が再現するか。別地域・128D・別目的関数は独立の検証設計とする。G14の独立境界なしと景観精度NOT_TESTEDを維持した。"],
"G17_POSTHOC_ASSOCIATION")]
md=f"# LIT Phase5 G17 64D埋め込みの事後解釈\n\n`{run_id}`  /  EXPLORATORY・NOT_TESTED\n"
for title,paras,fig in sections:
    md+=f"\n## {title}\n\n"+"\n\n".join(paras)+f"\n\n![{title}]({fig}.png)\n"
md+="\n根拠の由来・観測年・支持範囲・使用しなかった判断は G17_EVIDENCE_MATRIX.csv と G17_REFERENCE_INDEX.json を参照。正確な空間図はMac閉域に保持。\n"
put("G17_REPORT_JA.md",md)
put("G17_METHOD_LIMITATIONS.md","""# G17 方法と限界

G16Dの保存済みA/Bの入力・マスク・埋め込みを、固定されたセル順に従って結合窓と照合した。64Dは条件ごとに中心化し、Shannonエントロピーに基づく有効ランク、実測共分散のスペクトル、距離・空間自己相関を計算した。PC1〜3の符号は最大絶対値の負荷量を正にした。少数の局所サンプルでの軸は、別条件・別地点の同名PCと対応しない。全遮断の定数条件は近傍やPCAが定義されないため除外した。

距離帯は10、(10,20]、(20,40]、(40,60]、60超m。ペアの距離は条件内全ペアのRMSで割った。10 mグラフは上下左右の接続のみ。位置を999回置換して配置の参照分布を計算した。空間自己相関や選ばれた窓を考慮すると、置換を地域外への統計的推論に使えない。ペアはアンカーを共有し、独立標本数ではない。

入力との比較は、既存入力をモデルに戻す活動ではなく、保存済み配列から条件別に距離を計算する事後診断。Terrain13、四方向のS2、H27と農地筆の幾何記述子・正のスロット数を使用。距離帯の調整は各距離配列の全ペア順位から同じ帯の平均順位を引き、その残差相関を求めた。距離以外の交絡を同時に制御した分析ではない。

G17-Aの全CSVをSHAで固定した後にKnowledge Core・G2-04を参照した。地域名、既存分類、原単位・係数・別モデルの重みを埋め込みに入れていない。独立境界や同時期の独立真値が検収できていないので、景観区分、外部地域への移転、64Dと128Dの一般性は未検証。全域推論やモデルの再学習は実施していない。
""")
put("G17_NEXT_STUDY.md","""# G17後の反証計画（未実施）

1. 別地点・別地域を潜在値を見る前に固定し、地形差と距離を揃えた農地筆の有無・形状差がG17の対応を再現するか確認する。建物密度と時点・観測支持も層化する。独立した現地資料または判読資料の適否を先に確認し、元の学習入力量との整合性と独立観測の検証を別々に測る。
2. 追加の実験許可が得られた後、同じ地域分割・支持で64D対128Dまたは地理関係を目的とする別の自己教師契約を一度に一要因として比較する。再構成誤差、局所近傍の保持、有効ランクをあらかじめ定義し、再構成の改善による意味採択は行わない。
""")
meta=dict(run_id=run_id,start=a["start"],end=datetime.now().astimezone().isoformat(),
    technical_state="G17-A_PASS_G17-B_EXPLORATORY_G17-C_DESIGN",science="NOT_TESTED",
    independent_boundary="INDEPENDENT_REFERENCE_UNAVAILABLE",new_training_updates=0,new_inference_calls=0,
    models_loaded=0,full_region_cells_inferred=0,input_centers=96,saved_arrays_used=3,
    environment=dict(numpy=np.__version__,matplotlib=mpl.__version__,device="Mac CPU; archived G16D MPS arrays"),
    a_sha=sha((safe/"G17A_LOCK.json").read_bytes()),b_sha=sha((safe/"G17B_RUN_RECEIPT.json").read_bytes()),
    evidence_matrix_sha=sha((safe/"G17_EVIDENCE_MATRIX.csv").read_bytes()),source_receipt_sha=cfg["upstream"]["reference_git_blobs"],
    elapsed_seconds={"a":a["seconds"],"b":b["seconds"]},public_points="4x4 block means only",
    private_maps=["G17_PRIVATE_CELL_PCA_AND_EDGES.png","G17_PRIVATE_CELL_PCA_AND_EDGES.svg"],
    knowledge_injection=False,archive_status="LOCAL_BUILD_THEN_REMOTE_VERIFICATION")
put("G17_RUN_MANIFEST.json",json.dumps(meta,ensure_ascii=False,indent=2))

def lines(para,width=42):
    line="";current=0
    for t in re.findall(r"[A-Za-z0-9_./+–×~,%-]+|.",para):
        n=sum(1 if unicodedata.east_asian_width(ch) in "WF" else .61 for ch in t)
        if line and current+n>width:
            yield line.rstrip()
            line="";current=0
        if line or t.strip():
            line+=t;current+=n
    if line:yield line

with PdfPages(safe/"G17_REPORT_JA.pdf",metadata={"Title":"LIT Phase5 G17 64D埋め込みの事後解釈","Subject":run_id}) as pdf:
    for page,(title,paras,name) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.09,.95,"LIT Phase5 / G17",fontproperties=font,color=green,fontsize=12)
        fig.text(.09,.909,title,fontproperties=font,color=ink,fontsize=25)
        fig.text(.09,.879,run_id+"  /  2027-01-02",fontsize=9,color="#4a7197")
        y=.826
        for para in paras:
            for line in lines(para):
                fig.text(.09,y,line,fontproperties=font,fontsize=10.7,color=ink)
                y-=.019
            y-=.018
        assert y>.35,(page,y)
        ax=fig.add_axes([.08,.098,.84,.275])
        ax.imshow(plt.imread(safe/(name+".png")))
        ax.set_axis_off()
        fig.text(.09,.051,"LIT Phase5 / Technical report",color=green,fontsize=8.5)
        fig.text(.91,.051,f"{page} / {len(sections)}",ha="right",color=ink,fontsize=8.5)
        pdf.savefig(fig);plt.close(fig)

html=markdown.markdown(md)
images={}
for _,_,name in sections:
    png=(safe/(name+".png")).read_bytes()
    data=base64.b64encode(png).decode()
    assert sha(base64.b64decode(data,validate=True))==sha(png)
    html=html.replace(f'src="{name}.png"',f'src="data:image/png;base64,{data}"')
    images[name+".png"]=sha(png)
assert html.count('src="data:image/png;base64,')==3
put("G17_REPORT_JA.html","""<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT Phase5 G17</title>
<style>body{margin:0;background:#edf7f5;color:#162d40;font:16px/1.85 system-ui,sans-serif}
main{max-width:850px;margin:auto;background:white;padding:2rem 5vw}h2{color:#147e71}img{width:100%;height:auto}</style>
</head><body><main>"""+html+"</main></body></html>")
put("G17_VALIDATION_LOG.json",json.dumps(dict(embedded_png_sha256=images,g17a_lock_verified_after_b=True,
     private_map_location="Mac restricted, not archived in public ZIP",count_unique_centers=96,
     html_browser_display="NOT_VERIFIED",pdf_pages=3,new_training_or_inference_calls=0),indent=2))
files=sorted(f for f in safe.iterdir() if f.is_file() and f.name!="SHA256SUMS")
put("SHA256SUMS","\n".join(f"{sha(f.read_bytes())}  {f.name}" for f in files))
archive=root/f"LIT-{run_id}-v0.1.zip"
with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED) as z:
    for f in files+[safe/"SHA256SUMS"]:z.write(f,f.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert all(z.read(n)==(safe/n).read_bytes() for n in z.namelist())
archive.with_suffix(".zip.sha256").write_text(f"{sha(archive.read_bytes())}  {archive.name}\n")
print(f"G17: {len(files)+1} source-safe artifacts, ZIP {archive.stat().st_size} bytes")
