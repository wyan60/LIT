"""Build illustrated stage reports entirely from source-safe aggregates."""
import base64,csv,hashlib,json,shutil
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import markdown

top=Path(__file__).resolve().parent
def stage(i): return next(top.glob(f"G{i}_*"))/"safe"
def rows(i,name):
    with (stage(i)/name).open(newline="") as f:return list(csv.DictReader(f))
def manifest(i):return json.loads((stage(i)/f"G{i}_RUN_MANIFEST.json").read_text())
blue="#197a74";gold="#b97444";ink="#193743"
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
def save(i,fig,name):
    for ext in ("svg","png"):fig.savefig(stage(i)/f"{name}.{ext}",dpi=124,bbox_inches="tight")
    plt.close(fig)
def decorate(ax):
    ax.spines[["top","right"]].set_visible(False)

pair=rows(21,"G21_PAIRED_COUNTEREXAMPLES.csv")
figure,axes=plt.subplots(1,2,figsize=(7.6,2.7),layout="constrained")
for offset,key,label,c in ((-.16,"raw_mse_cost","Raw MSE",blue),(.16,"scaled_mse_cost","Scaled MSE",gold)):
    axes[0].bar([i+offset for i in range(3)],[float(r[key])*100 for r in pair],.3,label=label,color=c)
axes[1].bar(range(3),[float(r["rank_gain"]) for r in pair],.5,color=[blue,gold,blue])
for a,title in zip(axes,("GEO MSE relative change (%)","Centered effective-rank change")):
    a.axhline(0,lw=.7,color=ink);a.set(xticks=range(3),xticklabels=[r["fold"] for r in pair],ylabel=title);decorate(a)
axes[0].legend(frameon=False,fontsize=8)
save(21,figure,"G21_PAIRED_DIAGNOSTIC")

p=rows(22,"G22_NATURAL_GEOMETRY_COMPARISONS.csv")
drops=rows(22,"G22_OBJECT_AND_TERRAIN_REMOVALS.csv")
figure,axes=plt.subplots(1,2,figsize=(7.7,2.8),layout="constrained")
sim=[r for r in p if r["reference"]=="NATURAL_ONLY" and r["arm"]=="TWO_GROUP_SIMULTANEOUS"]
for off,k,l,c in ((-.16,"raw_gain","Raw",blue),(.16,"scaled_gain","Scaled",gold)):
    axes[0].bar([i+off for i in range(3)],[float(r[k])*100 for r in sim],.30,label=l,color=c)
axes[0].set(xticks=range(3),xticklabels=[r["fold"] for r in sim],ylabel="Gain vs natural-only (%)")
axes[0].legend(frameon=False,fontsize=8)
for f,c in zip(("Q1","Q2","Q3"),(blue,gold,"#5676a2")):
    group=[r for r in drops if r["arm"]=="TWO_GROUP_SIMULTANEOUS" and r["fold"]==f]
    axes[1].plot([r["removed"].replace("drop_","").replace("all_objects","all objects") for r in group],
                 [float(r["scaled_pct_delta"]) for r in group],"-o",ms=3,label=f,color=c)
axes[1].axhline(0,lw=.7,color=ink);axes[1].set(ylabel="GEO scaled MSE change on removal (%)")
axes[1].legend(frameon=False,fontsize=8)
for a in axes:decorate(a)
save(22,figure,"G22_MODALITY_DIAGNOSTIC")

s=rows(23,"G23_COARSE_SCHEMATICS.csv")
z=rows(23,"G23_SENSITIVITY.csv")
w=list(dict.fromkeys(r["window"] for r in s))
figure,axes=plt.subplots(1,5,figsize=(8.1,2.4),layout="constrained")
colors=["#287e75","#d17e49","#5d7ca9"]
for a,k in zip(axes,w):
    vals=[r for r in s if r["window"]==k]
    for r in vals:
        x,y=float(r["relative_macro_col"]),float(r["relative_macro_row"])
        a.add_patch(Rectangle((x,y),.96,.96,facecolor=colors[int(r["dominant_id"])],alpha=.40+.60*float(r["purity"])))
        a.text(x+.48,y+.48,f"{float(r['purity']):.0%}",ha="center",va="center",fontsize=8)
    a.set(xlim=(0,3 if k=="Q1_UNION" else 2),ylim=(2,0),aspect="equal",title=k.replace("_"," "))
    a.axis("off")
