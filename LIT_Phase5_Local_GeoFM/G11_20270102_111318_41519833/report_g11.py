"""Produce source-safe G11 report, figures and verification data from the measured results."""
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

root=Path(sys.argv[1]).resolve()
safe=root/"safe";tag=root.name
VISIBLE="VISIBLE_NEIGHBOR"
GEO="TARGET_HIDDEN_GEO_CONTEXT"
BLIND="NO_CONTEXT_BLIND_CONTROL"
conds=[VISIBLE,GEO,BLIND]
arms=["natural","simultaneous","staged"]
labels=["Natural","Simultaneous","Staged"]
def read(n):
    return json.loads((safe/n).read_text())
def load_csv(n):
    with (safe/n).open() as f:
        return list(csv.DictReader(f))
def fileinfo(p):
    return dict(bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())
def write(n,x):
    (safe/n).write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+"\n")

metrics=load_csv("G11_THREE_CONTEXT_METRICS.csv")
fields=load_csv("G11_RAW_AND_SCALED_PER_BAND.csv")
weights=load_csv("G11_WEIGHTED_RANKING_DECOMPOSITION.csv")
loss=load_csv("G11_G10_REUSED_LOSS_CURVES.csv")
latent=read("G11_LATENT_DIAGNOSTICS.json")
tests=read("G11_CONTEXT_MASK_QA.json")
env=read("G11_RUNTIME_AND_ENV.json")
runner=read("G11_NEXT_RUNNER_CHECK.json")
assert len(metrics)==9 and len(fields)==90 and len(loss)==180 and tests["passed"]==38
assert all(x["optimizer_updates"]=="0" for x in metrics) and env["new_transformer_optimizer_updates"]==0
d={(m["arm"],m["condition"]):m for m in metrics}
w={x["band"]:x for x in weights if x["condition"]==VISIBLE}
b8=float(w["B8"]["train_std"]);b5=float(w["B5"]["train_std"])
delta=sum(float(v["raw_macro_contribution"]) for v in w.values())
scaled=sum(float(v["scaled_macro_contribution"]) for v in w.values())

# Descriptive influence of single anchors. IDs, locations and row-level errors never leave restricted/.
private=root/"restricted/q0_predictions_and_latents.npz"
influence={}
with np.load(private,allow_pickle=False) as z:
    y=z["targets"]
    for cond in conds:
        pred_a=z["staged_"+cond+"_prediction"];pred_b=z["simultaneous_"+cond+"_prediction"]
        diff=((pred_a-y)**2-(pred_b-y)**2).mean(1)
        loo=(diff.sum()-diff)/(len(diff)-1)
        influence[cond]={"staged_lower_error_centers":int((diff<0).sum()),"centers":len(diff),
                         "paired_mean_raw_mse_delta":float(diff.mean()),"paired_median_raw_delta":float(np.median(diff)),
                         "leave_one_center_out_range":[float(loo.min()),float(loo.max())],
                         "leave_one_center_out_sign_flips":int((np.sign(loo)!=np.sign(diff.mean())).sum())}
write("G11_PAIRED_INFLUENCE_SUMMARY.json",dict(results=influence,scope="Single-anchor sensitivity within Q0, no inference or spatial independence claim."))
summary={"G11-A":"PASS_EXISTING_180_UPDATES_READBACK_AND_10_BAND_DECOMPOSITION",
         "G11-B":"PASS_3_CHECKPOINTS_X_3_CONTEXTS_CPU_INFERENCE_38_QA",
         "G11-C":"NEXT_VERSION_AND_NONINTERACTIVE_MPS_RUNNER_READY_TRAINING_NOT_RUN",
         "G11-D":"SOURCE_SAFE_ARCHIVE_AND_REMOTE_RECEIPT",
         "existing_native_optimizer_updates":180,"new_optimizer_updates":0,"baseline_model_fit":0,
         "regional_generalization":"NOT_ESTABLISHED","independent_landscape_labels":"NOT_EVALUATED"}
