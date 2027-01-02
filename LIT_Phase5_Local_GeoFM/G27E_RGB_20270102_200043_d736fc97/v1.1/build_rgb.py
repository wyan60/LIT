"""Make G27-E's separate PCA-RGB addendum from saved Q1 vectors only."""
import base64
import csv
from datetime import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.colors import ListedColormap
from matplotlib.font_manager import FontProperties
import markdown
import numpy as np

os.umask(0o077)
here=Path(__file__).resolve().parent
run=here.parent
secret=run/"restricted"
ws=here.parents[2]
g17=ws/"LIT_Phase5_G17_Runs/G17_20270102_152356_3ee3fb50/safe"
g19=ws/"LIT_Phase5_G19_Runs/G19_20270102_165400_82fe9361/safe"
g23=ws/"LIT_Phase5_G21_G24_Runs/G21_G24_20270102_173745_9b443951/G23_20270102_173745_9b443951"
g27e=ws/"LIT_Phase5_G27E_Runs/G27E_20270102_193615_f72fe64d/safe"
def stamp():return datetime.now().astimezone().isoformat()
def read(p):return json.loads(p.read_text())
def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def seal(p,x):
    with p.open("x") as f:json.dump(x,f,indent=2,ensure_ascii=False,allow_nan=False);f.write("\n")
def ledger(p):
    return next(row.split()[0] for row in (p.parent/"SHA256SUMS").read_text().splitlines() if row.split()[-1]==p.name)
def table(p,rows):
    with p.open("x",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)

start=stamp()
archive=read(g19/"G19_PRE_ANALYSIS_LOCK.json")
loader=g19/"analyze_g19.py"
pins={loader:archive["code_sha256"]}
for n,h in archive["source_sha256"].items():
    if any(t in n for t in ("G16C_","G17_ANALYSIS_PROTOCOL","G17A_CONDITIONS","/Q1/native_v1/TWO_GROUP_SIMULTANEOUS.pt")):
        pins[ws/n]=h
for p in (g23/"safe/G23_RUN_MANIFEST.json",g27e/"G27E_VIEWER_PUBLIC.html",g27e/"MODULE_MANIFEST.json"):
    pins[p]=ledger(p)
labels_p=g23/"restricted/G23_LOCAL_LABELS.npz"
pins[labels_p]=read(g23/"safe/G23_RUN_MANIFEST.json")["archive_labels_sha256"]
for p,h in pins.items():
    assert sha(p)==h,p.name
    if "restricted" in p.parts:
        assert p.parent.stat().st_mode&0o077==0 and p.stat().st_uid==p.parent.stat().st_uid and not p.is_symlink()
seal(here/"INPUT_LOCK.json",{"fixed_at":stamp(),"protocol_sha256":sha(here/"CONFIG.json"),
    "code_sha256":sha(Path(__file__)),"sources_sha256":{str(p.relative_to(ws)):h for p,h in pins.items()}})
spec=importlib.util.spec_from_file_location("verified_g19",loader)
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
rc,_,_,z=g.read_q1()
with np.load(labels_p,allow_pickle=False) as f:
    assert np.array_equal(f["Q1_UNION_rc"],rc)
    y=f["Q1_UNION_labels"]
assert len(rc)==96 and len(np.unique(rc,axis=0))==96 and set(y)=={0,1,2}
r,c=(rc-rc.min(0)).T
assert r.max()==7 and c.max()==11
assert len({(int(i),int(j)) for i,j in zip(r,c)})==8*12
with (g17/"G17A_CONDITIONS.csv").open(newline="") as f:
    baseline={a["context"]:a for a in csv.DictReader(f)}
def normalize(s):
    low,high=np.quantile(s,[.02,.98],axis=0,method="linear")
    m=np.maximum(abs(low),abs(high))
    u=np.clip(np.divide(s,m,out=np.zeros_like(s),where=m>0),-1,1)
    return u,low,high,m
def byte(u):
    return np.rint(np.clip(127.5*(u+1),0,255)).astype(np.uint8)
