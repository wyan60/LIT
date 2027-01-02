"""Draw source-safe figures and the G19 technical report from locked aggregates."""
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
from matplotlib.patches import Rectangle, FancyBboxPatch
import markdown

root=Path(__file__).resolve().parent
def write(n,s):
    (root/n).write_text(s,encoding="utf-8")
def read(n):
    with (root/f"G19_{n}.csv").open(newline="") as f:
        return list(csv.DictReader(f))
def fsha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
frozen=json.loads((root/"G19_FROZEN_NUMBERS.json").read_text())
run=frozen["run_id"]
for n,d in frozen["csv_sha256"].items():
    assert fsha(root/n)==d
blue="#157975"; warm="#bd713b"; dark="#193648"
pictures={}
def save(fig,name):
    for suffix in ("png","svg"):
        fig.savefig(root/f"{name}.{suffix}",dpi=125,bbox_inches="tight")
    pictures[name]=root/f"{name}.png"
    plt.close(fig)

fig,ax=plt.subplots(figsize=(7.6,2.6),layout="constrained")
ax.set(xlim=(0,10),ylim=(0,3.25));ax.axis("off")
for i in range(12):
    for j in range(8):
        ax.add_patch(Rectangle((.45+i*.17,.95+j*.17),.157,.157,
                               facecolor=blue if 4<=i<8 else "#a5d7cd",edgecolor="white"))
ax.text(1.45,2.65,"Q1 / 96 unique centers",ha="center",fontweight="bold")
ax.text(1.45,.63,"Visible / GEO / blind",ha="center")
for i in range(4):
    cx=3.2+i*.85
    ax.add_patch(Rectangle((cx,1.26),.67,.67,edgecolor=warm,facecolor="#f5e5d9"))
    ax.text(cx+.335,1.58,f"B{i+1}",ha="center",va="center")
ax.text(4.80,2.65,"Q3 / 4 × 64 centers",ha="center",fontweight="bold")
ax.text(4.80,.63,"GEO / overlapping terrain support",ha="center")
ax.annotate("",xy=(7.18,1.6),xytext=(6.53,1.6),arrowprops={"arrowstyle":"->","color":dark})
ax.add_patch(FancyBboxPatch((7.3,1.15),2.25,.92,boxstyle="round,pad=.10",facecolor="#e1f2ef",edgecolor=blue))
ax.text(8.42,1.62,"Centered PCA\n+ PC1 residual",ha="center",va="center")
ax.text(8.42,.63,"Separate checkpoint spaces",ha="center")
save(fig,"G19_SUPPORT_DIAGRAM")
fig,axs=plt.subplots(1,2,figsize=(7.6,2.9),layout="constrained")
scree=read("SCREE")
for scope,label,color in (("Q1_VISIBLE_NEIGHBOR","Q1 Visible",blue),
                          ("Q1_TARGET_HIDDEN_GEO_CONTEXT","Q1 GEO",warm),
                          ("Q3_POOLED","Q3 pooled","#4269a7"),
                          ("Q3_WITHIN_CONCAT","Q3 within-centered","#7963a4")):
    vals=[r for r in scree if r["scope"]==scope and r["scaling"]=="CENTER"][:10]
    axs[0].plot([int(r["pc"]) for r in vals],[float(r["share"]) for r in vals],marker="o",ms=2.5,label=label,color=color)
axs[0].set(xlabel="Component order",ylabel="Variance share",ylim=(0,1))
axs[0].legend(fontsize=7,frameon=False)
rs=read("RANK")
scopes=["Q3_B1","Q3_B2","Q3_B3","Q3_B4","Q3_POOLED","Q3_WITHIN_CONCAT"]
for i,(mode,c) in enumerate((("CENTER",blue),("ZSCORE",warm))):
    axs[1].barh([j+(i-.5)*.28 for j in range(6)],
                [float(next(r["effective_rank"] for r in rs if r["scope"]==k and r["scaling"]==mode)) for k in scopes],
                height=.26,color=c,label={"CENTER":"Centered","ZSCORE":"Axis z-score"}[mode])
axs[1].set(yticks=list(range(6)),yticklabels=["B1","B2","B3","B4","Pooled","Within-centered"],xlabel="Effective rank",xlim=(0,5))
axs[1].invert_yaxis()
axs[1].legend(fontsize=7,frameon=False,loc="upper center",bbox_to_anchor=(.5,1.16),ncol=2)
save(fig,"G19_VARIANCE_SPECTRUM")
fig,axs=plt.subplots(1,2,figsize=(7.6,2.7),layout="constrained")
relation=read("FACTOR_ASSOCIATIONS"); geometry=read("GEOMETRY")
for i,(space,c,l) in enumerate((("RAW",blue,"Full"),("PC1_REMOVED",warm,"PC1 removed"))):
    g=[next(float(r["hit_10m"]) for r in geometry if r["scope"]==k and r["space"]==space) for k in scopes[:4]]
    f=[next(float(r["rank_r"]) for r in relation if r["scope"]==k and r["factor"]=="FUDE2021" and r["conditioning"]=="DISTANCE_AND_TERRAIN" and r["space"]==space) for k in scopes[:4]]
    for ax,vals in zip(axs,(f,g)):
        ax.barh([j+(i-.5)*.27 for j in range(4)],vals,height=.25,label=l,color=c)