write("G11_STAGE_STATUS.json",summary)

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"svg.fonttype":"path","svg.hashsalt":tag})
colors=["#61758c","#1b7367","#9f512b"]
def save(fig,n):
    fig.tight_layout(pad=1.25)
    for ext in ("png","svg"):
        fig.savefig(safe/(n+"."+ext),dpi=124,facecolor="white")
    plt.close(fig)

fig,axes=plt.subplots(1,2,figsize=(9.1,3.05))
x=np.arange(3);width=.23
for ax,key,unit,factor in zip(axes,["raw_mse","scaled_mse"],["Raw MSE (x 1e-3)","Band-scaled MSE"],[1000,1]):
    for i,arm in enumerate(arms):
        ax.bar(x+(i-1)*width,[float(d[arm,c][key])*factor for c in conds],width*.87,color=colors[i],label=labels[i])
    basekey="reference_mse" if key=="raw_mse" else "reference_scaled_mse"
    ax.scatter(x,[float(d["natural",c][basekey])*factor for c in conds],color="#152a39",s=49,marker="_",linewidth=2.5,label="Reference")
    ax.set_xticks(x,["Visible","Geo only","No context"])
    ax.set_ylabel(unit);ax.set_ylim(0,1.08)
axes[0].legend(frameon=False,ncols=2,fontsize=8,loc="upper left")
axes[0].set_title("Same 86 held-out centers | three input conditions",loc="left",fontweight="bold")
save(fig,"G11_THREE_CONTEXT_FIGURE")

fig,axes=plt.subplots(2,1,figsize=(9.1,3.45),sharex=True)
bands=list(w)
for ax,key,unit,factor in zip(axes,["raw_macro_contribution","scaled_macro_contribution"],
       ["Raw contribution (x 1e-6)","Scaled contribution (x 1e-3)"],[1e6,1e3]):
    vals=[float(w[b][key])*factor for b in bands]
    ax.bar(bands,vals,color=["#1b7367" if t<0 else "#9f512b" for t in vals],width=.72)
    ax.axhline(0,color="#172a3b",lw=.8)
    ax.set_ylabel(unit,fontsize=9)
axes[0].set_title("Visible | how each band changes staged minus simultaneous",loc="left",fontweight="bold")
axes[1].set_xlabel("Negative favors staged; contributions sum to the macro difference")
save(fig,"G11_BAND_WEIGHT_FIGURE")

fig,axes=plt.subplots(1,2,figsize=(9.1,3.0))
for ax,c,title in zip(axes,[VISIBLE,GEO],["Visible context","Geo context only"]):
    for j,group in enumerate(("within_150m","beyond_500m")):
        pos=np.arange(3)+(j-.5)*.28
        means=np.array([latent[a][c][group]["mean_cosine"] for a in arms])
        lower=[latent[a][c][group]["cosine_p10_p50_p90"][0] for a in arms]
        upper=[latent[a][c][group]["cosine_p10_p50_p90"][2] for a in arms]
        for i in range(3):
            ax.vlines(pos[i],lower[i],upper[i],color=("#1b7367","#ad6945")[j],alpha=.6,lw=2)
        ax.scatter(pos,means,color=("#1b7367","#ad6945")[j],s=27,label=("Within 150 m","Beyond 500 m")[j])
    ax.set_xticks(np.arange(3),["Natural","Simult.","Staged"]);ax.set_ylim(.6,1.02)
    ax.set_title(title,loc="left",fontweight="bold")
    ax.set_ylabel("64D cosine, mean and p10–p90")
axes[0].legend(frameon=False,fontsize=8,loc="lower left")
save(fig,"G11_LATENT_FIGURE")

fig,ax=plt.subplots(figsize=(9.1,2.7))
for arm,color,label in zip(arms,colors,labels):
    r=[v for v in loss if v["arm"]==arm]
    ax.plot([int(row["update"]) for row in r],[float(row["loss"]) for row in r],color=color,label=label,alpha=.9,lw=1.15)