assert byte(np.array([-2.,-1.,0.,1.,2.])).tolist()==[0,0,128,255,255]
assert np.array_equal(normalize(np.zeros((96,3)))[0],np.zeros((96,3)))
out={};rows=[]
for name,mode in (("VISIBLE",g.VISIBLE),("GEO",g.GEO)):
    a=z[mode].astype(float)
    centered=a-a.mean(0)
    _,s,v=np.linalg.svd(centered,full_matrices=False)
    anchor=np.argmax(abs(v),axis=1)
    v*=np.where(v[np.arange(v.shape[0]),anchor]<0,-1,1)[:,None]
    assert np.all(v[np.arange(v.shape[0]),anchor]>0)
    spectra=s**2/(len(a)-1)
    scores=centered@v[:3].T
    ratio=spectra/spectra.sum()
    assert np.isclose(ratio.sum(),1)
    np.testing.assert_allclose(np.linalg.eigvalsh(np.cov(centered,rowvar=False))[::-1],spectra,atol=1e-10,rtol=1e-10)
    np.testing.assert_allclose(np.var(scores,axis=0,ddof=1),spectra[:3],atol=1e-10)
    assert np.isclose(float(baseline[mode]["pc1_share"]),ratio[0],atol=1e-12)
    assert np.isclose(float(baseline[mode]["pc3_cumulative"]),ratio[:3].sum(),atol=1e-12)
    u,low,high,m=normalize(scores)
    display=np.empty((8,12,3));display[r,c]=u
    scoregrid=np.empty_like(display);scoregrid[r,c]=scores
    assert np.all((u>=-1)&(u<=1))
    out[name]={"u":display,"scores":scoregrid,"rgb":byte(display)}
    for j,ch in enumerate("RGB"):
        rows.append(dict(condition=name,pc=j+1,channel=ch,explained_pct=ratio[j]*100,cumulative_pct=ratio[:j+1].sum()*100,
          p02=low[j],p98=high[j],symmetric_limit=m[j],normalized_min=u[:,j].min(),normalized_max=u[:,j].max(),
          encoded_min=int(byte(u[:,j]).min()),encoded_max=int(byte(u[:,j]).max()),
          clipped_low=int((scores[:,j]<-m[j]).sum()),clipped_high=int((scores[:,j]>m[j]).sum())))
table(here/"PCA_RGB_NORMALIZATION.csv",rows)
labels=np.empty((8,12),dtype=int);labels[r,c]=y
with (secret/"Q1_PCA_RGB_RELATIVE_GRID.npz").open("xb") as f:
    np.savez_compressed(f,G23_local_id=labels,**{k+"_"+v:a for k,rgb in out.items() for v,a in rgb.items()})
summary={}
for name,a in out.items():
    u=a["u"].reshape(2,4,3,4,3).mean(axis=(1,3))
    summary[name]={"u":u,"rgb":byte(u)}
g23_coarse=np.zeros((2,3),dtype=int)
coarse=[]
for i,j in np.ndindex(2,3):
    sl=labels[i*4:(i+1)*4,j*4:(j+1)*4]
    counts=np.bincount(sl.ravel(),minlength=3)
    g23_coarse[i,j]=int(counts.argmax())
    coarse.append(dict(block_row=i+1,block_col=j+1,n=16,modal_local_id=int(counts.argmax()),
         modal_fraction=counts.max()/16,**{f"{k}_{ch}":int(summary[k]["rgb"][i,j,t]) for k in summary for t,ch in enumerate("RGB")}))
table(here/"COARSE_RGB_SUMMARY.csv",coarse)
assert all(sha(p)==v for p,v in pins.items())

font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
ink="#193643"; teal="#05786b"
color=ListedColormap(["#70b8a8","#e5a573","#9fb1df"])
def save(fig,d,n):
    for suf in ("png","svg"):fig.savefig(d/f"{n}.{suf}",dpi=140,bbox_inches="tight")
    plt.close(fig)
