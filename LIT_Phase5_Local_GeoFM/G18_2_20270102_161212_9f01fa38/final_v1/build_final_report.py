"""Render archived statistics without recomputing any analysis."""
import base64
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import markdown

root=Path(__file__).resolve().parent
def rows(name):
    with (root/name).open(newline="") as f:
        return list(csv.DictReader(f))
def write(name, text):
    (root/name).write_text(text, encoding="utf-8")

manifest=json.loads((root/"G18_2_FINAL_RUN_MANIFEST.json").read_text())
run=manifest["run_id"]
primary=rows("PRIMARY.csv")
diagnostics=rows("DIAGNOSTICS.csv")
ids=[r["block"] for r in primary]
drawn={}
def draw(name, fields, values, reference, xlabel, xr):
    fig,ax=plt.subplots(figsize=(7.1,2.65),layout="constrained")
    for index,(label, series) in enumerate(zip(fields,values)):
        ax.barh([i+(index-.5)*.29 for i in range(4)],series,height=.26,
                color=["#157a78","#c27343"][index],label=label)
    if reference is not None:
        ax.axvline(reference,color="#364b61",ls="--",label="G17 Q1")
    ax.set(yticks=list(range(4)),yticklabels=ids,xlabel=xlabel,xlim=xr)
    ax.invert_yaxis()
    ax.legend(loc="lower right",frameon=False,fontsize=8)
    ax.spines[["top","right"]].set_visible(False)
    fig.savefig(root/(name+".png"),dpi=125)
    fig.savefig(root/(name+".svg"))
    plt.close(fig)
    drawn[name]=root/(name+".png")

draw("G18_2_FUDE_BY_BLOCK",["Distance bands","Distance and terrain strata"],
     [[float(r[k]) for r in primary] for k in ("primary_rank_r","terrain_adjusted_rank_r")],
     .582819781259415,"Within-stratum rank association",(0,.77))
draw("G18_2_RANK_BY_BLOCK",["PC1 share","PC1–3 cumulative"],
     [[float(r[k]) for r in diagnostics] for k in ("pc1_share","pc3_cumulative")],
     None,"Share of centered latent variance",(0,1.12))

sections=[
("農地筆との関連は4窓で正方向",[
 "Q3の固定64Dモデルで4窓・256中心を処理した。Mac MPSの記録は16 forward calls、2.347秒、学習更新0回。事前登録、実入力、Q3正規化、チェックポイント、出力配列と凍結CSVのSHAを実体で照合した。",
 "距離帯調整後の農地筆順位関連はB1 0.574、B2 0.330、B3 0.206、B4 0.187。窓中央値0.268、範囲0.187〜0.574。1窓ずつ除いた中央値は0.206〜0.330。G17 Q1の0.583にB1が近く、他の3窓は弱い。方向の再現は記述的に支持される。",
 "農地筆の有効枠を持つ241中心から、窓内7,174ペアを評価した。G17の96中心・4,560ペアと、対象の選定・地物支持条件・窓構造が異なる。相関の差を同一条件での効果差として扱う根拠はない。"
 ],"G18_2_FUDE_BY_BLOCK","図1｜窓別の農地筆関連。破線はG17の距離帯調整済み参照値。"),
("地形差で条件付けした結果",[
 "距離帯内で地形差を中央値分割すると、B1 0.518、B2 0.249、B3 0.177、B4 0.182に全窓で低下し、正方向は残った。B2の最短距離帯の地形差大層は−0.202、B4の最長距離帯の地形差小層は−0.209だった。",
 "B3の距離帯2・地形差大層では農地筆差大群の潜在距離中央値が差小群を0.494下回った。両群の地形差平均にも0.150の差が残る。地形層化は粗い調整であり、農地筆の独立寄与や因果効果の分離には不足する。",
 "地形13変数の順位関連は0.521、0.538、0.196、−0.093（G17は0.536）。遮断S2の対照は−0.128〜0.213で符号が混在。H27建物は測定できた3窓で0.168〜0.287（G17は0.090）。B2は共通支持7中心で適格距離帯ペアが0、係数は欠測。"
 ],None,None),
("低い有効ランクと再現範囲",[
 "64Dの有効ランクは窓内で1.31〜2.03、PC1寄与率81.5〜94.3%、上位3成分96.5〜99.3%。4窓とも非退化だが、変動は少数方向に集中した。G17は有効ランク1.33、PC1 94.6%。各窓のPCA基底は別であり、同じ軸の地理的意味を確定できない。",
 "選定窓はG17から最短1,620m。4窓の中心セルは別で、全6窓ペアの地形56セル支持が共有される。G17の96中心がQ3学習側地理に入り、実抽出では1中心が4回一致した。窓とペアの空間依存を踏まえ、有意性や独立な外部地域への汎化は評価していない。"
 ],"G18_2_RANK_BY_BLOCK","図2｜窓内PCA寄与率。各窓で別々に保存された基底に基づく。"),
("Knowledge Coreとの事後照合",[
 "数値凍結後に旧谷戸の地形文脈（RO-D02-02A）とG2-04の変数・原単位の依存設計を参照した。前者は地形支持の連続性を考える仮説を与えるが、C11など入力系譜の一部を共有し、旧調査の境界は未確定である。",
 "後者は時点、単位、空間支持、目的変数と中間量を区別する根拠となる。2015年建物、2017年分光、2021年農地筆の対応を同時期の独立景観ラベルとして扱う根拠はない。Knowledge Coreによる教師化や係数適用は行っていない。",
 "結論は、別地点・別foldで農地筆との正方向が再現し、強度と地形の関係には地点差があるという記述的結果。G14 INDEPENDENT_REFERENCE_UNAVAILABLE と景観分類精度 NOT_TESTED を維持する。"
 ],None,None)]