ax.set_title("Archived G10 MPS loss curves | reused, no G11 training",loc="left",fontweight="bold")
ax.set_xlabel("G10 optimizer update");ax.set_ylabel("Training loss");ax.legend(frameon=False,ncols=3)
save(fig,"G11_REUSED_LOSS_FIGURE")

title="LIT Phase5 G11 保存済みモデルの再評価"
lead="G10 Q0の3モデルを使用 / 3条件のCPU推論 PASS / G11学習更新0"
g=lambda arm,mode,key:float(d[arm,mode][key])
sections=[
("3条件の比較",[
 "G10の通常Mac MPS実行は各60更新、計180回。チェックポイント3点のSHA、ローカルのPyTorch ZIP形式、重みとキー・形状を照合してCPUへ安全に読込。G11の推論はPyTorch 2.2.2の既設CPU環境で実行し、G10の可視・全遮断MSEを再現した。",
 f"Q0の同一86点・S2観測10バンド。可視近傍の生MSEは自然 {g('natural',VISIBLE,'raw_mse'):.7f}、同時 {g('simultaneous',VISIBLE,'raw_mse'):.7f}、段階 {g('staged',VISIBLE,'raw_mse'):.7f}。近傍平均より18.6〜23.6%改善した。",
 f"S2近傍遮断＋地形・地物維持では同時 {g('simultaneous',GEO,'raw_mse'):.7f}、段階 {g('staged',GEO,'raw_mse'):.7f}。生MSEは訓練平均より10.94%・11.94%低い。標準化MSEでは0.7320・0.6964で、訓練平均0.6945を下回らなかった。",
 "地形のみの遮断条件は訓練平均より悪化。全入力遮断の3モデルはいずれも訓練平均より悪化し、標本ごとの予測・埋込みは実質一定。この条件は地理情報を持たない対照として扱う。",
 "地理条件では地形と地物から訓練側の近い8点を引く無調整の参照も試した。二群の両モデルはこの参照を生MSE・標準化MSEで下回った。回帰係数のフィットや追加学習は0件。"
],"G11_THREE_CONTEXT_FIGURE"),
("バンド別の誤差と重み",[
 "各バンドの生MSE・MAEと、G10の訓練標準偏差で割った標準化MSEを出力した。可視条件で近傍平均を上回ったバンドは自然・同時・段階とも9/10。地理条件で訓練平均を上回ったのは自然2、同時5、段階6バンド。",
 f"可視条件の段階−同時の差は生MSEで {delta:.4g}、標準化MSEで +{scaled:.6f}。同じ86点・同じ10ターゲットを使ったまま順位が逆転する。",
 f"B8は段階の生MSEを5.04e-5低下させ、B5は2.14e-5悪化させた。訓練標準偏差はB8 {b8:.5f}、B5 {b5:.5f}。同じ生誤差ならB5の標準化重みはB8の{(b8/b5)**2:.2f}倍。標準化平均への寄与はB8 −0.00227、B5 +0.00553。",
 f"可視条件で誤差が小さい側が段階だった保留点は{influence[VISIBLE]['staged_lower_error_centers']}/86。1点ずつ外すと生MSE差の符号が変わる場合は{influence[VISIBLE]['leave_one_center_out_sign_flips']}/86。点は空間的に独立とは限らず、優劣を確定しない。"
],"G11_BAND_WEIGHT_FIGURE"),
("64D特徴の地理的診断",[
 "可視条件で150m以内と500m超のペア平均コサインは、自然0.974/0.945、同時0.957/0.917、段階0.950/0.900。既存G10メトリクスの集計と一致した。",
 "S2近傍遮断後も近距離側の平均コサインが高かった。地理条件の段階では0.917/0.871。ペアは近距離285、遠距離1,885。同じ保留点を共有するため、独立な標本数として扱えない。",
 "地理条件でのコサイン類似度とS2バンド距離の順位相関は約−0.15〜−0.10。有効ランクは地理条件で約1.42〜2.43。64次元全体が独立した地理情報を表現した証拠は得られていない。",
 "全入力遮断は埋込みの個体差が数値丸め未満で、有効ランクは0と記録。独立した景観ラベル、境界真値、別地域での一般化は未検証。原座標と保留点別の予測・特徴はMac閉域に限定した。"
],"G11_LATENT_FIGURE"),
("次期契約と検収",[
 "地理条件は、未知地域でも地形・建物・筆形状を取得できるという前提に立つ。G10ではS2だけを遮断する条件をほぼ学習しておらず、今回の負の標準化結果だけで転移不能とは判断しない。時点の異なる地形・建物・筆を利用している。",
 "別版G11-NEXTは可視8・地理のみ6・全遮断2を各16標本バッチに入れる案。三アームで同じサンプラー、マスク割付、初期値と各60更新を固定し、まずQ0で検証する。独立地域と実用差を定めてから評価範囲を拡大する。",
 "次期MPSランナーは通常Mac向け。閉域入力照合とマスクの非学習チェックのみ実行。今回のTransformer最適化更新は0。保存済み180更新は学習曲線の回読に限り再利用した。",
 "マスク、SHA、既存MPS指標との一致など38件の確認に合格。CPU互換性とJSON出力を修正して推論を完了し、既存G10の重み・入力・ログは読取専用で維持。"
],"G11_REUSED_LOSS_FIGURE")
]
prefix="https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/"
refs=[("G11正式指示",prefix+"G11_POSTHOC_CHECKPOINT_EVALUATION_AGENT_RUNBOOK_20270102.md"),
("G10初回科学解釈",prefix+"G10_NATIVE_MPS_Q0_SCIENCE_INTERPRETATION_20270102.md"),
("G10固定版コード・入力記録","https://github.com/wyan60/LIT/tree/7ede72b146e17b0959120f7027bbef7df4289aa1/LIT_Phase5_Local_GeoFM/G10_20270102_095657_2c1bd9eb")]
md=[f"# {title}",f"`{tag}`",lead]
for h,pars,f in sections:
    md.extend([f"## {h}",*pars,f"![{f}]({f}.png)"])