save(23,figure,"G23_COARSE_LOCAL_MAP")
figure,ax=plt.subplots(figsize=(7.2,2.8),layout="constrained")
a=[[float(r["ari_omitted"]) for r in z if r["window"]==k and r["method"]=="DROP_TWO_BLOCKS"] for k in w]
ax.boxplot(a,labels=[k.replace("_"," ") for k in w],showfliers=True)
for method,color,marker in (("ROOK_WARD",gold,"D"),("PCA3",blue,"o")):
    v=[next(float(r["ari_full"]) for r in z if r["window"]==k and r["method"]==method) for k in w]
    ax.scatter(range(1,6),v,label=method,color=color,marker=marker,zorder=3)
ax.set(ylabel="Adjusted Rand index",ylim=(-.25,1.10));ax.axhline(0,color=ink,lw=.7);ax.legend(fontsize=8,frameon=False,loc="lower left");decorate(ax)
save(23,figure,"G23_STABILITY")

internal=rows(23,"G23_INTERNAL_STRUCTURE.csv")
ref=rows(24,"G24_REFERENCE_ELIGIBILITY.csv")
figure,axes=plt.subplots(1,2,figsize=(7.6,2.7),layout="constrained")
for off,k,l,c in ((-.16,"same_edge_fraction","Observed",blue),(.16,"fixed_count_permutation_median","Permuted median",gold)):
    axes[0].bar([i+off for i in range(5)],[float(r[k])*100 for r in internal],.29,label=l,color=c)
axes[0].set(xticks=range(5),xticklabels=["Q1","B1","B2","B3","B4"],ylabel="Same-group 10m edges (%)")
axes[0].legend(frameon=False,fontsize=7)
axes[1].barh([0,1],[len(ref),sum(r["eligible"]=="YES" for r in ref)],color=[blue,gold])
axes[1].set(yticks=[0,1],yticklabels=["Screened evidence","Eligible reference"],xlabel="Records reviewed",xlim=(0,20))
axes[1].invert_yaxis()
axes[1].text(len(ref)+.25,0,str(len(ref)),va="center");axes[1].text(.23,1,"0",va="center")
for a in axes:decorate(a)
save(24,figure,"G24_INTERNAL_AND_REFERENCE")

