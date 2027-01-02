"""Render final G20 report using verified aggregates exclusively."""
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
manifest=json.loads((root/"G20_FINAL_RUN_MANIFEST.json").read_text())
run=manifest["run_id"]
geo="TARGET_HIDDEN_GEO_CONTEXT"
folds=["Q1","Q2","Q3"]
blue="#137975";gold="#bb7143";ink="#173748"
figs={}
def csvrows(name):
    with (root/name).open(newline="") as f:
        return list(csv.DictReader(f))
def save(fig,n):
    for ext in ("png","svg"):
        fig.savefig(root/(n+"."+ext),dpi=127,bbox_inches="tight")
    figs[n]=root/(n+".png")
    plt.close(fig)

paired=manifest["selected_metrics"]
latent=csvrows("G20_ALL_LATENT_CHANGES.csv")
errors=csvrows("G20_ALL_ERROR_CHANGES.csv")
loss=csvrows("G20_LOSS.csv")
fig,axes=plt.subplots(1,2,figsize=(7.5,2.8),layout="constrained")
for offset,k,label,color in ((-.17,"raw_mse_cost","Raw",blue),(.17,"scaled_mse_cost","Train-scaled",gold)):
    axes[0].bar([j+offset for j in range(3)],[r[k]*100 for r in paired],.31,color=color,label=label)
axes[0].set(xticks=range(3),xticklabels=folds,ylabel="GEO MSE change (%)")
axes[0].legend(frameon=False,fontsize=8)
for offset,k,label,color in ((-.17,"effective_rank","Centered",blue),(.17,"zscore_effective_rank","Axis z-score",gold)):
    a=[next(float(x["delta"]) for x in latent if x["fold"]==f and x["context"]==geo and x["metric"]==k) for f in folds]
    axes[1].bar([j+offset for j in range(3)],a,.31,color=color,label=label)
axes[1].set(xticks=range(3),xticklabels=folds,ylabel="GEO effective-rank change")
axes[1].legend(frameon=False,fontsize=8)
for ax in axes: ax.axhline(0,lw=.8,color=ink)
save(fig,"G20_GEO_TRADEOFF")

fig,axes=plt.subplots(1,3,figsize=(7.7,2.7),layout="constrained",sharey=True)
mz=["VISIBLE_NEIGHBOR",geo,"NO_CONTEXT_BLIND_CONTROL"]
for ax,mode,title in zip(axes,mz,("Visible","GEO","Blind")):
    sub=[x for x in errors if x["context"]==mode and x["metric"]=="raw_mse" and x["band"]!="ALL_G10_BANDS"]
    names=[x["band"] for x in sub if x["fold"]=="Q1"]
    data=[[next(float(x["relative_change"])*100 for x in sub if x["fold"]==f and x["band"]==b) for f in folds] for b in names]
    im=ax.imshow(data,cmap="RdBu_r",vmin=-1.8,vmax=1.8,aspect="auto")
    ax.set(yticks=range(10),yticklabels=names,xticks=range(3),xticklabels=folds,title=title)
fig.colorbar(im,ax=list(axes),label="Raw MSE change (%)",shrink=.85)
save(fig,"G20_BAND_MSE_CHANGES")

fig,axes=plt.subplots(2,3,figsize=(7.7,3.3),layout="constrained",sharex=True)
for i,f in enumerate(folds):
    for arm,label,c in (("CONTROL","Control",blue),("VARIANCE_AUX","Variance aux",gold)):
        t=[x for x in loss if x["fold"]==f and x["arm"]==arm]
        axes[0,i].plot([int(x["step"]) for x in t],[float(x["mse"]) for x in t],c=c,lw=.85,label=label)
        if arm=="VARIANCE_AUX":
            axes[1,i].plot([int(x["step"]) for x in t],[float(x["var_aux"]) for x in t],c=c,lw=.9)
    axes[0,i].set_title(f)
    axes[1,i].set_xlabel("Update")