def draw(data,ly,d,priv):
    prefix="PRIVATE_" if priv else ""
    fig,axs=plt.subplots(1,3,figsize=(8.3,2.4),layout="constrained")
    for ax,k,title in zip(axs,("VISIBLE","GEO","G23"),("Visible PCA-RGB","GEO PCA-RGB","G23 provisional IDs")):
        if k=="G23":
            ax.imshow(ly,cmap=color,vmin=0,vmax=2,interpolation="nearest")
            for i,j in np.ndindex(ly.shape):ax.text(j,i,str(ly[i,j]),ha="center",va="center",fontsize=6 if priv else 10)
        else:ax.imshow(data[k]["rgb"],interpolation="nearest")
        ax.set(title=title,xticks=[],yticks=[])
    ftitle="8 × 12 aligned 10 m centers" if priv else "2 × 3 schematic  /  16 centers per block"
    fig.suptitle(ftitle,color=ink,fontsize=11)
    save(fig,d,prefix+"FIG01_RGB_AND_G23")
    fig,axs=plt.subplots(2,3,figsize=(8.3,3.7),layout="constrained")
    for i,k in enumerate(("VISIBLE","GEO")):
        for j,ch in enumerate("RGB"):
            im=axs[i,j].imshow(data[k]["u"][:,:,j],cmap="RdBu_r",vmin=-1,vmax=1,interpolation="nearest")
            vals=rows[i*3+j]
            axs[i,j].set(title=f"{k.title()} · PC{j+1} → {ch}\n{vals['explained_pct']:.2f}%   limit ±{vals['symmetric_limit']:.3f}",
                         xticks=[],yticks=[])
    fig.colorbar(im,ax=list(axs.ravel()),shrink=.7,label="Normalized score")
    save(fig,d,prefix+"FIG02_COMPONENT_MAPS")
draw(summary,g23_coarse,here,False)
draw(out,labels,secret,True)
proof=dict(run_id=run.name,version="1.1.0-static-rgb",start=start,end=stamp(),state="TECHNICAL_PASS",
    model_calls=0,optimizer_updates=0,paired_centers=96,private_grid=[8,12],public_grid=[2,3],
    qa=["Same Q1 coordinates/order for both contexts and G23","Q1 archived source/lock hashes",
        "Covariance eigenspectrum matches each SVD","Sign anchors positive","G17 PC1 and cumulative PC3 match",
        "Zero-to-middle-gray and clipping tests","Original sources byte-identical after generation"],
    source_lock_sha256=sha(here/"INPUT_LOCK.json"),private_npz_sha256=sha(secret/"Q1_PCA_RGB_RELATIVE_GRID.npz"),
    independent_reference="INDEPENDENT_REFERENCE_UNAVAILABLE",landscape_accuracy="NOT_TESTED",formal_adoption="HOLD")
seal(here/"RUN_MANIFEST.json",proof)

table_md="| 条件 | PC→色 | 寄与率 | p02 | p98 | 対称幅 ±M | 正規化 min〜max | 8-bit min〜max | クリップ下／上 |\n"
table_md+="|---|---|---:|---:|---:|---:|---:|---:|---:|\n"
for a in rows:
    table_md+=f"| {a['condition']} | PC{a['pc']}→{a['channel']} | {a['explained_pct']:.2f}% | {a['p02']:.4f} | {a['p98']:.4f} | {a['symmetric_limit']:.4f} | {a['normalized_min']:.3f}〜{a['normalized_max']:.3f} | {a['encoded_min']}〜{a['encoded_max']} | {a['clipped_low']}/{a['clipped_high']} |\n"
