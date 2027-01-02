"""G13 report and privacy-separated figures from measured frozen-run diagnostics."""
import base64
import csv
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import unicodedata
import zipfile

import markdown
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import numpy as np

root=Path(sys.argv[1]).resolve();safe=root/"safe";private=root/"restricted";tag=root.name
folds=["Q1","Q2","Q3"]
arms=["NATURAL_ONLY","TWO_GROUP_SIMULTANEOUS","TWO_GROUP_STAGED"]
short=["Natural","Simult.","Staged"];GEO="TARGET_HIDDEN_GEO_CONTEXT"
colors=["#61758b","#1a7063","#a34f30"]
def read(n):
    return json.loads((safe/n).read_text())
def rows(n):
    with (safe/n).open() as f:
        return list(csv.DictReader(f))
def info(p):
    return dict(bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())
def dump(n,x):
    (safe/n).write_text(json.dumps(x,indent=2,ensure_ascii=False,allow_nan=False)+"\n")
def numbers(z,k):
    return np.array([float(x[k]) for x in z])

science=rows("G13_SCIENCE_SUMMARY.csv")
rank=rows("G13_LATENT_RANK_CROSS_FOLD.csv")
ab=rows("G13_SOURCE_ABLATION_METRICS.csv")
sp=rows("G13_GEO_SPATIAL_DIAGNOSTICS.csv")
spectra=rows("G13_PCA_SPECTRUM.csv")
curve=rows("G13_DISTANCE_BINS.csv")
coarse=rows("G13_COARSE_COVERAGE.csv")
qa=read("G13_RUNTIME_QA.json");verdict=read("G13_G12_FROZEN_VERDICT_REUSED.json")
assert len(science)==27 and len(rank)==27 and len(sp)==27 and len(ab)==27 and qa["new_optimizer_updates"]==0
assert verdict["completed_folds"]==folds and qa["checkpoint_weight_bytes_read"]==0
geos=[x for x in science if x["context"]==GEO]
geo={(x["fold"],x["arm"]):x for x in geos}
rg={(x["fold"],x["arm"]):x for x in rank if x["context"]==GEO}
near={(x["fold"],x["arm"]):x for x in sp if x["context"]==GEO}
two=[x for x in geos if x["arm"] in arms[1:]]
geo_rank=numbers(two,"effective_rank")
natural_rank=numbers([x for x in geos if x["arm"]==arms[0]],"effective_rank")
n_by={f:int(geo[f,arms[0]]["n"]) for f in folds}
assert sum(n_by.values())==264 and all(int(x["n"])==n_by[x["fold"]] for x in science)
assert all(x["collapsed"]=="True" for x in rank if x["context"]=="NO_CONTEXT_BLIND_CONTROL")

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"svg.fonttype":"path","svg.hashsalt":tag})
def save(fig,name,directory=safe):
    fig.tight_layout(pad=1.25)
    for ext in ("png","svg") if directory==safe else ("png",):
        fig.savefig(directory/(name+"."+ext),dpi=124 if directory==safe else 145,facecolor="white")
    plt.close(fig)

fig,axes=plt.subplots(2,2,figsize=(8.8,4.0),sharex=True)
ix=np.arange(3)
plots=[("gain_vs_mean_or_visible_raw","Raw vs train mean"),("gain_vs_k8_raw","Raw vs matched k8"),
       ("gain_vs_mean_or_visible_scaled","Scaled vs train mean"),("gain_vs_k8_scaled","Scaled vs matched k8")]
for ax,(key,caption) in zip(axes.flat,plots):
    for j,a in enumerate(arms):
        ax.bar(ix+(j-1)*.24,[100*float(geo[f,a][key]) for f in folds],.21,color=colors[j],label=short[j])
    ax.axhline(0,color="#202c36",lw=.8);ax.set_xticks(ix,folds)
    ax.set_ylim(-25,25);ax.set_ylabel("MSE gain %");ax.set_title(caption,loc="left",fontsize=10,fontweight="bold")
