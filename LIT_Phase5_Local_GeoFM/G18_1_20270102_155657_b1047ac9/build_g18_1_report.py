"""Publish aggregate G18-1 checks without reading model or coordinate arrays."""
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

os.umask(0o077)
root=Path(sys.argv[1])
safe=root/"safe"


def read(p):
    return json.loads(p.read_text())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def out(name,text):
    (safe/name).write_text(text.rstrip()+"\n")


def csvout(name,records):
    with (safe/name).open("w",newline="") as file:
        writer=csv.DictWriter(file,fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


proof=read(safe/"G18_1_PROTOCOL_RECEIPT.json")
d=read(root/"restricted/preflight/G18_1_PREFLIGHT.json")
env=read(root/"qa/G18_1_EXECUTION_ENV.json")
run_id=proof["run_id"]
assert proof["source_code_sha256"]["executed_copy"]==sha((safe/"g18_1_site_preflight.py").read_bytes())
assert d["zero_training_updates"]==d["zero_model_inferences"]==d["zero_checkpoint_loads"]==d["zero_knowledge_core_matches"]==0
q=[d["folds"][f] for f in ("Q2","Q3")]
assert d["status"]=="SUPPORT_POSSIBLE_PREREG_REQUIRED" and not q[0]["source_valid_outside_G17_halo_complete_8x8"] and q[1]["source_valid_outside_G17_halo_complete_8x8"]>0
support=[]
stages=[("GEOGRAPHIC_Q1_REUSE_DESIGN_HALO56","geographic_support_upper_bound","geographic_support_outside_G17_halo"),
        ("TERRAIN56","terrain_support","terrain_support_outside_G17_halo"),
        ("TERRAIN56_S2_R4_CARDINAL_9","source_valid","source_valid_outside_G17_halo")]
stages[0]=("GEOGRAPHIC_FOLD_HALO56",stages[0][1],stages[0][2])
for fold,res in d["folds"].items():
    for stage,inside,sep in stages:
        support.append(dict(fold=fold,gate=stage,centers_before_prior_halo=int(res[inside+"_centers"]),
                            windows_8x8_before_prior_halo=int(res[inside+"_complete_8x8"]),
                            centers_outside_prior_halo=int(res[sep+"_centers"]),
                            windows_8x8_outside_prior_halo=int(res[sep+"_complete_8x8"])))
csvout("G18_1_CANDIDATE_SUPPORT.csv",support)
membership=[dict(fold=f,g17_in_training_side=r["g17_centers_in_this_fold_train"],
        g17_in_heldout=r["g17_centers_in_this_fold_heldout"],g17_in_purge=r["g17_centers_in_this_fold_purge"],
        g17_outside_valid_mask=r["g17_centers_outside_this_fold_valid_mask"],actual_optimizer_sample_membership="NOT_CHECKED",
        train_overlap_Q2_Q3=d["q2_q3_train_overlap_cells"],train_union_Q2_Q3=d["q2_q3_train_union_cells"])
        for f,r in d["folds"].items()]
csvout("G18_1_INDEPENDENCE_QA.csv",membership)
m=dict(run_id=run_id,status=d["status"],fold_status={"Q2":"HOLD_NO_COMPLETE_TERRAIN56_SUPPORT",
        "Q3":"SUPPORT_POSSIBLE_PREREG_REQUIRED"},start=d["start"],end=d["end"],seconds=d["seconds"],
        environment=env,execution_code_sha256=proof["source_code_sha256"]["executed_copy"],
        prior_g18_0_status=d["prior_g18_0_status"],old_preregistration_modified=False,
        source_gate=dict(crs_epsg=32654,grid_m=10,tile=[8,8],territories=["Q2","Q3"],excluded_prior_chebyshev_cells=56,
                         terrain_radius_cells=56,s2_radius_cells=4,cardinal_neighbor_offset_cells=9),
        support=support,training_membership=membership,selected_tiles=0,selected_centers=0,
        q3_minimum_eligible_center_chebyshev_distance_from_g17_m=q[1]["minimum_eligible_center_distance_from_g17_m"],
        objects_checked=False,native_contributors="PRIOR_NONBLOCKING_LINEAGE_LIMITATION",
        model_outputs_read=False,model_checkpoint_loaded=False,train_steps=0,inference_calls=0,
        knowledge_core_matches=0,next_gate="SEPARATE_PREREGISTRATION_BEFORE_MODEL_OUTPUT_OR_SITE_SELECTION",
        no_external_validation_claim=True,landscape_accuracy="NOT_TESTED",
        independent_reference="INDEPENDENT_REFERENCE_UNAVAILABLE",
        private_source_fingerprints="Owner-only preflight receipt. No coordinates or original selection SHA exported.")
out("G18_1_RUN_MANIFEST.json",json.dumps(m,ensure_ascii=False,indent=2))
csvout("G18_1_SOURCE_LINEAGE.csv",[
    dict(source="G16C private TILE_SELECTION.json",status="REUSED_PRIVATE_SHA_MATCH",
         evidence="Matched against frozen G18-0 source receipt; no coordinate/selection fingerprint exported"),
    dict(source="G7 terrain_folds.npz / G12 Q2 and Q3",status="REUSED_SELECTED_EMBEDDED_MASK_SHA_PASS",
         evidence="Selected array content matched G12 binding. Heldout checked against geography and terrain validity."),
    dict(source="C11/G7 Physical13 and 2017 spectral",status="REUSED_VALIDITY_ONLY",
         evidence="Pinned source records crossmatched with G12 and current sizes; equal registered derived affine; no native source re-audit"),
    dict(source="H27 and Fude object support",status="NOT_CHECKED",evidence="Separate preregistration gate"),
    dict(source="Q2/Q3 checkpoint, embeddings and Knowledge Core",status="NOT_ACCESSED",evidence="No model output consulted or produced")
])

ink="#183042";accent="#108174"; colors=["#64819c","#187e72"]
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
mpl.rcParams.update({"svg.fonttype":"path","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False})


def savefig(fig,name):
    for ext in ("png","svg"):
        fig.savefig(safe/(name+"."+ext),dpi=117,facecolor="white")
    plt.close(fig)


fig,axes=plt.subplots(1,2,figsize=(8.35,3.25),layout="constrained")
for ax,label,metric in zip(axes,["Centers outside the prior halo","Complete 8x8 windows outside the prior halo"],
                           ["centers_outside_prior_halo","windows_8x8_outside_prior_halo"]):
    for i,fold in enumerate(("Q2","Q3")):
        rows=[r for r in support if r["fold"]==fold]
        values=[r[metric] for r in rows]
        bars=ax.bar([0+(i-.5)*.28,1+(i-.5)*.28,2+(i-.5)*.28],values,width=.25,
                    label=fold,color=colors[i])
        ax.bar_label(bars,labels=[f"{v:,}" for v in values],fontsize=8,padding=3)
    ax.set_xticks(range(3),["Geography","Terrain 56","Terrain + S2"])
    ax.set_title(label,fontsize=10,color=ink)
    ax.set_ylim(0,10600)
    ax.set_axisbelow(True);ax.grid(axis="y",alpha=.24)
axes[0].legend(frameon=False,ncol=2,fontsize=9,loc="upper right")
savefig(fig,"G18_1_OUTSIDE_HALO_SUPPORT")

fig,axes=plt.subplots(1,2,figsize=(8.35,2.9),layout="constrained")
axes[0].barh(["Q2 training-side mask","Q3 training-side mask"],[96,96],color=colors)
axes[0].set_xlim(0,110)
axes[0].set_xlabel("G17 centers (n=96)")
axes[0].set_title("Geographic membership",fontsize=10)
axes[0].invert_yaxis()
for y in [0,1]: axes[0].text(97,y,"96",va="center",fontsize=8)
both=d["q2_q3_train_overlap_cells"]
union=d["q2_q3_train_union_cells"]
axes[1].barh(["Train mask union"],[both],color="#197b6f",label="Shared")
axes[1].barh(["Train mask union"],[union-both],left=[both],color="#a9c3c0",label="Unshared")
axes[1].text(both/2,0,f"{both:,}\nshared",ha="center",va="center",fontsize=9,color="white")
axes[1].set_xlabel("Grid centers")
axes[1].set_title("Q2/Q3 training footprint overlap",fontsize=10)
axes[1].set_xlim(0,union*1.045)
for ax in axes:ax.set_axisbelow(True);ax.grid(axis="x",alpha=.2)
savefig(fig,"G18_1_TRAINING_MASK_CONTEXT")

sections=[
("Q2・Q3の空間支持",[
"G18-0の陰性判定と旧事前登録を保持した。G17の96中心の外周からChebyshev距離56セル（560 m）を除外し、Q2・Q3の保留域を目的値や埋め込みに触れずに診断した。",
"地理境界だけの上限では、halo外にQ2で9,167中心・7,872窓、Q3で9,256中心・7,954窓。Q2は56セル地形有効窓を要求した時点で0中心・0窓になった。Q3は地形条件で6,078中心・4,904窓が残った。",
"Q3では派生S2の中心・四方9セル位置で4セル支持を追加しても件数は同じだった。適格中心からG17の最近接中心までの最小Chebyshev距離は1,620 m。窓は1セルずつ走査したため、4,904は独立した地点数ではない。",
"全体はSUPPORT_POSSIBLE_PREREG_REQUIRED。Q3でラスター支持の可能性を確認した範囲に限る。地物文脈、地点の採用、モデル入力、再現性評価は未実施。Q2は今回の厳しい連続地形条件でのみ候補なし。"],
"G18_1_OUTSIDE_HALO_SUPPORT"),
("独立性と次の事前登録",[
"G17の96中心は、Q2にもQ3にも全点が学習側の地理マスクに含まれた。実際に最適化に使われたサンプルとの照合は未実施。Q2とQ3の学習側マスクは68,278中心を共有し、和集合は149,452中心だった。",
"Q3を採用する場合、検証はQ1固定モデルの別地点転移ではなく、同じ学習方式で作った別foldモデルの再現性に位置づける。G17と評価地点の地理的分離は、学習域の独立性や独立した景観精度を保証しない。",
"次にQ3モデル、重ならない評価ブロック、H27と農地筆の支持、排除基準、距離・地形を揃える比較、seedと依存性の扱いを別途事前登録する。G17の農地筆ρ=.583は探索結果のまま、選点や閾値に用いなかった。",
"今回の学習・推論・重みロード・Knowledge Core照合はすべて0。G14の独立参照なしを維持し、景観精度はNOT_TESTED。元座標、旧選定の指紋、私的前処理結果はMac閉域に保存した。"],
"G18_1_TRAINING_MASK_CONTEXT")]
md=f"# LIT Phase5 G18-1 Q2/Q3空間支持の事前診断\n\n`{run_id}` / SUPPORT_POSSIBLE_PREREG_REQUIRED\n"
for title,paragraphs,name in sections:
    md+=f"\n## {title}\n\n"+"\n\n".join(paragraphs)+f"\n\n![{title}]({name}.png)\n"
out("G18_1_REPORT_JA.md",md)
out("G18_1_LIMITATIONS.md","""# 方法・限界・次のゲート

C11/G7派生資産の値や元画素は読まず、有効フラグと格子だけを使用した。G12 Q2/Q3の選択マスクを凍結指紋と照合し、G18-0が参照したG17選定指紋は閉域で同定した。Q1旧事前登録は変更していない。会話成果の候補診断コードから集計条件を変更せず、地形段階の別集計、依存性集計、入力指紋確認を加えた。

Q2の0は、中心点の有効性だけでなく地形56セル窓の全域に有効性を要求した診断結果。G12の既存学習や保留点の成否は再判定していない。Q3の4,904窓は重なり得る。採用可能な独立ブロック数、地物文脈、同じ実際の学習サンプル、入力13×36の適格性は未評価。

G18-1の結論はSUPPORT_POSSIBLE_PREREG_REQUIRED。事前登録ではQ3の固定チェックポイントと学習時正規化、地点・被験ブロック、地物支持、排除・比較規則、主要仮説、seed、QA、空間依存を明示する。学習域の重複を報告し、外部独立検証や景観精度とは解釈しない。
""")
out("README.md",f"""# Phase5 G18-1 候補支持の診断

Run `{run_id}`。Q3に候補支持あり、推論・採用地点なし。段階別実数と学習側の重複はCSVを参照。個別座標・旧選定の指紋を含む原記録はMac閉域。次の事前登録が必要。
""")

def lines(s,width=42):
    row="";n=0
    for t in re.findall(r"[A-Za-z0-9_./+–×~,%-]+|.",s):
        v=sum(1 if unicodedata.east_asian_width(c) in "WF" else .62 for c in t)
        if row and n+v>width:
            yield row.rstrip()
            row="";n=0
        if row or t.strip():
            row+=t;n+=v
    if row:yield row

with PdfPages(safe/"G18_1_REPORT_JA.pdf",metadata={"Title":"LIT Phase5 G18-1 Q2/Q3空間支持","Subject":run_id}) as pdf:
    for page,(title,paragraphs,name) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.09,.95,"LIT Phase5 / G18-1",fontproperties=font,color=accent,fontsize=12)
        fig.text(.09,.907,title,fontproperties=font,color=ink,fontsize=25)
        fig.text(.09,.877,run_id+"  /  2027-01-02",color="#456676",fontsize=9)
        y=.826
        for para in paragraphs:
            for line in lines(para):
                fig.text(.09,y,line,fontproperties=font,color=ink,fontsize=10.9)
                y-=.019
            y-=.018
        assert y>.348,(page,y)
        ax=fig.add_axes([.08,.098,.84,.273])
        ax.imshow(plt.imread(safe/(name+".png")))
        ax.set_axis_off()
        fig.text(.09,.051,"LIT Phase5 / Technical report",color=accent,fontsize=8.5)
        fig.text(.91,.051,f"{page} / {len(sections)}",ha="right",color=ink,fontsize=8.5)
        pdf.savefig(fig)
        plt.close(fig)

html=markdown.markdown(md)
imgs={}
for _,_,name in sections:
    b=(safe/(name+".png")).read_bytes()
    data=base64.b64encode(b).decode()
    assert sha(base64.b64decode(data,validate=True))==sha(b)
    html=html.replace(f'src="{name}.png"',f'src="data:image/png;base64,{data}"')
    imgs[name+".png"]=sha(b)
assert html.count('src="data:image/png;base64,')==2
out("G18_1_REPORT_JA.html","""<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT Phase5 G18-1</title>
<style>body{margin:0;background:#edf7f5;color:#183042;font:16px/1.85 system-ui,sans-serif}
main{max-width:825px;margin:auto;background:white;padding:2rem 5vw}h2{color:#108174}img{width:100%;height:auto}</style>
</head><body><main>"""+html+"</main></body></html>")
out("G18_1_VALIDATION_LOG.json",json.dumps(dict(core_diagnostic_status=d["status"],source_hashes_validated_in_private=True,
    only_two_fold_masks_examined=True,model_output_reads=0,pdf_pages=2,embedded_png_sha256=imgs,
    html_browser_display="NOT_VERIFIED"),indent=2))
files=sorted(f for f in safe.iterdir() if f.is_file() and f.name!="SHA256SUMS")
out("SHA256SUMS","\n".join(f"{sha(f.read_bytes())}  {f.name}" for f in files))
bundle=root/f"LIT-{run_id}-v0.1.zip"
with zipfile.ZipFile(bundle,"w",zipfile.ZIP_DEFLATED) as z:
    for f in files+[safe/"SHA256SUMS"]:z.write(f,f.name)
with zipfile.ZipFile(bundle) as z:
    assert z.testzip() is None
    assert all(z.read(n)==(safe/n).read_bytes() for n in z.namelist())
bundle.with_suffix(".zip.sha256").write_text(f"{sha(bundle.read_bytes())}  {bundle.name}\n")
print(f"G18-1 archive: {len(files)+1} public-safe members, {bundle.stat().st_size} bytes")
