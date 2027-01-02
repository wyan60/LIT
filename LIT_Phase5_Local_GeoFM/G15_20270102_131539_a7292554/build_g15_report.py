"""Assemble G15 figures, reports and an aggregate-only reproducibility bundle."""
import base64
import csv
from hashlib import sha256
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
import numpy as np

os.umask(0o077)
root = Path(sys.argv[1])
safe = root / "safe"
manifest = json.loads((safe/"G15_RUN_MANIFEST.json").read_text())
id_run = manifest["run_id"]
folds = ["Q1","Q2","Q3"]
arms = ["NATURAL_ONLY","TWO_GROUP_SIMULTANEOUS","TWO_GROUP_STAGED"]
labels = ["Natural","Simult.","Staged"]
colors = ["#496786","#087a69","#b56936"]
ink, teal = "#162e40","#117568"
font = FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
mpl.rcParams.update({"svg.fonttype":"path","pdf.fonttype":42,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.labelcolor":ink,"text.color":ink})


def csv_rows(name):
    with (safe/(name+".csv")).open() as file:
        return list(csv.DictReader(file))


def geo(name):
    return [r for r in csv_rows(name) if r.get("context")=="TARGET_HIDDEN_GEO_CONTEXT"]


def sha(data):
    return sha256(data).hexdigest()


def save(name, value):
    (safe/name).write_text(value.rstrip() + "\n")


def figure(fig, name):
    for ext in ("png","svg"):
        fig.savefig(safe/(name+"."+ext),dpi=108,facecolor="white")
    plt.close(fig)


def grouped(ax, data, key, ylabel, multiplier=1):
    for j,arm in enumerate(arms):
        h = [float(next(r for r in data if r["fold"]==f and r["arm"]==arm)[key])*multiplier for f in folds]
        ax.bar(np.arange(3)+(j-1)*.23,h,width=.22,color=colors[j],label=labels[j])
    ax.set_xticks(range(3), folds)
    ax.set_ylabel(ylabel)
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.24)


spatial=geo("G15_SPATIAL_HETEROGENEITY")
pca=geo("G15_PCA_PRESERVATION")
cross=geo("G15_CROSS_ARM_COMPARISON")
clusters=geo("G15_CLUSTER_STABILITY")
conditional=geo("G15_LATENT_PAIR_CONDITIONAL")

fig,axes = plt.subplots(1,2,figsize=(8,3.5))
grouped(axes[0],spatial,"latent_knn4_geographic_hit","100m among latent 4-NN (%)",100)
axes[0].axhline(4,color="#4a5965",linestyle="--",linewidth=1,label="Uniform peers (~4%)")
axes[0].legend(frameon=False,fontsize=8)
grouped(axes[1],pca,"pca3_knn4_jaccard","4-NN Jaccard: PCA3 vs. full")
axes[1].set_ylim(0,1)
fig.suptitle("GEO | Geographic proximity and 3D neighbourhood retention",weight="bold")
fig.tight_layout()
figure(fig,"G15_LOCAL_AND_PCA")

fig,axes = plt.subplots(1,3,figsize=(8.3,3.4),sharex=True,sharey=True)
for ax,arm,label,color in zip(axes,arms,labels,colors):
    for r in (r for r in clusters if r["arm"]==arm):
        dark = r["stable_under_both"]=="True"
        ax.scatter(float(r["random_ari_median"]),float(r["block_ari_min"]),color=color if dark else "white",
                   edgecolor=color,marker={"2":"o","3":"^","4":"s"}[r["k"]],s=44,lw=1.2)
    ax.axvline(.75,color="#647986",ls="--",lw=.8)
    ax.axhline(.5,color="#647986",ls="--",lw=.8)
    ax.set(title=label,xlim=(.26,1.05),ylim=(-.13,1.06),xlabel="Point subsample median ARI")
axes[0].set_ylabel("Worst spatial-block ARI")
axes[2].legend(handles=[plt.Line2D([0],[0],marker=m,ls="",label="k="+k,color=ink,markerfacecolor="white")
                        for k,m in zip(("2","3","4"),("o","^","s"))],loc="lower left",frameon=False,fontsize=7)
fig.suptitle("GEO | Ward grouping stability",weight="bold")
fig.tight_layout()
figure(fig,"G15_WARD_STABILITY")

def contrast(arm, factor):
    upper,lower = ("HIGH","LOW") if factor=="TERRAIN" else ("DISCORDANT","CONCORDANT")
    lookup = {(r["fold"],r["distance_band_m"],r["control"],r["stratum"]):float(r["p50"])
              for r in conditional if r["arm"]==arm and r["factor"]==factor and r["status"]=="MEASURED"}
    vals = [v-lookup[(*key[:-1],lower)] for key,v in lookup.items()
            if key[-1]==upper and (*key[:-1],lower) in lookup]
    return len(vals), sum(x>0 for x in vals), float(np.median(vals))

fig,ax = plt.subplots(figsize=(8,3.35))
groupnames=["Terrain high–low","H27 discordant–concordant","Fude discordant–concordant"]
for j,arm in enumerate(arms):
    values=[contrast(arm,f) for f in ("TERRAIN","H27","FUDE")]
    bars=ax.bar(np.arange(3)+(j-1)*.23,[v[2] for v in values],width=.22,label=labels[j],color=colors[j])
    ax.bar_label(bars,labels=[f"{v[1]}/{v[0]}" for v in values],padding=3,fontsize=8)
ax.set_xticks(range(3),groupnames)
ax.set_ylim(0,1.02)
ax.set_ylabel("Median difference across strata")
ax.legend(frameon=False,loc="upper left",ncol=3,fontsize=8)
ax.set_axisbelow(True)
ax.grid(axis="y",alpha=.24)
ax.set_title("GEO | Normalized latent distance under matched strata",loc="left",weight="bold")
fig.tight_layout()
figure(fig,"G15_CONDITIONAL_DISTANCE")

fig,axes=plt.subplots(1,2,figsize=(8,3.35))
for j,arm in enumerate(arms[1:]):
    rows=[next(r for r in cross if r["fold"]==f and r["arm"]==arm) for f in folds]
    for ax,key in zip(axes,("rho_100","knn4_jaccard")):
        ax.bar(np.arange(3)+(j-.5)*.26,[float(r[key]) for r in rows],width=.25,
               color=colors[j+1],label=labels[j+1])
for ax,title in zip(axes,("100 m pair-distance rank rho","Latent 4-NN set Jaccard")):
    ax.set_xticks(range(3),folds)
    ax.set_ylim(0,.68)
    ax.set_ylabel(title)
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.24)
axes[0].legend(frameon=False,fontsize=8)
fig.suptitle("GEO | Natural-only versus two-group geometry",weight="bold")
fig.tight_layout()
figure(fig,"G15_CROSS_ARM")