axes[0,0].legend(frameon=False,ncol=3,fontsize=7,loc="lower center")
save(fig,"G13_GEO_PERFORMANCE")

fig,axes=plt.subplots(1,3,figsize=(8.8,2.95),sharex=True,sharey=True)
for ax,f in zip(axes,folds):
    for j,a in enumerate(arms):
        p=[r for r in spectra if r["fold"]==f and r["arm"]==a and r["context"]==GEO][:10]
        ax.plot(np.arange(1,11),numbers(p,"cumulative_fraction")*100,color=colors[j],marker="o",ms=2.7,
                label=short[j]+" r="+f"{float(rg[f,a]['effective_rank']):.2f}")
    ax.set_title(f+"  |  GEO",loc="left",fontweight="bold")
    ax.set_ylim(45,102);ax.set_xticks([1,3,5,10]);ax.set_xlabel("PC count")
    ax.legend(frameon=False,fontsize=7,loc="lower right")
axes[0].set_ylabel("Cumulative variance %")
save(fig,"G13_PCA_SPECTRUM")

fig,axes=plt.subplots(1,3,figsize=(8.8,2.9),sharey=True)
dist_labels=["≤150","150–300","300–500","500–750","750–1k",">1k"]
for ax,f in zip(axes,folds):
    for j,a in enumerate(arms):
        v=[x for x in curve if x["fold"]==f and x["arm"]==a and x["context"]==GEO]
        y=[float(x["semivariance_over_all_pair_mean"]) if x["semivariance_over_all_pair_mean"] else np.nan for x in v]
        ax.plot(range(6),y,marker="o",ms=3,color=colors[j],label=short[j])
    ax.set_xticks(range(6),dist_labels,rotation=42,ha="right",fontsize=8)
    ax.set_title(f+"  |  GEO",loc="left",fontweight="bold")
    ax.set_xlabel("Anchor spacing (m)")
    ax.axhline(1,color="#9caaae",lw=.8,ls="--")
axes[0].set_ylabel("Relative pair semivariance")
axes[0].legend(frameon=False,fontsize=7)
save(fig,"G13_SPATIAL_LAG")

names=["drop_terrain","drop_h27","drop_fude","drop_all_objects"]
lookup={(x["fold"],x["arm"],x["removed"]):x for x in ab}
fig,axes=plt.subplots(1,2,figsize=(8.8,3.4),sharey=True)
pairs=[(f,a) for f in folds for a in arms[1:]]
for ax,key,label in zip(axes,("raw_pct_delta","scaled_pct_delta"),("Raw MSE change (%)","Scaled MSE change (%)")):
    mat=np.array([[float(lookup[f,a,n][key]) for n in names] for f,a in pairs])
    im=ax.imshow(mat,cmap="RdYlGn_r",vmin=-10,vmax=90,aspect="auto")
    ax.set_xticks(range(4),["Terrain","H27","Fude","Both objects"],rotation=35,ha="right")
    ax.set_yticks(range(6),[f+" "+("Simult." if a==arms[1] else "Staged") for f,a in pairs])
    for i in range(6):
        for j in range(4):
            ax.text(j,i,f"{mat[i,j]:+.1f}",ha="center",va="center",fontsize=8,color="white" if mat[i,j]>69 else "#142532")
    ax.set_title(label,loc="left",fontweight="bold")
save(fig,"G13_ABLATIONS")

fig,axes=plt.subplots(1,3,figsize=(8.8,2.85))
for f,ax in zip(folds,axes):
    cc=[x for x in coarse if x["fold"]==f]
    a=np.full((4,4),np.nan)
    for c in cc:
        if c["status"]=="DISPLAY":
            a[int(c["row_bin"]),int(c["col_bin"])]=int(c["count"])
    ax.imshow(a,vmin=0,vmax=max([int(x["count"]) for x in coarse if x["count"]]),cmap="GnBu")
    ax.set_xticks(range(4),[]);ax.set_yticks(range(4),[])
    for i in range(4):
        for j in range(4):
            ax.text(j,i,"·" if not np.isfinite(a[i,j]) else f"{a[i,j]:.0f}",ha="center",va="center",
                    color="#173141" if not np.isfinite(a[i,j]) or a[i,j]<10 else "white")
    ax.set_title(f+"  |  n="+str(n_by[f]),loc="left",fontweight="bold")
    ax.set_xlabel("Normalized envelope bins")