md.extend(["## 全条件の集計","| モデル | 条件 | 生MSE | 生MAE | 標準化MSE |","|---|---|---:|---:|---:|",
    *(f"| {r['arm']} | {r['condition']} | {float(r['raw_mse']):.8f} | {float(r['raw_mae']):.6f} | {float(r['scaled_mse']):.6f} |" for r in metrics),
    "## 参照","\n".join(f"- [{t}]({u})" for t,u in refs)])
md="\n\n".join(md).replace("|\n\n|","|\n|")+"\n"
(safe/"G11_REPORT_JA.md").write_text(md)
body=markdown.markdown(md,extensions=["tables"])
for _,_,name in sections:
    png=(safe/(name+".png")).read_bytes()
    body=body.replace(f'src="{name}.png"',f'src="data:image/png;base64,{base64.b64encode(png).decode()}" data-sha256="{sha256(png).hexdigest()}"')
html='<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>body{max-width:920px;margin:3rem auto;padding:0 1.25rem;font:17px/1.75 system-ui,sans-serif;color:#173140}h1,h2{line-height:1.25}h2{border-top:1px solid #b9ccca;padding-top:1rem}img{width:100%;height:auto}a{color:#145f58}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #b9ccca;padding:.4em;text-align:left}</style><main>'+body+'</main></html>'
(safe/"G11_REPORT_JA.html").write_text(html)
images=re.findall(r'data:image/png;base64,([^"]+)" data-sha256="([^"]+)"',html)
assert len(images)==4 and all(sha256(base64.b64decode(b)).hexdigest()==h==fileinfo(safe/(f+".png"))["sha256"]
                              for (b,h),(_,_,f) in zip(images,sections))