sections=[
("疎点での局所性とPCA",[
"G12の保留264点（Q1 90、Q2 84、Q3 90）、9モデル・27配列を読取専用で再利用。追加学習・再推論は0回。格子間隔は10 m、観測したアンカー間隔は100 m。G14の独立境界なしを引き継いだ。",
"GEOで潜在4近傍のうち地理的に100 m隣接する割合は自然系16.4〜20.8%、複合系12.5〜14.3%。一様比較の約4.0%を全9モデルで上回るが、複合化により全foldで3.3〜6.7ポイント低下した。",
"複合系のPCA3は全64Dのペア距離順位をよく維持した（ρ 0.997〜0.999）。一方で4近傍集合のJaccardは0.542〜0.740。粗い距離順位の保存と、個々の近傍接続の保存には差があった。",
"有効ランクはG13から継承。複合系1.83〜2.84、自然系3.18〜4.00。PCAは各fold・各モデルの保留点で求めた探索的な投影。全入力遮断9件は変動がなく、近傍・クラスタを評価していない。"],
"G15_LOCAL_AND_PCA"),
("教師なしグループの安定性",[
"Ward法を各fold・モデル・条件に独立適用。k=2、3、4を固定し、80%の点の再標本化120回と、占有300 mブロックを一つずつ除く評価を行った。固定した安定性の目安は点再標本化の中央値ARI 0.75以上かつブロック最悪ARI 0.50以上。",
"GEOで両条件を満たしたのは自然系0/9、同時投入8/9、段階投入7/9。可視条件は1/9、8/9、4/9。Q1の同時投入k=2は、点再標本化の中央値ARI 1.00から最悪ブロックで0.192まで下がった。",
"Q3の複合系k=2は両アームとも安定性ARIが1.00だったが、100 mの異グループ接続率は同じサイズ構成の一様割付期待値の0.976倍。分割の再現性が高くても、Q3で地理的に連続した分節が強いとは判断できない。",
"すべての点にWard群を付けたため未分類率0は手法の仕様。最小群サイズ・連結成分・kの感度をCSVに収録。群を観測景観のカテゴリと解釈する独立根拠は得ていない。"],
"G15_WARD_STABILITY"),
("距離・地形を揃えた入力群の比較",[
"同じ距離帯で地形差が大きい側は、GEOの3アームそれぞれ15/15層で潜在距離中央値が大きかった。潜在距離は各配列における全ペアのRMSで割った。地形差の大小と距離だけを揃える記述比較であり、地形の因果効果は推定しない。",
"距離帯と地形差の層を揃えると、H27の有無が両端で異なるペアの中央値は複合系の両アームとも30/30層で大きかった。農地筆は同時26/26、段階25/26。自然系はH27 20/30、農地筆14/26だった。",
"図の分数は同じ条件の層で正の差が出た件数。分母は両側に12ペア以上ある層。層やペアはアンカーを共有するため、独立な反復や有意差とは解釈しない。",
"G12のアーム差は異なる入力を使った保存済みモデルの比較。G13の保存アブレーションは同じ重みから推論時に入力を外す診断で、H27と農地筆の結果を別CSVに継承した。両者で異なる問いを扱っている。"],
"G15_CONDITIONAL_DISTANCE"),
("モデル間の近傍変化と10 m展開",[
"自然系と複合系の100 m点ペア距離順位相関は、Q1 0.450〜0.540、Q2 0.428〜0.454、Q3 0.168〜0.189。同一アンカーの潜在4近傍JaccardはQ3で約0.10。Q3だけが既存の対応k8を生・標準化MSE双方で上回った。回帰改善と局所構造の一致は別に観測する。",
"全域10 m推論は設計のみ。167,245セルの64DをFP32で保存すると、単一レイヤー約42.8 MB、9レイヤー約385 MBが未圧縮の概算。実際の適格セル数・MPS時間は未測定。元のトークン、train-only正規化、時点、native支持、欠損・purgeを維持する設計を保存した。",
"次に、既存の保留アンカーでの数値一致と、狭いタイルのhalo・支持・未被覆を先に検証する。疎点で見えた地理的近傍構造が、空間ブロックとより密な観測でも維持されるかを検証課題とする。",
"単一seedでfold間の訓練領域が重複する。外部地域への一般化、景観区分・境界、10 m精度の連続地図は検証していない。"],
"G15_CROSS_ARM")
]
base = f"# LIT Phase5 G15 地域内部の潜在空間構造\n\n`{id_run}`\n"
for heading, paras, graph in sections:
    base += f"\n## {heading}\n\n" + "\n\n".join(paras)+f"\n\n![{heading}]({graph}.png)\n"