save(fig,"G13_SPARSE_COVERAGE")

# Actual per-anchor projections have geographic indices and therefore remain in restricted/.
with np.load(private/"heldout_pca_scores_and_anchor_indices.npz",allow_pickle=False) as z:
    fig,axes=plt.subplots(3,3,figsize=(9,8))
    for i,f in enumerate(folds):
        for j,a in enumerate(arms):
            ax=axes[i,j];xy=z[f+"_"+a+"_xy"];pc=z[f+"_"+a+"_pc"]
            pts=ax.scatter(xy[:,1],xy[:,0],c=pc[:,0],cmap="coolwarm",s=15)
            ax.set_aspect("equal");ax.invert_yaxis()
            ax.set_title(f"{f} {short[j]}: n={len(xy)}",loc="left",fontsize=9)
            if i==2:ax.set_xlabel("Original mesh column index")
            if j==0:ax.set_ylabel("Original mesh row index")
            fig.colorbar(pts,ax=ax,shrink=.62,pad=.018).set_label("PC1 per panel",fontsize=7)
    fig.suptitle("Restricted: actual held-out GEO anchors, fold/arm PCA; no interpolation",fontsize=11)
    save(fig,"G13_RESTRICTED_GEO_PC1_ANCHORS",private)

limits="""# G13 方法と科学的限界

- G12のQ1–Q3、9モデル・540既存更新、3条件の実測集計・保存済み潜在配列だけを利用した。チェックポイント9点は登録SHAと存在を参照し、本体を読込・再ハッシュ・再推論していない。学習更新0。Q0は設計時の探索履歴として区別。
- fold・条件・モデルごとに保留アンカーを中心化してSVDを計算。固有値比のShannon entropyの指数を有効ランクとし、全入力遮断で数値丸め程度の変動しかない場合は0とした。PCの符号、順序、不定の回転を別モデル間の同一地理軸に読み替えない。訓練側64D基底は今回利用していない。保留側PCAは同じ点群に対する探索的表示。
- 距離は10m格子上のユークリッド距離、潜在距離は64Dのユークリッド距離またはコサイン。距離階級の相対半分散は階級内平均二乗距離を全ペア平均二乗距離で割る。PC1のMoranのIは対称4近傍グラフ。100m隣接ペア内で地形・物件特徴差との順位相関を比較した。相関やペア数から有意性は計算していない。隣接点の差は景観境界の正解ではない。
- 複合群と自然群の比較は学習済みアームの比較。アブレーションは同一重みで入力だけを除去した分布ずれであり、再学習比較でも因果推定でもない。除去効果は非加算で、入力の支持と時点が群によって異なる。地物特徴との相関は共有入力上の記述で、独立した意味検証ではない。
- k8はG12の固定・訓練分割参照。同じ候補地理群を使う参照であり、G13で係数や近傍数を調整していない。訓練領域はfold間で重複するため、固定された3foldでの比較を外部地域一般化とはみなさない。
- 原座標付きの図はMac閉域。外部図の4×4はサンプル外接範囲内の相対的な被覆集計で、件数3未満を伏せた。元の地点・座標・ポリゴン、個別予測、補間面、全域10m埋め込みや景観区分図は公開していない。
- C11/C12の時点差・支持差の注意を継承した。C11のAE系PCAとG13のLocal GeoFM PCAは由来が異なる。AE・KC・H27土地利用ラベル・原文を学習や評価教師に取り込んでいない。
- 次の探索案は、既存の凍結表現で、G12入力と由来を共有しない景観境界の独立参照を用いた**疎点対の境界監査**。距離と地形差を合わせた境界内／境界跨ぎを比較し、評価資料・時点・判定条件を先に固定する。G13では独立境界監査や全域推論を実行せず、モデルは追加学習しない。
"""
(safe/"G13_METHOD_AND_LIMITATIONS.md").write_text(limits)
write_status={"G13-A":"PASS_ARCHIVED_9_MODELS_AND_27_ARRAYS","G13-B":"PASS_HELDOUT_EXPLORATORY_PCA_AND_SPATIAL_DIAGNOSTICS",
              "G13-C":"ONE_FUTURE_INDEPENDENT_BOUNDARY_AUDIT_DESIGNED_NOT_RUN","G13-D":"SOURCE_SAFE_ARCHIVE_WITH_RESTRICTED_MAP",
              "new_optimizer_updates":0,"checkpoint_inference":"NOT_NEEDED","independent_landscape_classes":"NOT_VALIDATED"}