axes[0,0].set_ylabel("Training S2 MSE")
axes[1,0].set_ylabel("Unweighted auxiliary")
axes[0,0].legend(frameon=False,fontsize=6)
save(fig,"G20_LOSS_CURVES")

sections=[
("事前基準を満たした範囲",[
 "通常Mac MPSのQ1・Q2・Q3で補助条件を各60更新、計180更新。CONTROLは既存G12を再利用した。初期重みと実マスクのSHA、第1バッチのS2 MSEは全foldで一致した。回収時のモデル再学習と再推論は0回。",
 "中心化GEO有効ランクの差はQ1 +0.0068、Q2 −0.0166、Q3 +0.0163。上昇は2/3 foldで、rawとtrain-scaled MSEの悪化は全foldで5%以下。事前登録の記述的候補条件を満たした。",
 "軸標準化後の有効ランク差はQ1 −0.0385、Q2 −0.0202、Q3 −0.0654。中心化ランクの最大上昇は約0.016であり、測り方に頑健な改善までは観測していない。GEO PC1寄与率はQ1 −0.98、Q2 +0.27、Q3 −0.37ポイント。"
 ],"G20_GEO_TRADEOFF","図1｜同一heldout条件の補助損失効果。中心化ランクと軸標準化感度を併記。"),
("精度・バンド別の悪化",[
 "GEOのraw MSE差はQ1 +0.142%、Q2 −0.356%、Q3 +0.023%。scaled MSEは−0.019%、−0.170%、+0.009%。raw MAEは+0.025%、−0.092%、−0.050%、scaled MAEは−0.021%、−0.058%、−0.035%。",
 "GEOのバンド別MSEは30組中12組、MAEは11組で悪化した。GEO最大はQ2 B12でMSE +0.565%、MAE +0.491%。可視の最大MSE悪化はQ3 B3 +0.601%、全遮断ではQ2 B6 +0.983%。悪化・改善の全件は付属CSVに収録。",
 "GEOの補助条件はtrain-meanのMSEを全foldで下回った。二群k8よりrawとscaledのMSEが良かったのはQ3のみ。Q1・Q2にはk8の優位が残った。帯域の改善・悪化は同じtrain尺度を使うため、各fold・バンド内の相対値はrawとscaledで一致する。"
 ],"G20_BAND_MSE_CHANGES","図2｜可視・GEO・全遮断におけるバンド別raw MSEの相対差。"),
("学習ログと地理診断",[
 "実体の学習ログはCONTROLと補助条件あわせて360行。補助項の第1更新から第60更新への変化はQ1 0.149→0.277、Q2 0.205→0.298、Q3 0.205→0.249。バッチが変わるため、端点の差で収束や分散低下を判断しない。",
 "GEOの地理4近傍回収率はQ1・Q3で同じ、Q2で+0.60ポイント。距離帯調整後の地形関連はQ1 −0.00361、Q2 −0.00338、Q3 +0.00004。可視条件では地形関連が全foldで弱まった。全遮断は両モデルともcollapseで、近傍と地形相関は未定義。",
 "現物SHAでMPS記録、重み、予測、ログ、凍結表を検証。保存済み配列からモデルを呼ばず、27スコア行、270バンド行、18潜在診断行を独立に数値照合した。MPSセッションの経過は3.593秒。"
 ],"G20_LOSS_CURVES","図3｜両条件のS2損失と補助項の実ログ。補助項は係数0.01を掛ける前の値。"),
("G12・G19との関係と研究判断",[
 "G12の同一疎点heldout対照を使用し、中心化ランクはQ1 2.691、Q2 1.994、Q3 1.827だった。G19のG17 Q1 GEO 1.33、G18-2 Q3窓内1.31〜2.03は10m窓に基づく。標本支持の異なる値をG20の効果量に使っていない。",
 "この比較で変更した要因は固定係数の補助目標。単一seedと関連するfoldにおける小幅な変化で、低ランク化の一般原因や独立した地理情報の改善は確定できない。本試験後もG19の既往H4判定と研究モデル採用HOLDを維持。",
 "数値固定後にKnowledge CoreのG2-04と旧谷戸文脈を確認。目的変数・中間量と独立観測の区別に使用し、学習教師や係数には使用していない。G14独立境界INDEPENDENT_REFERENCE_UNAVAILABLE、景観分類精度NOT_TESTED。"
 ],None,None)]