base += "\n## GEO条件のfold別指標\n\n| fold | arm | 100mヒット率 | PCA3近傍Jaccard | 安定k数/3 |\n|---|---|---:|---:|---:|\n"
for fold in folds:
    for arm,label in zip(arms,labels):
        local=next(r for r in spatial if r["fold"]==fold and r["arm"]==arm)
        dim=next(r for r in pca if r["fold"]==fold and r["arm"]==arm)
        n=sum(r["stable_under_both"]=="True" for r in clusters if r["fold"]==fold and r["arm"]==arm)
        base+=f"| {fold} | {label} | {float(local['latent_knn4_geographic_hit']):.1%} | {float(dim['pca3_knn4_jaccard']):.3f} | {n}/3 |\n"
save("G15_REPORT_JA.md",base)
save("G15_METHOD_LIMITATIONS.md","""# G15 方法と限界

潜在の生値をfold・arm・contextごとに中心化した。ユークリッド距離はその配列の全ペアRMSで規格化。中心化コサインはゼロノルムを評価外とした。100 mの局所異質性は次数2以上のアンカーにおける接続エッジの平均距離をp10/p50/p90で報告。潜在4近傍の100 mヒット率の一様期待値は各点の地理次数/(n-1)の平均。順位と近傍集合を比較するためfold間の潜在ベクトルを連結しない。

Ward法とPCAは保存ベクトルの事後診断であり、モデル学習ではない。300 mブロックの除去では同じ残存点でARIを比較した。アーム内の未分類率0はアルゴリズムの仕様。情報が消失した遮断対照にはラベルを付けない。ペア間のアンカー共有を考慮し、統計的有意差の検定は実施しない。

予測とアブレーションはG13の固定集計を引用した。物理13、H27建物、農地筆の保存済みトークンだけを条件化に用いた。AE・H27土地利用・KCは教師、初期値、正解のいずれにも使用していない。G14の独立参照不成立を維持。地域の意味付けと10 m連続地図は未検証。
""")