dump("G13_STAGE_STATUS.json",write_status)

title="LIT Phase5 G13 64D表現の地理的診断"
lead="G12固定Q1–Q3 / 9保存モデル・264保留点 / G13追加学習0"
chapters=[
("G13-A 予測性能とk8比較",[
 "G12実行は3fold・3アーム、計540更新。G13は保存済み誤差と27個の64D配列を解析し、追加学習・再推論は0回。Q1/Q2/Q3の保留点数は90/84/90。各foldの訓練領域は重複する。",
 "GEO条件の二群は同時・段階とも訓練平均と自然のみのモデルを3/3foldで1%以上、生・標準化の両MSEで上回った。自然のみはQ2で訓練平均より生13.97%、標準化6.39%悪化。段階の同時に対する事前優位基準は未達。",
 "同じ地理情報を使う固定k8に対し、二群の優位は両尺度ともQ3だけ。Q2では同時・段階とも生MSEがk8より約2.6%高い。Q1でも両方式がk8を下回れなかった。",
 "これは時点と支持が異なる既存地理文脈による2017年S2中心10バンドの再構成。参照に対する改善と、独立した景観区分や地理的意味の検証は別の結果。"
],"G13_GEO_PERFORMANCE"),
("G13-A 有効ランクとPCA",[
 "GEO二群の有効ランクは1.83〜2.84、自然のみは3.18〜4.00。Q3同時の第1主成分は85.64%。二群の上位10成分は99.65〜99.82%を説明し、予測改善と情報次元の増加は一致しなかった。",
 "有効ランクと近遠コサインはG12保存集計と27配列すべてで照合一致。全入力遮断では9モデルとも変動が数値丸め程度で、ランク0とした。",
 "基底は各fold・アーム・条件ごとの保留点だけで求めた探索的PCA。PC番号を別のモデルやfoldと一対一で対応させない。C11のAE系PCAとも由来が異なる。",
 "64Dを学習済みでも、保留側の変動の大半は少数の軸に集中する。支配的な軸だけから景観の種類や独立した分類精度は判断できない。"
],"G13_PCA_SPECTRUM"),
("G13-B 近接・離隔と局所差",[
 "GEOでは9モデルすべてで150m以内の平均コサインが500m超より高かった。二群の近遠差はQ1 0.186〜0.198、Q2 0.034〜0.043、Q3 0.041〜0.045。近接構造の強さは地域で異なる。",
 "対称4近傍のPC1 MoranのIはGEO二群で0.109〜0.556。100m隣接ペアに限定すると、地形差と潜在距離の順位相関は自然のみ0.87〜0.94、二群0.15〜0.52。",
 "Q2ではH27の形状特徴差と潜在距離が二群で0.775〜0.783の順位相関を示した。ただしH27除去の生MSE変化は約+0.01%と−2.87%。表現に反映された変化と予測誤差への寄与は一致しない。",
 "ペアはアンカーを共有し、地形・地物はモデル入力でもある。距離階級の半分散、相関、隣接差は記述値として扱い、自然の境界、学術的有意性や独立ラベルとの一致を推定しない。"
],"G13_SPATIAL_LAG"),
("G13-B 地形・建物・農地筆除去",[
 "学習済み二群をそのまま使い、GEO推論から地物両群を除くと6/6で生MSEが悪化し、増加幅は10.31〜89.88%。農地筆単独の除去も6/6で悪化し、生MSEが4.91〜28.93%増加した。",
 "H27単独の除去はQ1・Q3で悪化し、Q2ではほぼ不変か改善。Q1同時の地形除去は生MSEが2.02%改善し、標準化MSEは1.90%悪化。尺度と地域の両方で寄与の見え方が異なる。",
 "除去実験は同じモデルの入力可用性を変えるため、学習時に群を追加する効果や、その地物が実世界で果たす因果的役割を示さない。複数群を一度に外した効果は単独除去の和に一致しない。"
],"G13_ABLATIONS"),
("G13-C/D 被覆・次の焦点",[
 "保留点は全264点。図はfoldの標本外接範囲を粗く4×4に区切った件数で、3点未満を秘匿した。原座標を持つ疎点PC1図はMac閉域に格納した。補間面や10m全域の64D景観地図は作っていない。",
 "次は凍結表現を使い、入力と独立した景観境界の参照に対して、距離と地形差を揃えた疎点ペアを比較する案を記録した。参照の時点・独立性を明示し、境界監査や再学習は今回実行していない。",
 "G12の3foldには訓練地域の重複があり、1 seedで実施した。本文資料の有効保留点が得られなかった制約も残る。0追加更新と保存済み表現の技術検収を、意味のある景観分類の成立、外部地域での一般化と混同しない。"
],"G13_SPARSE_COVERAGE")]
refs=[("G13正式指示","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G13_G12_EMBEDDING_GEOSPATIAL_INTERPRETATION_AGENT_RUNBOOK_20270102.md"),
      ("G12固定仕様","https://github.com/wyan60/LIT/blob/28987f2c6dbd12004262cc83dbfcaef6a612bf0b/LIT_Phase5_Local_GeoFM/G12_20270102_113825_748f0c01/G12_PREREGISTRATION.json"),
      ("C11/C12再利用の範囲","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md")]