table="| 窓 | 農地筆中心 | ペア | 距離帯調整 | 地形差層化後 | 有効ランク | PC1 |\n|---|---:|---:|---:|---:|---:|---:|\n"
for p,d in zip(primary,diagnostics):
    table+=f"| {p['block']} | {p['fude_centers']} | {p['primary_pairs']} | {float(p['primary_rank_r']):.3f} | {float(p['terrain_adjusted_rank_r']):.3f} | {float(d['effective_rank']):.2f} | {float(d['pc1_share']):.1%} |\n"
md=f"# G18-2｜Q3別fold 再現性試験の最終報告\n\nRun `{run}`\n"
for h,paras,name,caption in sections:
    md+="\n## "+h+"\n\n"+"\n\n".join(paras)+"\n"
    if name:
        md+=f"\n![{caption}]({name}.png)\n\n{caption}\n"
    if name=="G18_2_FUDE_BY_BLOCK":
        md+="\n"+table
md+="\n## 根拠資料\n\n- [G17の保存済み技術報告](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G17_20270102_152356_3ee3fb50/G17_REPORT_JA.md)\n- [Knowledge Core 旧谷戸の地形文脈](https://github.com/wyan60/LIT/blob/main/LIT-KC/Regional_Ontology_v0.1_20261229/RO-D02-02A_YATO_TERRAIN_CONTEXT_PUBLIC_INDEX.md)\n- [G2-04 変数と原単位の依存設計](https://github.com/wyan60/LIT/blob/main/LIT-VALID/G2-04/KNOWLEDGE_MODEL_DEPENDENCY_DESIGN.md)\n"
write("G18_2_FINAL_REPORT_JA.md",md)
html=markdown.markdown(md,extensions=["tables"])
for name,path in drawn.items():
    b=path.read_bytes()
    html=html.replace(f'src="{name}.png"','src="data:image/png;base64,'+base64.b64encode(b).decode()+f'" data-source-sha256="{hashlib.sha256(b).hexdigest()}"')
write("G18_2_FINAL_REPORT_JA.html", """<!doctype html><html lang="ja"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>G18-2 最終報告</title>
<style>body{background:#edf5f2;color:#173343;font:16px/1.8 system-ui,sans-serif}main{max-width:810px;margin:2rem auto;background:white;padding:2rem}img{max-width:100%}h1,h2{color:#006960}table{border-collapse:collapse;width:100%}th,td{border-bottom:1px solid #bfd3ca;padding:.45em}</style><main>"""+html+"</main></html>\n")
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
with PdfPages(root/"G18_2_FINAL_REPORT_JA.pdf",metadata={"Title":"G18-2 Q3 final report","Subject":run}) as pdf:
    for i,(h,paras,name,caption) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.95,"LIT Phase5  /  G18-2 FINAL",color="#007b72",fontsize=12)
        fig.text(.09,.902,h,fontproperties=font,fontsize=22,color="#173343")
        fig.text(.09,.866,run,fontsize=9)
        y=.818
        for para in paras:
            line="";width=0
            for ch in para:
                n=1 if ord(ch)<128 else 2
                if width+n>72:
                    fig.text(.09,y,line,fontproperties=font,fontsize=11);y-=.025;line="";width=0
                line+=ch;width+=n
            fig.text(.09,y,line,fontproperties=font,fontsize=11);y-=.048
        if name:
            ax=fig.add_axes([.09,.14,.82,.25])
            ax.imshow(plt.imread(drawn[name]))
            ax.axis("off")
            fig.text(.09,.12,caption,fontproperties=font,fontsize=9)
        fig.text(.91,.05,f"{i} / 4",ha="right",fontsize=9)
        pdf.savefig(fig)
        plt.close(fig)