table="| fold | heldout | raw MSE | scaled MSE | raw MAE | scaled MAE | 有効ランク |\n|---|---:|---:|---:|---:|---:|---:|\n"
for r in paired:
    v=[r[k] for k in ("raw_mse_cost","scaled_mse_cost","raw_mae_cost","scaled_mae_cost")]
    table+=f"| {r['fold']} | {r['n']} | "+" | ".join(f"{x:+.3%}" for x in v)+f" | {r['rank_control']:.3f} → {r['rank_aux']:.3f} |\n"
md=f"# G20｜S2再構成と表現分散補助損失の比較\n\nRun `{run}`\n"
for i,(h,paras,n,cap) in enumerate(sections):
    md+="\n## "+h+"\n\n"+"\n\n".join(paras)+"\n"
    if i==0: md+="\n"+table
    if n: md+=f"\n![{cap}]({n}.png)\n\n{cap}\n"
md+="\n## 参照と検証\n\n- [実行引継ぎ Issue #84](https://github.com/wyan60/LIT/issues/84#issuecomment-8302710392)\n- [G2-04 指標・変数・原単位の関係](https://github.com/wyan60/LIT/blob/main/LIT-VALID/G2-04/KNOWLEDGE_MODEL_DEPENDENCY_DESIGN.md)\n- [旧谷戸地形文脈](https://github.com/wyan60/LIT/blob/main/LIT-KC/Regional_Ontology_v0.1_20261229/RO-D02-02A_YATO_TERRAIN_CONTEXT_PUBLIC_INDEX.md)\n"
stem="G20_FINAL_REPORT_JA"
(root/(stem+".md")).write_text(md)
html=markdown.markdown(md,extensions=["tables"])
for n,p in figs.items():
    b=p.read_bytes()
    html=html.replace(f'src="{n}.png"','src="data:image/png;base64,'+base64.b64encode(b).decode()+f'" data-source-sha256="{hashlib.sha256(b).hexdigest()}"')
(root/(stem+".html")).write_text("""<!doctype html><html lang="ja"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>G20 最終報告</title>
<style>body{background:#edf6f2;color:#173748;font:16px/1.85 system-ui}main{max-width:820px;margin:2rem auto;padding:2rem;background:white}h1,h2{color:#00685f}img{max-width:100%}th,td{padding:.4em;border-bottom:1px solid #c2d7cf}table{border-collapse:collapse}</style><main>"""+html+"</main></html>\n")
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
with PdfPages(root/(stem+".pdf"),metadata={"Title":"G20 controlled variance objective: final technical report","Subject":run}) as pdf:
    for i,(h,paras,n,cap) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.95,"LIT Phase5  /  G20 FINAL",fontsize=12,color=blue)
        fig.text(.09,.904,h,fontsize=23,fontproperties=font,color=ink)
        fig.text(.09,.870,run,fontsize=9,color=ink)
        y=.822
        for para in paras:
            line="";width=0
            for ch in para:
                w=1 if ord(ch)<128 else 2
                if width+w>72:
                    fig.text(.09,y,line,fontproperties=font,fontsize=10.7,color=ink);y-=.024
                    line="";width=0
                line+=ch;width+=w
            fig.text(.09,y,line,fontproperties=font,fontsize=10.7,color=ink);y-=.044
        if n:
            ax=fig.add_axes([.09,.137,.82,.29])
            ax.imshow(plt.imread(figs[n]));ax.axis("off")
            fig.text(.09,.114,cap,fontproperties=font,fontsize=9,color=ink)
        fig.text(.91,.051,f"{i} / 4",ha="right",fontsize=9)
        pdf.savefig(fig);plt.close(fig)