md=[f"# {title}",f"`{tag}`",lead]
for h,p,f in chapters:
    md.extend([f"## {h}",*p,f"![{f}]({f}.png)"])
md.extend(["## GEO集計","| fold | arm | 保留点 | raw MSE | scaled MSE | raw k8差 | scaled k8差 | 有効ランク |",
           "|---|---|---:|---:|---:|---:|---:|---:|",
           *(f"| {r['fold']} | {r['arm']} | {r['n']} | {float(r['raw_mse']):.7f} | {float(r['scaled_mse']):.5f} | {float(r['gain_vs_k8_raw'])*100:+.2f}% | {float(r['gain_vs_k8_scaled'])*100:+.2f}% | {float(r['effective_rank']):.2f} |" for r in geos),
           "k8差は正がモデル側のMSE改善。", "## 参照","\n".join(f"- [{t}]({u})" for t,u in refs)])
md="\n\n".join(md).replace("|\n\n|","|\n|")+"\n"
(safe/"G13_REPORT_JA.md").write_text(md)
body=markdown.markdown(md,extensions=["tables"])
for _,_,f in chapters:
    png=(safe/(f+".png")).read_bytes()
    body=body.replace(f'src="{f}.png"',f'src="data:image/png;base64,{base64.b64encode(png).decode()}" data-sha256="{sha256(png).hexdigest()}"')
html='<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>body{max-width:920px;margin:3rem auto;padding:0 1.25rem;font:17px/1.75 system-ui,sans-serif;color:#173140}h1,h2{line-height:1.25}h2{border-top:1px solid #b9ccca;padding-top:1rem}img{width:100%;height:auto}a{color:#145f58}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #b9ccca;padding:.4em;text-align:left}</style><main>'+body+'</main></html>'
(safe/"G13_REPORT_JA.html").write_text(html)
found=re.findall(r'data:image/png;base64,([^"]+)" data-sha256="([^"]+)"',html)
assert len(found)==5 and all(sha256(base64.b64decode(b)).hexdigest()==h==info(safe/(f+".png"))["sha256"]
                            for (b,h),(_,_,f) in zip(found,chapters))
