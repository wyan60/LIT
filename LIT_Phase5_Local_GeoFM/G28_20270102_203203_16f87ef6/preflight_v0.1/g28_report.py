"""Generate G28 report and static research Viewer from the selected measured receipt."""
import argparse,base64,csv,hashlib,json,os,shutil
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.colors import ListedColormap
import markdown
import numpy as np

arg=argparse.ArgumentParser()
arg.add_argument("--native",action="store_true");a=arg.parse_args()
s=Path(__file__).resolve().parent;run=s.parent;closed=run/"restricted"
source=run/("native_results" if a.native else "preliminary")
target=source/"safe" if a.native else s
if a.native:target.mkdir(mode=0o700)
os.umask(0o077)
qa=json.loads((s/"G28_PREPARED_MANIFEST.json").read_text())
p=json.loads((source/"COMPARISON_MANIFEST.json").read_text())
mps=json.loads((s/"MPS_PROBE.json").read_text())
def rows(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for filename,digest in p["csv_sha256"].items():assert sha(source/filename)==digest
for f in source.glob("*.csv"):shutil.copyfile(f,target/f.name)
shutil.copyfile(source/"COMPARISON_MANIFEST.json",target/"COMPARISON_MANIFEST.json")
summary=rows(source/"PCA_SUMMARY.csv");component=rows(source/"PCA_VARIANCE.csv")
values={q["scope"]:int(q["n"]) for q in rows(s/"SUPPORT_COUNTS.csv")}
ink="#193738";teal="#137c70";gold="#bf7042";blue="#5280ac"
paths={}
def export(fig,folder,name):
    for ext in ("png","svg"):fig.savefig(folder/(name+"."+ext),dpi=126,bbox_inches="tight")
    plt.close(fig)
    return folder/(name+".png")
def save(fig,name):paths[name]=export(fig,target,name)
def ratio(n,d):return 100*n/d
b=rows(s/"COARSE_SUPPORT.csv")
fig,axs=plt.subplots(1,2,figsize=(7.8,2.65),layout="constrained")
axs[0].barh(range(3),[values["NOMINAL_ROI"],p["centers"],p["heldout_safe_n"]],color=[blue,teal,gold])
axs[0].set(yticks=range(3),yticklabels=["Nominal ROI","Input eligible","Heldout-safe"],xlabel="10 m centers")
axs[0].invert_yaxis()
coarse=np.array([100*int(x["eligible"])/max(1,int(x["roi"])) for x in b]).reshape(4,4)
img=axs[1].imshow(coarse,cmap="YlGn",vmin=0,vmax=100)
for i,j in np.ndindex(4,4):axs[1].text(j,i,f"{coarse[i,j]:.0f}%",ha="center",va="center",fontsize=8)
axs[1].set(title="Coarse eligibility (4 × 4)",xticks=[],yticks=[])
fig.colorbar(img,ax=axs[1],shrink=.75)
save(fig,"FIG01_SUPPORT")
primaries=[x for x in p["current_sources"] if x!="VISIBLE_Q1"]
fig,axs=plt.subplots(1,2,figsize=(7.8,2.6),layout="constrained",sharey=True)
for ax,policy in zip(axs,("CENTER","ZSCORE")):
    for origin,col in zip(primaries,(teal,gold,blue)):
        r=[x for x in component if x["population"]=="DENSE_COMMON" and x["origin"]==origin and x["policy"]==policy]
        ax.plot([int(x["pc"]) for x in r],[100*float(x["cumulative"]) for x in r],"-o",label=origin,color=col,ms=3)
    ax.set(title=policy,xlabel="PC count",xticks=range(1,11),ylim=(0,105))
axs[0].set_ylabel("Cumulative variance (%)");axs[1].legend(frameon=False,fontsize=7,loc="lower right")
save(fig,"FIG02_VARIANCE")
fig,ax=plt.subplots(figsize=(7.8,2.4),layout="constrained")
sel={"Q1_TRAIN":values["Q1_TRAIN"],"Q1_HELDOUT":values["Q1_HELDOUT"],"Q1_PURGE":values["Q1_PURGE"]}
ax.bar(sel.keys(),sel.values(),color=[teal,blue,gold]);ax.set(ylabel="Input eligible centers",title="Partition tags (heldout geography and heldout-safe differ)")
ax.bar_label(ax.containers[0],padding=3)
ax.set_ylim(0,max(sel.values())*1.18)
save(fig,"FIG03_FOLD_TAGS")

mapfolder=closed/("native_maps" if a.native else "preliminary_maps")
with np.load(mapfolder/"PRIVATE_PCA_MAPS.npz",allow_pickle=False) as packed:
    shape=tuple(packed["shape"])
    fig,axes=plt.subplots(1,len(primaries),figsize=(8.4,3),layout="constrained",squeeze=False)
    for o,ax in zip(primaries,axes[0]):
        k="DENSE_COMMON_"+o+"_CENTER"
        uid=packed[k+"_uid"];rgb=packed[k+"_rgb"]
        grid=np.zeros((*shape,4),dtype=np.uint8)
        grid.reshape(-1,4)[uid,:3]=rgb
        grid.reshape(-1,4)[uid,3]=255
        ax.imshow(grid,interpolation="nearest")
        ax.set(title=o,xticks=[],yticks=[])
    export(fig,mapfolder,"PRIVATE_CENTERED_RGB")
    fig,axes=plt.subplots(len(primaries),3,figsize=(8.4,2.5*len(primaries)),layout="constrained",squeeze=False)
    for o,axs2 in zip(primaries,axes):
        k="DENSE_COMMON_"+o+"_CENTER";uid=packed[k+"_uid"];u=packed[k+"_pc"]
        for j,ax in enumerate(axs2):
            grid=np.full(shape,np.nan);grid.ravel()[uid]=u[:,j]
            ax.imshow(grid,vmin=-1,vmax=1,cmap="RdBu_r",interpolation="nearest")
            ax.set(title=f"{o} PC{j+1}",xticks=[],yticks=[])
    export(fig,mapfolder,"PRIVATE_CENTERED_PC1_TO_3")
    fig,axes=plt.subplots(1,2,figsize=(8.4,3.2),layout="constrained")
    layers=[np.select([packed["heldout_safe"],packed["eligible"],packed["roi"]],[3,2,1],default=0),
            np.select([packed["train_context"]&packed["eligible"],packed["heldout_safe"],packed["eligible"],packed["roi"]],
                      [4,3,2,1],default=0)]
    for ax,label,m in zip(axes,("Eligibility & heldout-safe","Training context overlap"),layers):
        ax.imshow(m,cmap=ListedColormap(["white","#d9e2dd","#8caccc","#149b73","#bc6c43"]),vmin=0,vmax=4)
        ax.set(title=label,xticks=[],yticks=[])
    export(fig,mapfolder,"PRIVATE_SUPPORT")

def embed(path,withsha=False):
    b=path.read_bytes()
    return '<img alt="'+path.stem+'" src="data:image/png;base64,'+base64.b64encode(b).decode()+'"'+(
        ' data-source-sha256="'+hashlib.sha256(b).hexdigest()+'"' if withsha else '')+'>'
private_photo_names=["PRIVATE_SUPPORT","PRIVATE_CENTERED_RGB","PRIVATE_CENTERED_PC1_TO_3"]
(mapfolder/"G28_VIEWER_PRIVATE.html").write_text('<!doctype html><html lang="ja"><meta charset="utf-8"><title>G28 閉域図版</title><style>body{margin:1rem auto;max-width:1100px;font:15px system-ui;color:#193738}img{display:block;max-width:100%;margin:1rem auto}</style><h1>G28 10m 閉域図版</h1><p>'+p["scope"]+'。透明は不支持・未測定。全域描画層には非独立領域が含まれる。</p>'+"".join(embed(mapfolder/(x+".png")) for x in private_photo_names))
isnative=p["native_comparison"]
go="MPS測定済み" if isnative else "通常Mac MPS待ち"
title=f"G28 Full-Domain Embedding Explorer · {go}"
nav={"module_id":"LIT-LOCAL-GEOFM-G28-PCA","schema_version":"1.0","compatibility":"G27-E summary-only read-only API; raw cell API absent",
     "datasets":p["current_sources"],"stage":"G28_COMPLETE_MEASURED" if isnative else "G28_INPUT_ELIGIBLE_ONLY",
     "candidate_count":values["NOMINAL_ROI"],"eligible_input_count":p["centers"],
     "n_inferred":p["centers"] if isnative else 0,"n_heldout_safe":p["heldout_safe_n"],"no_context_blind":"NOT_IN_SCOPE",
     "landscape_accuracy":"NOT_TESTED","formal_adoption":"HOLD"}
(target/"MODULE_CONTRACT.json").write_text(json.dumps(nav,indent=2,ensure_ascii=False)+"\n")
payload=json.dumps({"manifest":nav,"summary":summary,"components":component,"support":b},ensure_ascii=False).replace("<","\\u003c")
js="""const d=JSON.parse(document.getElementById('data').textContent);
const e=id=>document.getElementById(id);
const api={listDatasets:()=>d.manifest.datasets.slice(),
getWindowSummary:(dataset,window)=>d.summary.filter(x=>x.origin===dataset&&x.population===window),
getPCAVariance:(dataset,window,scale)=>d.components.filter(x=>x.origin===dataset&&x.population===window&&x.policy===scale),
getSpatialSummary:(dataset,window)=>({window,dataset,coarse:d.support}),
getEvidenceLinks:()=>[{id:'G28-0',validation:d.manifest.stage}],onDatasetChange:fn=>{const event=x=>fn({dataset_id:x.target.value});e('dataset').addEventListener('change',event);return()=>e('dataset').removeEventListener('change',event)},
onSelectionChange:()=>()=>{}};
globalThis.LITEmbeddingExplorer=Object.freeze(api);
for(const [key,items] of [['dataset',api.listDatasets()],['population',[...new Set(d.summary.map(x=>x.population))]],['scale',['CENTER','ZSCORE']]]){
 for(const x of items){const n=document.createElement('option');n.textContent=x;n.value=x;e(key).append(n)}
 e(key).addEventListener('change',draw)
}
function draw(){
 const rows=api.getPCAVariance(e('dataset').value,e('population').value,e('scale').value);
 const tbody=e('metrics');tbody.replaceChildren();
 for(const x of rows){const tr=document.createElement('tr');
 for(const s of [x.pc,Number(x.share*100).toFixed(2)+'%',Number(x.cumulative*100).toFixed(2)+'%']){
  const td=document.createElement('td');td.textContent=s;tr.append(td)}
 tbody.append(tr)}
}
draw();"""
hsh=base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
html_base="""<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>G28 研究Viewer</title>
<style>body{background:#eef5f0;color:#193738;margin:0;font:16px/1.7 system-ui}main{max-width:860px;margin:1.5rem auto;padding:2rem;background:#fff}img{display:block;width:100%;margin:1rem 0}h1,h2{color:#086459}label{margin-right:1rem}th,td{padding:.4rem .8rem;text-align:right;border-bottom:1px solid #cbded4}</style>"""
state=f"全域候補 {values['NOMINAL_ROI']:,} · 入力適格 {p['centers']:,} · 実推論 {nav['n_inferred']:,} · 保留安全支持 {p['heldout_safe_n']:,} · 分類精度 NOT_TESTED"
viewer=html_base+f"""<meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline';img-src data:;script-src 'sha256-{hsh}';connect-src 'none'">
<main><h1>{title}</h1><p>{state}</p><p>図の地理形状は4×4集計。元位置と点別出力はMac閉域。</p>{embed(paths["FIG01_SUPPORT"])}
<h2>寄与率を表示する</h2><label>データ<select id="dataset"></select></label><label>対象<select id="population"></select></label>
<label>前処理<select id="scale"></select></label><table><thead><tr><th>PC</th><th>寄与率</th><th>累積</th></tr></thead><tbody id="metrics"></tbody></table>
{embed(paths["FIG02_VARIANCE"])}{embed(paths["FIG03_FOLD_TAGS"])}<p>正式採用 HOLD。G27-E既存Viewerは非変更。</p></main>
<script type="application/json" id="data">{payload}</script><script>{js}</script></html>"""
(target/"G28_VIEWER_PUBLIC.html").write_text(viewer)
g=[x for x in summary if x["population"]=="DENSE_COMMON"]
s2c=next(x for x in g if x["origin"]=="S2_10B" and x["policy"]=="ZSCORE")
aec=next(x for x in g if x["origin"]=="AE_RAW64" and x["policy"]=="ZSCORE")
ps=[
 ("入力支持とG28-Aの実行状態",[
 f"Q1の342学習アンカーから得た凍結64Dを対象とした。G7の10m格子とC11のROIから候補{values['NOMINAL_ROI']:,}、実入力適格{p['centers']:,}（{ratio(p['centers'],values['NOMINAL_ROI']):.2f}%）、除外{values['EXCLUDED']:,}。113×113地形支持が主な制約だった。",
 f"Q1保留域の完全支持は{p['heldout_safe_n']:,}中心。訓練地理の近傍と重なる支持は{values['TRAIN_CONTEXT_NONINDEPENDENT']:,}中心。全域可視化候補の科学的独立性は仮定していない。入力枠が無効の地物を不存在とは扱わない。",
 "G16Dの96中心の入力をバイト一致で再現し、32重複セルを特定した。ネイティブ前には既存潜在値との比較、重複とバッチ128/256/512の許容差検査を実施する仕様を固定した。",
 (f"Mac MPSで{p['centers']:,}中心・2モードを測定。実forwardは{p['mps_forwards']}。学習更新0回。" if isnative else
 "Codex内のPyTorch importはXbyak Error 11。G28-AのMPSパリティ・全域推論は未実行。新規forward・学習更新は0回。通常Macターミナルの固定ランナーを用いる。")
 ],"FIG01_SUPPORT"),
 ("共通セルPCAの実測範囲",[
 f"C11 S2の10バンドと、登録済み2017 AE Raw64の原本を格子・SHAで照合した。同じ{p['centers']:,}入力適格候補セルで前処理別に再fit。軸標準化PC1〜3累積はS2 {float(s2c['pc3_cumulative_pct']):.2f}%、AE {float(aec['pc3_cumulative_pct']):.2f}%。",
 "旧C11の全域S2標準化PC1〜3累積96.0617%は履歴参照。今回の候補支持と範囲が異なる。AEは既存モデルの出力であり、教師や独立した景観の正解を与えない。",
 ("GeoFM 64Dも同じUID・同じ条件で再fitし、中心化と軸標準化、地理支持、近傍と距離帯の要約を保存した。" if isnative else
 "先行計算はS2とAEの二者。Local GeoFMを含む三者同一セルのPCA・地理構造の比較は MPS 待ち。候補共通セル数を実際のGeoFM推論数として扱わない。")
 ],"FIG02_VARIANCE"),
 ("利用・保存・科学的範囲",[
 "Viewerは研究用の読み取り専用スタンドアロン。配布版に元座標・個別64D・重みは含まない。正確な分布、欠測とQ1の支持タグはMac閉域。公表数値は粗い支持集計とPCA指標のみ。",
 "通常Macで固定ランナーを実行すると、パリティ通過後に同一Q1をバッチ128で処理する。チャンクと入力のSHAを照合し、完成時に同一セル三者の指標、閉域図、研究Viewerと報告を別版で生成する。",
 "独立参照は未取得。景観分類精度NOT_TESTED、正式採用HOLD。既存G12・G27-E・WorkbenchとG25延期を維持。実ブラウザ表示はGUI_NOT_VERIFIED。"
 ],"FIG03_FOLD_TAGS")]
md=f"# G28｜同一格子PCA比較と全域入力検収\n\nRun `{run.name}`　{go}\n"
for h,paras,im in ps:md+="\n## "+h+"\n\n"+"\n\n".join(paras)+f"\n\n![{h}]({im}.png)\n"
(target/"G28_REPORT_JA.md").write_text(md)
body=markdown.markdown(md)
for name,path in paths.items():
    body=body.replace(f'src="{name}.png"','src="data:image/png;base64,'+base64.b64encode(path.read_bytes()).decode()+f'" data-source-sha256="{sha(path)}"')
(target/"G28_REPORT_JA.html").write_text(html_base+"<main>"+body+"</main></html>")
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
with PdfPages(target/"G28_REPORT_JA.pdf",metadata={"Title":"G28 dense-supported research trial","Subject":run.name}) as pdf:
    for i,(h,paras,im) in enumerate(ps,1):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.952,"LIT Phase5  /  G28",fontsize=12,color=teal)
        fig.text(.09,.905,h,fontproperties=font,fontsize=22,color=ink)
        fig.text(.09,.871,run.name,fontsize=9)
        y=.825
        for para in paras:
            b="";w=0
            for ch in para:
                v=1 if ord(ch)<128 else 2
                if w+v>72:
                    fig.text(.09,y,b,fontproperties=font,fontsize=10.7,color=ink);y-=.024;b="";w=0
                b+=ch;w+=v
            fig.text(.09,y,b,fontproperties=font,fontsize=10.7,color=ink);y-=.041
        ax=fig.add_axes([.08,.13,.84,.29]);ax.imshow(plt.imread(paths[im]));ax.axis("off")
        fig.text(.91,.051,f"{i} / 3",ha="right",fontsize=9);pdf.savefig(fig);plt.close(fig)
report=dict(run_id=run.name,scope=p["scope"],viewer="STATIC_IMPLEMENTED",GUI="GUI_NOT_VERIFIED",
            G28_0="CPU_PREFLIGHT_PASS",G28_A="PASS_MPS_DENSE" if isnative else "WAITING_NATIVE_EXECUTION",
            G28_B="THREE_SOURCE_COMPLETE" if isnative else "S2_AE_PRELIMINARY_ONLY",G28_C="RESEARCH_PACKAGE",
            candidate_support_eligible=p["centers"],n_inferred=nav["n_inferred"],optimizer_updates=0,
            probe=mps,science="NOT_TESTED",formal_adoption="HOLD")
(target/"G28_RUN_MANIFEST.json").write_text(json.dumps(report,indent=2)+"\n")