def wrap(s,width):
    lines=[]; line=""; span=0
    for part in re.findall(r"[\x21-\x7e]+|\s+|.",s):
        v=sum(2 if unicodedata.east_asian_width(c) in ("W","F") else 1 for c in part)
        if line and span+v>width:
            lines.append(line.strip());line="";span=0
        line+=part;span+=v
    return lines+[line.strip()]
font=FontProperties(fname="/Library/Fonts/Arial Unicode.ttf")
plt.rcParams["pdf.fonttype"]=42
with PdfPages(safe/"G11_REPORT_JA.pdf",metadata={"Title":title,"Subject":tag}) as pdf:
    for i,(heading,paragraphs,figure) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.083,.927,"LIT Phase5  /  G11",fontsize=11,color="#1b7367",weight="bold")
        fig.text(.083,.886,heading,fontproperties=font,fontsize=21,color="#142d3a")
        fig.text(.083,.848,tag+" / "+lead,fontproperties=font,fontsize=8.8,color="#344d5f")
        y=.796
        for t in paragraphs:
            for row in wrap(t,102):
                fig.text(.083,y,row,fontproperties=font,fontsize=10.1,color="#142d3a")
                y-=.022
            y-=.012
        assert y>.39
        ax=fig.add_axes([.06,.16,.88,.27]);ax.imshow(plt.imread(safe/(figure+".png")));ax.axis("off")
        fig.text(.083,.066,"G11 / 技術報告",fontproperties=font,fontsize=9,color="#1b7367")
        fig.text(.88,.066,f"{i} / {len(sections)}",fontsize=9,color="#344d5f")
        pdf.savefig(fig);plt.close(fig)

members=sorted(p for p in safe.iterdir() if p.is_file() and p.name not in {"SHA256SUMS","G11_RUN_MANIFEST.json"})
manifest=dict(run_id=tag,packaged_jst=datetime.now().astimezone().isoformat(timespec="seconds"),stages=summary,
              evaluation_seconds=env["seconds"],start=env["start"],end=env["end"],checkpoint_source="G10 native_20270102_110202_c43c686d",
              python=env["python"],architecture=env["process_arch"],torch=env["torch"],
              runtime_compatibility={"failed_attempts_before_receipt":2,"failure_types":["Torch 2.2 lacks mha fastpath switch","NumPy Boolean JSON serialization"],"new_updates_in_all_attempts":0,
                                     "native_next_check":"PASS no Torch required; SciPy dependency removed from shared evaluator"},
              commands=["Anaconda/bin/python3 -B evaluate_g11.py G11_RUN G10_RUN","bash run_g11_next_native.sh --check",
                        "python3 -B report_g11.py G11_RUN","pdftoppm PDF","SHA checks and archive readback"],
              restricted_prediction_receipt=env["private_prediction_receipt"],figures_embedded_byte_match=len(images),
              safe_artifacts={x.name:fileinfo(x) for x in members})
write("G11_RUN_MANIFEST.json",manifest);members.append(safe/"G11_RUN_MANIFEST.json")
sums=safe/"SHA256SUMS";sums.write_text("".join(fileinfo(p)["sha256"]+"  "+p.name+"\n" for p in members));members.append(sums)
bundle=root/("LIT-"+tag+"-v0.1.zip")
with zipfile.ZipFile(bundle,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in members:z.write(p,p.name)
with zipfile.ZipFile(bundle) as z:
    assert z.testzip() is None and len(z.namelist())==len(members)
    assert all(sha256(z.read(p.name)).hexdigest()==fileinfo(p)["sha256"] for p in members)
info=fileinfo(bundle)
(root/(bundle.name+".sha256")).write_text(info["sha256"]+"  "+bundle.name+"\n")
print(json.dumps(dict(members=len(members),**info)))