report={
21:[("同じ評価条件で候補を比較",[
 "G20の正式保存済みQ1〜Q3数表をそのまま読んだ。GEO中心化ランクが上昇したQ1でraw MSEとraw MAE、Q3でraw・scaled MSEが悪化した。Q2はランクが下がった一方、4種類の誤差が改善した。",
 "軸標準化ランクは3/3で低下。地理4近傍回収率はQ2のみ+0.60ポイント、地形との対応はQ1・Q2で低下。rank単独で候補を選ばず、同じheldoutでCONTROLとAUXを並列研究候補に残した。",
 "G19の密なG12 CONTROLではQ3の窓平均差が全変動の61.3%。農地筆・地形の残差関連は窓で異なり、建物は一部で支持が不足する。AUXの同じ密窓の比較と地物寄与は未検証で、候補間の空間性能の優劣は確定していない。"
 ],"G21_PAIRED_DIAGNOSTIC","図1｜同一foldのGEO誤差と中心化有効ランクの差。")],
22:[("自然系・複合系を再利用し文字適格性を確認",[
 "G12の自然系から二群同時へ比較すると、3/3 foldでraw・scaled MSEとも改善した。段階投入も自然系を3/3 foldで上回る。段階投入と同時投入の差は小さく、Q3では段階投入のraw・scaled MSEが同時投入より悪い。",
 "G13の地形・建物・農地筆の除去を保存済み評価から確認した。Q1同時モデルでは地形除去でraw MSEが2.02%改善、scaled MSEは1.90%悪化。地物除去の強い影響と地形の指標依存を、入力支持つきの感度として記録した。",
 "G7の4文字系統は、旧調査・用語台帳・2015活動記録の時点、空間支持、利用条件が異なる。G10の適格heldout文字が不足した記録を継承。文書を10mへ強制配置せず、地域・経路の対応 と時点・権利を固定できる比較だけ次期候補に残した。",
 "地域文字はNOT_TESTED_INPUT_ELIGIBILITY。初期化や容量を保った無文字対照、地域支持付き文字、地域・時点を分離したシャッフル対照の比較設計を記録した。追加学習・追加推論は0回。"
 ],"G22_MODALITY_DIAGNOSTIC","図1｜自然系に対する同時二群の改善と、入力除去による誤差変化。")],
23:[("保存済み10m埋め込みから局所区分を形成",[
 "対象はQ1の同一96中心とQ3の64中心×4窓、計352中心。G12 CONTROLのGEO 64Dを各窓で中心化し、事前固定したk=3で区分した。ラベルは窓内ID。AE・ES・既存土地利用分類・Knowledge Coreは教師にもkの選択にも使用していない。",
 "同一区分の10m隣接辺は76.8〜92.0%。同じクラス頻度を保ったラベル置換の中央値は42.0〜79.5%。5窓の連結成分は4〜8で、一つの区分に分離パッチが含まれる。面積は標本中心ごとに100m²とした名目面積を数表に記録。",
 "図は16セルごとの最頻IDと占有率を表示する模式図。窓間の位置関係は描いていない。正確な位置と個別セル区分はMac閉域。地物・地形支持と時点差を保持し、全域16万セル級の推論や地図化は実施していない。"
 ],"G23_COARSE_LOCAL_MAP","図1｜4×4セル単位の集計。色の意味は窓ごとに異なる。"),
 ("手法・再標本・地形感度",[
 "PCA上位3成分での区分は5窓すべてで元区分と一致した。Q1の可視とGEOも一致。初期値だけを変えた比較は4窓で一致し、B4の最低ARIは0.886だった。",
 "近接制約付きWardとの一致はARI 0.176〜0.924。連続する4×4ブロックを二つ除外したとき、除外中心でのARIは全50回で−0.161〜1.000。Q3 B2とB4は特に手法依存が見られる。Q1とQ3はモデルと地点が違い、fold差の原因を分離できない。追加seedはクラスタ初期化だけを変更。",
 "境界を跨ぐ隣接辺は5窓中4窓で地形差が大きいが、Q3 B3は同方向でなかった。建物・農地筆の有効枠は不均一で、地形も入力由来。これらは境界精度を意味しない。全域拡張では別途、適格セル・halo・入出力コストの受入が必要。"
 ],"G23_STABILITY","図2｜箱は空間ブロック除外。点は全中心での手法感度。")],
24:[("独立参照の適格性と到達点",[
 "G14に登録済みの11候補を来歴から引き継ぎ、Catalogと所有者アクセスのDriveを選択探索した。C12の谷戸記録はDEMと既存AEに由来。旧谷戸8ポリゴンは線の観測年と内外枠が未確定。航空写真候補は独立境界の精度と両側支持が確認できない。",
 "追加検索で見つかった概念報告、C12、旧結果表、地域外資料、国勢調査区画も要件を満たさなかった。旧結果表はファイルの存在を確認したが、観測年・地域・GIS支持の内容は未検証。探索は既存の許可済み所在に限定し、参照の不存在は断定していない。",
 "本範囲の適格独立参照は0件。G14 INDEPENDENT_REFERENCE_UNAVAILABLE、景観分類精度NOT_TESTED。内部の空間連続性と再標本感度を別軸で報告し、独立参照との境界内・跨ぎ比較は実行0件。"
 ],"G24_INTERNAL_AND_REFERENCE","図1｜左は内部の同一区分辺、右は独立参照の適格性。"),
 ("系譜と科学的な残課題",[
 "G20は損失変更の小幅な効果まで、G21は候補の並列保持、G22は自然・地物の再利用と文字保留、G23は局所の無教師区分まで到達。G24は来歴・時点・支持・独立性を検査し、限定的な内部構造の根拠を固定した。",
 "2015年建物、2017年S2、2021年農地筆を別時点として扱う。旧調査や自治体計画を観測境界に転用せず、Knowledge Coreは定性的な来歴解釈に限る。評価を成立させるには独立した位置・観測時点・判読単位・範囲・誤差付きの参照を取得し、事前固定した空間ブロックで照合する必要がある。",
 "G23の5窓は局所支持の限定例であり、Q3の地形haloが窓間で重複する。空間的な再標本感度の弱い事例を含むため区分はPROVISIONAL、正式なモデル／景観意味論採用はHOLDを維持した。"
 ],None,None)]}
