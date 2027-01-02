"""Build the G18 site-gate HOLD report from the frozen geometry receipt only."""
import base64
import csv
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

os.umask(0o077)
root=Path(sys.argv[1])
safe=root/"safe"


def read(path):
    return json.loads(path.read_text())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def put(name,data):
    (safe/name).write_text(data.rstrip()+"\n")


def figsize(fig,name):
    for ext in ("png","svg"):
        fig.savefig(safe/(name+"."+ext),dpi=112,facecolor="white")
    plt.close(fig)

manifest=read(safe/"G18_RUN_MANIFEST.json")
run_id=manifest["run_id"]
protocol=read(safe/"PRE_REGISTRATION_RECEIPT.json")
assert manifest["g18_protocol_sha256"]==protocol["sha256"] and manifest["new_inference_calls"]==0
table={r["gate"]:r for r in manifest["source_coverage_checks"]}
assert table["REQUIRED_EXCLUDE_G17_56_CELL_HALO"]["centers"]==0
mpl.rcParams.update({"svg.fonttype":"path","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False})
ink="#173243"; green="#13796f"
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")

fig,axs=plt.subplots(1,2,figsize=(8.3,3.0),layout="constrained")
gates=["TERRAIN_S2_COMPLETE_BEFORE_G17_EXCLUSION","REMOVE_G17_CENTERS_ONLY_DIAGNOSTIC",
       "REQUIRED_EXCLUDE_G17_56_CELL_HALO"]
labels=["Required source masks","Exclude 96 centers only*","Exclude prior 56-cell halo"]
for ax,title,key in zip(axs,["Eligible pixel centers","Complete sliding 8x8 windows"],["centers","complete_sliding_8x8"]):
    data=[table[g][key] for g in gates]
    if ax is axs[0]: ax.set_yticks(range(3),labels,fontsize=8)
    else: ax.set_yticks(range(3),["","",""])
    bars=ax.barh(range(3),data,color=[green,"#8bb9ac","#ce874f"])
    ax.bar_label(bars,labels=[f"{v:,}" for v in data],padding=4,fontsize=9)
    ax.set_xlim(0,max(data)*1.22)
    ax.set_xlabel(title,fontsize=9,color=ink)
    ax.invert_yaxis()
    ax.grid(axis="x",alpha=.21);ax.set_axisbelow(True)
fig.text(.5,.02,"* Counterfactual count only. Windows overlap and are not independent sites.",
         ha="center",fontsize=8,color="#425663")
fig.get_layout_engine().set(rect=[0,.11,1,1])
figsize(fig,"G18_CANDIDATE_GATE")

fig,ax=plt.subplots(figsize=(8.3,2.7),layout="constrained")
measure=[manifest["geometric_max_center_chebyshev_distance_from_prior_centers_m"],
         manifest["measured_max_center_chebyshev_distance_from_prior_centers_m"]]
ax.axvspan(0,560,color="#e5f1eb",alpha=.9)
ax.axvline(560,color="#b46037",linestyle="--",label="Prior 56-cell support edge at 560m")
bar=ax.barh([0,1],measure,height=.44,color=["#457b91",green])
ax.bar_label(bar,labels=[f"{v} m" for v in measure],padding=4,fontsize=9)
ax.set(yticks=[0,1],yticklabels=["Q1 geography only","Q1 + source masks"],xlim=(0,650),
       xlabel="Grid-axis max distance to nearest G17 center (Chebyshev metric)")
ax.set_title("Farthest candidate center remains inside the G17 halo",loc="left",weight="bold",fontsize=11)
ax.invert_yaxis()
ax.text(565,.5,"560 m halo",fontsize=8,ha="left",va="center",color="#9a4c2a")
figsize(fig,"G18_SPATIAL_UPPER_BOUND")

sections=[
("事前登録と対象地点の判定",[
"G17の96中心は混合地物を含むように選んだ探索集合。本工程はG12 Q1の二群同時投入モデルを固定し、GEO条件で別地点を検証する設計。モデル出力の閲覧前に選定規則と分析をSHA-256で固定した。",
"Q1保留域に完全な地形56セル窓と既存の派生S2支持を要求すると、6,360中心・5,282の完全8×8窓があった。ただしG17の96中心から56セルの支持範囲を除くと、適格中心と8×8窓はともに0だった。",
"G17の中心だけを除く反実仮想では、6,264中心・4,997窓が残る。これらも前回の地形支持内であるため、別地点として採用していない。窓は1セルずつ走査しており、窓件数は独立ブロック数ではない。",
"判定はHOLD_NO_SEPARATED_TILE。G18-Aの入力構築・MPS推論、G18-Bの64D評価・事後知識照合はいずれもNOT_RUN。新規推論と追加学習は0。"],
"G18_CANDIDATE_GATE"),
("停止の根拠と再開条件",[
"ラスタ欠損や地物の選び方を無視し、Q1の地理境界内で56セルの完全窓を持つ中心だけに広げても上限は9,256中心。そのうち、G17の支持範囲外は0だった。",
"最も離れた中心は、最近接のG17中心との格子軸最大距離で、地理条件だけでも470 m、入力支持を満たす点では450 m。どちらも56セルの支持端560 mの内側にある。G7の派生製品や未復元のS2ネイティブ寄与を原因とするHOLDではない。",
"Q1の固定チェックポイント・訓練時の正規化・G16D/G17の記録を照合した。地物の強弱を選定に使わず、地物テーブルの探索にも進んでいない。G17の農地筆0.583・地形0.536等は探索結果のまま。その再現・不再現は判定できない。",
"再開には、G17から離れた検証支持を確保できる候補地域またはfoldを別途事前登録する必要がある。今回の規則を緩めず、別地域への一般化・G14独立境界の不足・景観分類精度NOT_TESTEDを区別して維持した。"],
"G18_SPATIAL_UPPER_BOUND")]
md=f"# LIT Phase5 G18 別地点の再現性検証\n\n`{run_id}`  /  HOLD_NO_SEPARATED_TILE\n"
for title,paragraphs,name in sections:
    md+=f"\n## {title}\n\n"+"\n\n".join(paragraphs)+f"\n\n![{title}]({name}.png)\n"
put("G18_REPORT_JA.md",md)
put("G18_LIMITATIONS.md","""# G18 限界と再開条件

固定Q1保留域内で、元レシピの地形56セル窓を保ち、G17使用96中心の56セル支持範囲を避けると、地理条件だけで候補は存在しなかった。別途の農地筆の支持、建物の条件、相関やPCAは選点に用いていない。新しい8×8サイトは選定していない。

距離は10m格子の行・列差から計算したChebyshev距離。元のterrain haloもその格子で正方形の56セル支持。報告の走査窓は全ての位置から数えた候補数であり、互いに独立したサンプル数ではない。G17の支持を無視すれば残る窓の数は感度の記述であり、後付けの救済規則ではない。

G17の方向・強さ・区間不確実性・有効ランクを別地点で確認するためのモデル推論は未実行。Q1以外のfoldへの切替、別地域の評価、チェックポイント変更、再学習はこのRunに含めない。G14の独立境界はINDEPENDENT_REFERENCE_UNAVAILABLE、景観精度はNOT_TESTED。原資料、重み、G17位置、個別セルのマスクはMac閉域を維持した。
""")
put("G18_ANALYSIS_STATUS.csv","stage,status,new_inference_calls,new_optimizer_updates,reason\n"
    "G18-0,HOLD_NO_SEPARATED_TILE,0,0,Q1 complete support falls inside G17 halo\n"
    "G18-A,NOT_RUN,0,0,Site selection gate not met\nG18-B,NOT_RUN,0,0,No new embeddings or condition comparison\n")
put("README.md",f"""# Phase5 G18 保存成果

`{run_id}` の事前登録、Q1別地点の支持検査、図版・報告、数表、来歴を収録。判定はHOLD_NO_SEPARATED_TILE。位置入り選定記録はMac閉域。G18のモデル推論・再学習・G17再推論は未実行。
""")

def lines(s,width=42):
    row="";n=0
    for word in re.findall(r"[A-Za-z0-9_./+–×~,%-]+|.",s):
        w=sum(1 if unicodedata.east_asian_width(ch) in "WF" else .62 for ch in word)
        if row and n+w>width:
            yield row.rstrip()
            row="";n=0
        if row or word.strip():
            row+=word;n+=w
    if row:yield row

with PdfPages(safe/"G18_REPORT_JA.pdf",metadata={"Title":"LIT Phase5 G18 別地点再現性の対象選定","Subject":run_id}) as pdf:
    for page,(heading,paragraphs,name) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.09,.95,"LIT Phase5 / G18",fontproperties=font,color=green,fontsize=12)
        fig.text(.09,.91,heading,fontproperties=font,color=ink,fontsize=25)
        fig.text(.09,.88,run_id+"  /  2027-01-02",color="#4c6872",fontsize=9)
        y=.827
        for para in paragraphs:
            for line in lines(para):
                fig.text(.09,y,line,fontproperties=font,color=ink,fontsize=10.9)
                y-=.019
            y-=.019
        assert y>.35,(page,y)
        ax=fig.add_axes([.08,.097,.84,.277]);ax.imshow(plt.imread(safe/(name+".png")));ax.set_axis_off()
        fig.text(.09,.052,"LIT Phase5 / Technical report",color=green,fontsize=8.5)
        fig.text(.91,.052,f"{page} / {len(sections)}",ha="right",color=ink,fontsize=8.5)
        pdf.savefig(fig);plt.close(fig)

html=markdown.markdown(md);images={}
for _,_,name in sections:
    raw=(safe/(name+".png")).read_bytes()
    encoded=base64.b64encode(raw).decode()
    assert sha(base64.b64decode(encoded,validate=True))==sha(raw)
    html=html.replace(f'src="{name}.png"',f'src="data:image/png;base64,{encoded}"')
    images[name+".png"]=sha(raw)
assert html.count('src="data:image/png;base64,')==2
put("G18_REPORT_JA.html","""<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT Phase5 G18</title>
<style>body{margin:0;background:#edf6f3;color:#173243;font:16px/1.85 system-ui,sans-serif}
main{max-width:825px;margin:auto;background:white;padding:2rem 5vw}h2{color:#13796f}img{width:100%;height:auto}</style>
</head><body><main>"""+html+"</main></body></html>")
put("G18_VALIDATION_LOG.json",json.dumps(dict(protocol_sha256=protocol["sha256"],candidate_region_mask_fixtures=5,
       geometry_upper_bound_zero=True,source_geo_support_fingerprints_checked=True,selected_tiles=0,
       embedded_png_sha256=images,pdf_pages=2,html_browser_display="NOT_VERIFIED"),indent=2))
files=sorted(f for f in safe.iterdir() if f.is_file() and f.name!="SHA256SUMS")
put("SHA256SUMS","\n".join(f"{sha(f.read_bytes())}  {f.name}" for f in files))
bundle=root/f"LIT-{run_id}-v0.1.zip"
with zipfile.ZipFile(bundle,"w",zipfile.ZIP_DEFLATED) as z:
    for f in files+[safe/"SHA256SUMS"]:z.write(f,f.name)
with zipfile.ZipFile(bundle) as z:
    assert z.testzip() is None and all(z.read(n)==(safe/n).read_bytes() for n in z.namelist())
bundle.with_suffix(".zip.sha256").write_text(f"{sha(bundle.read_bytes())}  {bundle.name}\n")
print(f"G18 HOLD source-safe archive: {len(files)+1} members; {bundle.stat().st_size} bytes")