def wrap(s,limit):
    lines=[];line="";span=0
    for part in re.findall(r"[\x21-\x7e]+|\s+|.",s):
        w=sum(2 if unicodedata.east_asian_width(c) in ("W","F") else 1 for c in part)
        if line and span+w>limit:
            lines.append(line.strip());line="";span=0
        line+=part;span+=w
    return lines+[line.strip()]
font=FontProperties(fname="/Library/Fonts/Arial Unicode.ttf")
plt.rcParams["pdf.fonttype"]=42
with PdfPages(safe/"G13_REPORT_JA.pdf",metadata={"Title":title,"Subject":tag}) as pdf:
    for page,(name,paragraphs,plot) in enumerate(chapters,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.083,.927,"LIT Phase5  /  G13",fontsize=11,color="#1a7063",weight="bold")
        fig.text(.083,.886,name,fontproperties=font,fontsize=21,color="#142d3a")
        fig.text(.083,.848,tag+" / "+lead,fontproperties=font,fontsize=8.8,color="#344d5f")
        y=.797
        for p in paragraphs:
            for line in wrap(p,101):
                fig.text(.083,y,line,fontproperties=font,fontsize=10.2,color="#142d3a");y-=.022
            y-=.013
        assert y>.385
        ax=fig.add_axes([.055,.145,.89,.295]);ax.imshow(plt.imread(safe/(plot+".png")));ax.axis("off")
        fig.text(.083,.066,"G13 / 技術報告",fontproperties=font,fontsize=9,color="#1a7063")
        fig.text(.88,.066,f"{page} / {len(chapters)}",fontsize=9,color="#344d5f")
        pdf.savefig(fig);plt.close(fig)

members=sorted(p for p in safe.iterdir() if p.is_file() and p.name not in {"SHA256SUMS","G13_RUN_MANIFEST.json"})
manifest=dict(run_id=tag,status=write_status,analysis=qa,archive_timestamp=datetime.now().astimezone().isoformat(timespec="seconds"),
 scientific={"geo_two_group_erank_range":[float(geo_rank.min()),float(geo_rank.max())],
             "geo_natural_erank_range":[float(natural_rank.min()),float(natural_rank.max())],
             "g12_original_mean_dual_gain_fold_counts":[r["dual_strict"] for r in verdict["arms"]],
             "g12_original_k8_meaningful_dual_gain_fold_counts":[r["lookup_dual_meaningful"] for r in verdict["arms"]]},
 private_figures={"G13_RESTRICTED_GEO_PC1_ANCHORS.png":info(private/"G13_RESTRICTED_GEO_PC1_ANCHORS.png")},
 commands=["lit/bin/python -B analyze_g13.py RUN G12_RUN","python3 -B report_g13.py RUN","pdftoppm and SHA verification"],
 embedded_figures_matched=len(found),safe_artifacts={p.name:info(p) for p in members})
dump("G13_RUN_MANIFEST.json",manifest);members.append(safe/"G13_RUN_MANIFEST.json")
sums=safe/"SHA256SUMS";sums.write_text("".join(f'{info(p)["sha256"]}  {p.name}\n' for p in members));members.append(sums)
bundle=root/("LIT-"+tag+"-v0.1.zip")
with zipfile.ZipFile(bundle,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in members:z.write(p,p.name)
with zipfile.ZipFile(bundle) as z:
    assert z.testzip() is None and len(z.namelist())==len(members)
    assert all(sha256(z.read(p.name)).hexdigest()==info(p)["sha256"] for p in members)
r=info(bundle)
(root/(bundle.name+".sha256")).write_text(r["sha256"]+"  "+bundle.name+"\n")
print(json.dumps(dict(members=len(members),**r)))