titles={21:"表現の質と地理情報寄与",22:"段階的モダリティ検証",23:"局所無教師区分と安定性",24:"独立参照検証と総合報告"}
for i,pages in report.items():
    dest=stage(i);id=manifest(i)["run_id"];name=f"G{i}_REPORT_JA"
    shutil.copyfile(Path(__file__),dest/Path(__file__).name)
    md=f"# G{i}｜{titles[i]}\n\nRun `{id}`\n"
    for h,paras,n,c in pages:
        md+="\n## "+h+"\n\n"+"\n\n".join(paras)+"\n"
        if n:md+=f"\n![{c}]({n}.png)\n\n{c}\n"
    md+="\n## 根拠\n\n- [Issue #85](https://github.com/wyan60/LIT/issues/85)\n- [連続実行規程](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G20_TO_G24_CONTINUOUS_AGENT_EXECUTION_POLICY_20270102.md)\n"
    (dest/(name+".md")).write_text(md)
    html=markdown.markdown(md)
    for _,_,n,_ in pages:
        if n:
            b=(dest/(n+".png")).read_bytes()
            html=html.replace(f'src="{n}.png"','src="data:image/png;base64,'+base64.b64encode(b).decode()+f'" data-source-sha256="{hashlib.sha256(b).hexdigest()}"')
    (dest/(name+".html")).write_text(f"""<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>G{i} {titles[i]}</title>
<style>body{{background:#eef6f2;color:#193743;font:16px/1.85 system-ui}}main{{max-width:810px;margin:2rem auto;background:#fff;padding:2rem}}h1,h2{{color:#00695f}}img{{max-width:100%}}</style><main>"""+html+"</main></html>\n")
    with PdfPages(dest/(name+".pdf"),metadata={"Title":f"LIT Phase5 G{i}","Subject":id}) as pdf:
        for j,(h,paras,n,cap) in enumerate(pages,1):
            fig=plt.figure(figsize=(8.27,11.69))
            fig.text(.09,.951,f"LIT Phase5  /  G{i}",fontsize=12,color=blue)
            fig.text(.09,.903,h,fontsize=22,fontproperties=font,color=ink)
            fig.text(.09,.868,id,fontsize=9,color=ink)
            y=.816
            for para in paras:
                line="";width=0
                for ch in para:
                    w=1 if ord(ch)<128 else 2
                    if width+w>72:
                        fig.text(.09,y,line,fontproperties=font,fontsize=10.8,color=ink)
                        y-=.024;line="";width=0
                    line+=ch;width+=w
                fig.text(.09,y,line,fontproperties=font,fontsize=10.8,color=ink)
                y-=.042
            if n:
                ax=fig.add_axes([.09,.137,.82,.28])
                ax.imshow(plt.imread(dest/(n+".png")));ax.axis("off")
                fig.text(.09,.114,cap,fontproperties=font,fontsize=9,color=ink)
            fig.text(.91,.052,f"{j} / {len(pages)}",ha="right",fontsize=9)
            pdf.savefig(fig);plt.close(fig)