for ax in axs:
    ax.set(yticks=range(4),yticklabels=["B1","B2","B3","B4"])
    ax.invert_yaxis()
axs[0].axvline(0,color=dark,lw=.6)
axs[0].set(xlabel="Fude rank r, distance + terrain",xlim=(-.24,.67))
axs[1].axvline(4/63,color=dark,ls="--",lw=.85,label="Exchangeable reference")
axs[1].set(xlabel="Directed 10 m edges found by latent 4NN",xlim=(0,.6))
axs[1].legend(frameon=False,fontsize=7,loc="upper center",bbox_to_anchor=(.5,1.24),ncol=2)
save(fig,"G19_RESIDUAL_DIAGNOSTICS")

sections=[
("対象・事前固定・Q1マスク",[
 "G17 Q1の同一96中心×可視・GEO・全遮断と、G18-2 Q3の4窓256中心×GEOを分析した。両方とも二群同時モデル。埋め込み・入力・選定・モデルのSHAを開封前に照合して仕様とコードを固定。保存済み配列だけを使用した。",
 "Q1の有効ランクは可視2.62、GEO 1.33、全遮断は零分散でcollapse。PC1寄与率は可視68.1%、GEO 94.6%。軸標準化後も3.72対2.14で順序が残り、4×4部分を一つ除く6通りすべてでGEOが低い。",
 "中心化後の分散固有値比に対するエントロピー指数を主指標とした。Q1 GEOの数値ランクは最大特異値比1e−5で62、1e−4で48。有効ランクは分散集中の指標で、数値ランクや64D全体の容量とは異なる。参加比と両閾値の全表を収録。"
 ],"G19_SUPPORT_DIAGRAM","図1｜対象と解析の模式図。原位置とQ3窓の距離は表示していない。"),
("空間支持とQ3の分散分解",[
 "Q3窓内の有効ランクは1.31〜2.03、軸標準化後は2.15〜3.26。256中心をまとめると2.36、窓ごとに平均を引いてから連結すると2.98。全偏差平方和の61.3%は窓平均の差に由来する。",
 "窓を一つ除くとpooled有効ランクは1.36〜2.47。局所PC1間の絶対コサインは0.28〜0.99（同じQ3の6窓ペア）。同一チェックポイント内でも主方向は窓に依存する。Q1とQ3の軸を直接比較していない。",
 "既存の約100m疎点集合（各90中心）のGEO有効ランクはQ1 2.69、Q3 1.83。G15はG13のランクを継承している。密なQ3 pooled値との差は標本範囲と支持の違いを含み、窓サイズだけの効果は識別できない。"
 ],"G19_VARIANCE_SPECTRUM","図2｜分散スペクトルと軸標準化の感度。左図は成分順位のみを比較。"),
("PC1を除いて残る情報",[
 "Q3の10m隣接辺を潜在4近傍で回収した割合は、元空間39.3〜43.8%、PC1除去後31.7〜43.8%。交換可能な順位の参照値は6.35%。残差先頭成分のrook Moran Iは0.25〜0.78。記述比較であり推測検定は行っていない。",
 "距離帯と地形差を揃えた農地筆の関連は、PC1除去後にB1 0.379、B2 0.105、B3 0.567、B4 −0.126。元空間では0.518、0.249、0.177、0.182。説明情報がPC1に集中する度合いは窓で異なる。",
 "B4の地形関連は−0.093から0.603へ変化。建物はB2で支持不足、B1も適格24ペアで限られる。地形と農地筆の関連は残差診断として扱い、独立した寄与、因果効果、元の主評価の置き換えには使わない。"
 ],"G19_RESIDUAL_DIAGNOSTICS","図3｜PC1除去後に残る農地筆関連と10m近傍の回収率。"),
("科学的判断と次期実験",[
 "H1はQ1の同一地点・同一モデルのmask差として観測支持。Q3はGEOのみ。H2は入力群の関係が窓と成分に依存するという部分的な支持で、単一軸が局所構造を尽くす仮説は観測窓で反証された。",
 "H3は同一Q3内の窓平均差と支持の影響を支持。H4の再構成目標、H5のアーキテクチャ・正規化に由来するcollapseの原因は識別不能。G20候補は独立地点・固定入力・事前登録の下で、元のS2再構成と別目的を同一モデル容量で比較する。128D化とmask改変は個別要因として扱う。",
 "Q3全6窓ペアは地形56セル支持を共有し、同一物件IDの共有は入力配列から照合できない。Q1とQ3の学習域は異なり、G17の1中心がQ3学習抽出に4回一致した既存記録を継承。空間依存を考慮し、有意性は主張しない。",
 "数値固定後にKnowledge Core旧谷戸文脈とG2-04を参照した。2015年建物、2017年分光、2021年農地筆の来歴と支持を区別し、外部真値・教師・係数へ転用していない。独立景観境界なし、分類精度NOT_TESTEDを維持する。"
 ],None,None)]