def lines(paragraph, width=42):
    running, used = "", 0
    for token in re.findall(r"[A-Za-z0-9_./+–~,%-]+|.",paragraph):
        cost = sum(1 if unicodedata.east_asian_width(ch) in "WF" else .61 for ch in token)
        if running and used+cost>width:
            yield running.rstrip()
            running,used = "",0
        if running or token.strip():
            running += token
            used += cost
    if running:
        yield running


with PdfPages(safe/"G15_REPORT_JA.pdf",metadata={"Title":"LIT Phase5 G15 地域内部の潜在空間構造","Subject":id_run}) as pdf:
    for page,(title,paragraphs,graph) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.09,.953,"LIT Phase5 / G15",fontproperties=font,color=teal,fontsize=12)
        fig.text(.09,.907,title,fontproperties=font,fontsize=25)
        fig.text(.09,.877,id_run+"  /  2027-01-02",fontsize=9,color="#496786")
        y=.827
        for paragraph in paragraphs:
            for line in lines(paragraph):
                fig.text(.09,y,line,fontproperties=font,fontsize=10.7)
                y-=.019
            y-=.019
        assert y>.36,(page,y)
        ax=fig.add_axes([.08,.089,.84,.292])
        ax.imshow(plt.imread(safe/(graph+".png")))
        ax.set_axis_off()
        fig.text(.09,.049,"LIT Phase5 / Technical report",color=teal,fontsize=8.5)
        fig.text(.91,.049,f"{page} / {len(sections)}",ha="right",fontsize=8.5)
        pdf.savefig(fig)
        plt.close(fig)

content=markdown.markdown(base,extensions=["tables"])
digests={}
for _,_,graph in sections:
    png=(safe/(graph+".png")).read_bytes()
    payload=base64.b64encode(png).decode()
    assert sha(base64.b64decode(payload,validate=True))==sha(png)
    content=content.replace(f'src="{graph}.png"',f'src="data:image/png;base64,{payload}"')
    digests[graph+".png"]=sha(png)
assert content.count('src="data:image/png;base64,')==len(sections)
save("G15_REPORT_JA.html","""<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT Phase5 G15</title>
<style>body{margin:0;background:#f3f8f7;color:#162e40;font:16px/1.8 system-ui,sans-serif}
main{max-width:840px;margin:auto;background:white;padding:2rem 5vw}h1{line-height:1.28}h2{color:#117568}
img{width:100%;height:auto}table{width:100%;border-collapse:collapse;text-align:left}
th,td{padding:.45rem;border-bottom:1px solid #dce7ec}th{background:#e7f4ef}</style></head><body><main>"""
    +content+"</main></body></html>")
qa=dict(analysis_seconds=manifest["analysis_seconds"],protocol_verified_before_latent_read=True,
        synthetic_ari_match_count=50,heldout_array_count=27,raw_weights_bytes_read=0,updates=0,inferences=0,
        embedded_png_sha256=digests,html_browser_display="NOT_VERIFIED",pdf_pages=4)
save("G15_VALIDATION_LOG.json",json.dumps(qa,ensure_ascii=False,indent=2))
files=sorted(f for f in safe.iterdir() if f.is_file() and f.name!="SHA256SUMS")
save("SHA256SUMS","\n".join(f"{sha(f.read_bytes())}  {f.name}" for f in files))
archive=root/f"LIT-{id_run}-v0.1.zip"
with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED) as out:
    for f in files+[safe/"SHA256SUMS"]:
        out.write(f,f.name)
with zipfile.ZipFile(archive) as check:
    assert check.testzip() is None
    assert all(check.read(f)==(safe/f).read_bytes() for f in check.namelist())
archive.with_suffix(".zip.sha256").write_text(f"{sha(archive.read_bytes())}  {archive.name}\n")
print(f"{len(files)+1} artifacts verified; ZIP {archive.stat().st_size} bytes")