paragraphs=[
 "G17のQ1可視・GEOとG23の同じ96中心を位置順で照合した。和集合の8×12はMac閉域。公開図は16中心単位の2×3模式集計で、RGBはクリップ済み正規化値の平均、G23は最多局所IDを表示する。",
 "各条件の64Dを平均中心化して独立にPCA。各PCの最大絶対負荷量（同率なら先頭）を正にし、PC1→R、PC2→G、PC3→Bとした。G17のPC1・PC3累積寄与率を再現し、共分散固有値との一致も確認した。",
 "各条件・PCでp02とp98を線形分位点として計算し、M=max(|p02|,|p98|)を採用。u=clip(PC/M,−1,1)、8-bit=rint(127.5×(u+1))。0は128。条件ごとの色は各条件内の相対位置を表す。",
 "G23の区分はPROVISIONAL。異なるPCAで同じRGBが同じ軸や景観を表す根拠はない。独立景観参照なし、分類精度NOT_TESTED、正式採用HOLD。学習・モデル推論は0回。"
]
md=f"# G27-E｜PCA-RGB局所分布・静的補遺\n\nRun `{run.name}`\n\n"
md+="\n\n".join(paragraphs)+f"\n\n![配布用RGB模式図](FIG01_RGB_AND_G23.png)\n\n## 単独PCと正規化\n\n![単独PCの配布用模式図](FIG02_COMPONENT_MAPS.png)\n\n{table_md}"
(here/"REPORT_JA.md").write_text(md)
html=markdown.markdown(md,extensions=["tables"])
for n in ("FIG01_RGB_AND_G23","FIG02_COMPONENT_MAPS"):
    p=here/(n+".png")
    html=html.replace('src="'+p.name+'"','src="data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()+'" data-source-sha256="'+sha(p)+'"')
(here/"REPORT_JA.html").write_text("""<!doctype html><html lang="ja"><meta charset="UTF-8"><title>G27-E PCA-RGB補遺</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;background:#edf5f0;color:#193643;font:16px/1.8 system-ui}main{background:white;max-width:920px;margin:2rem auto;padding:2rem}img{max-width:100%}h1,h2{color:#086958}table{border-collapse:collapse;font-size:.82em}th,td{border-bottom:1px solid #c5d8d2;padding:.32em .52em}</style><main>"""+html+"</main></html>\n")
def paragraph(fig,txt,y):
    line="";width=0
    for ch in txt:
        units=1 if ord(ch)<128 else 2
        if width+units>75:
            fig.text(.09,y,line,fontproperties=font,fontsize=10.4,color=ink);y-=.024;line="";width=0
        line+=ch;width+=units
    fig.text(.09,y,line,fontproperties=font,fontsize=10.4,color=ink)
    return y-.042
with PdfPages(here/"REPORT_JA.pdf",metadata={"Title":"G27-E PCA-RGB supplement","Subject":run.name}) as pdf:
    for n,heading in enumerate(("同一96中心のPCA-RGB","単独PC・正規化パラメータ"),1):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.951,"LIT  /  G27-E PCA-RGB",color=teal,fontsize=12)
        fig.text(.09,.90,heading,fontproperties=font,fontsize=22,color=ink)
        fig.text(.09,.864,run.name,fontsize=9,color=ink)
        yy=.81
        for txt in (paragraphs[:2] if n==1 else paragraphs[2:]):
            yy=paragraph(fig,txt,yy)
        image=fig.add_axes([.075,.18 if n==1 else .315,.85,.38 if n==1 else .26])
        image.imshow(plt.imread(here/("FIG01_RGB_AND_G23.png" if n==1 else "FIG02_COMPONENT_MAPS.png")));image.axis("off")
        if n==2:
            a=fig.add_axes([.085,.10,.84,.17]);a.axis("off")
            t=a.table(cellText=[[q["condition"],f'PC{q["pc"]} → {q["channel"]}',f'{q["explained_pct"]:.2f}%',
                                f'{q["p02"]:.4f}',f'{q["p98"]:.4f}',f'{q["symmetric_limit"]:.4f}',
                                f'{q["encoded_min"]}–{q["encoded_max"]}'] for q in rows],
                      colLabels=["Mode","PC → RGB","Share","p02","p98","±M","Byte range"],loc="center",cellLoc="center")
            t.auto_set_font_size(False);t.set_fontsize(7.2)
            for (i,j),cell in t.get_celld().items():
                cell.set_edgecolor("#d0ded5")
                if i==0:cell.set_facecolor("#dceee8")
        fig.text(.91,.05,f"{n} / 2",ha="right",fontsize=9);pdf.savefig(fig);plt.close(fig)