md=f"# G19｜64D表現の低ランク化・情報寄与診断\n\nRun `{run}`\n"
for h,paras,n,cap in sections:
    md+="\n## "+h+"\n\n"+"\n\n".join(paras)+"\n"
    if n:
        md+=f"\n![{cap}]({n}.png)\n\n{cap}\n"
md+="""\n## 検収と参照

実測の数表はRANK、SCREE、Q3_DECOMPOSITION、AXIS_STABILITY、DISTANCE_BINS、GEOMETRY、FACTOR_ASSOCIATIONS、OBJECT_SUPPORT、LEAVE_BLOCK_OUT、SPARSE_REFERENCE。崩壊条件の近傍・相関は定義せず、表にcollapseとして記録した。距離分布は元の潜在単位。農地筆の比較は正の有効枠がある中心に限り、建物は建物・農地筆の共通支持を使う。

主指標は窓内に中心化した64Dのスペクトル。感度分析は標準偏差が1e−8を超える軸だけを標準化。地理距離帯は10m、(10,20]、(20,40]、(40,60]、60m超。地域・入力因子の相関を示すが、景観クラス精度は評価範囲外。

- [Knowledge Core 旧谷戸の地形文脈](https://github.com/wyan60/LIT/blob/main/LIT-KC/Regional_Ontology_v0.1_20261229/RO-D02-02A_YATO_TERRAIN_CONTEXT_PUBLIC_INDEX.md)
- [G2-04 指標・変数・原単位推計](https://github.com/wyan60/LIT/blob/main/LIT-VALID/G2-04/KNOWLEDGE_MODEL_DEPENDENCY_DESIGN.md)
"""
write("G19_REPORT_JA.md",md)
html=markdown.markdown(md)
for name,p in pictures.items():
    html=html.replace(f'src="{name}.png"','src="data:image/png;base64,'+
                      base64.b64encode(p.read_bytes()).decode()+f'" data-source-sha256="{fsha(p)}"')
write("G19_REPORT_JA.html", """<!doctype html><html lang="ja"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>G19 64D表現診断</title>
<style>body{background:#eef5f1;color:#193648;font:16px/1.85 system-ui}main{background:white;max-width:800px;margin:2rem auto;padding:2rem}h1,h2{color:#006965}img{max-width:100%}</style><main>"""+html+"</main></html>\n")
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
with PdfPages(root/"G19_REPORT_JA.pdf",metadata={"Title":"LIT Phase5 G19","Subject":run}) as pdf:
    for i,(heading,paras,name,cap) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.955,"LIT Phase5  /  G19",color=blue,fontsize=12)
        fig.text(.09,.91,heading,fontproperties=font,fontsize=24,color=dark)
        fig.text(.09,.875,run,fontsize=9)
        y=.826
        for para in paras:
            line="";width=0
            for ch in para:
                n=1 if ord(ch)<128 else 2
                if width+n>72:
                    fig.text(.09,y,line,fontproperties=font,fontsize=10.7,color=dark)
                    y-=.023;line="";width=0
                line+=ch;width+=n
            fig.text(.09,y,line,fontproperties=font,fontsize=10.7,color=dark)
            y-=.043
        if name:
            ax=fig.add_axes([.09,.140,.82,.25])
            ax.imshow(plt.imread(pictures[name]));ax.axis("off")
            fig.text(.09,.116,cap,fontproperties=font,fontsize=9,color=dark)
        fig.text(.91,.052,f"{i} / 4",ha="right",fontsize=9)
        pdf.savefig(fig);plt.close(fig)
manifest={**frozen,"g19_a":"PASS_ARCHIVE_ARRAY_DIAGNOSTICS",
          "g19_b":"EXPLORATORY_INTERPRETATION_AND_DESIGN",
          "knowledge_core_posthoc":"READ_AFTER_NUMERIC_FREEZE_INTERPRETATION_ONLY",
          "source_lock":"G19_PRE_ANALYSIS_LOCK.json","environment":"Mac arm64 lit NumPy/SciPy",
          "archival_status":"SEPARATE_REMOTE_READBACK_RECEIPT","formal_adoption":"HOLD"}
write("G19_RUN_MANIFEST.json",json.dumps(manifest,indent=2,ensure_ascii=False)+"\n")
