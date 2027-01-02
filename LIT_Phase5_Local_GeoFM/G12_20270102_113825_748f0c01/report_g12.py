"""Create the source-safe G12 readiness report. No model predictions are fabricated."""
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

root=Path(sys.argv[1]).resolve();safe=root/"safe";tag=root.name
def read(n):
    return json.loads((safe/n).read_text())
def load_csv(n):
    with (safe/n).open() as f:
        return list(csv.DictReader(f))
def info(p):
    return dict(bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())
def write(n,obj):
    (safe/n).write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
lock=read("G12_PREREGISTRATION_RECEIPT.json")
eligible=load_csv("G12_FOLD_ELIGIBILITY.csv")
baselines=load_csv("G12_NO_LEARNING_BASELINES.csv")
q0=load_csv("G12_Q0_EXPLORATORY.csv")
preflight=read("G12_NATIVE_PREFLIGHT.json")
prep=read("G12_PREPARATION_RUNTIME.json")
controls=read("G12_REFERENCE_EVALUATION.json")
foldbind=read("G12_FOLD_BINDING.json")
folds=["Q1","Q2","Q3"]
assert len(eligible)==6 and len(baselines)==12 and len(q0)==9 and preflight["pass_assertions"]==25
assert all(foldbind["folds"][f]["status"]=="PASS_INPUT_READY" for f in folds)
assert read("G12_REPLICATION_STATUS.json")["completed_folds"]==[]
status={
"G12-A":{"status":"PASS","preregistration":lock},
"G12-B":{"status":"PASS","ready_folds":folds,"support_checks":sum(len(v["support_qa"]) for v in foldbind["folds"].values())},
"G12-C":{"status":"NOT_RUN","launch_state":"WAITING_FOR_NATIVE_TERMINAL_EXECUTION","check":"PASS_NO_TORCH","checked_assertions":preflight["pass_assertions"],"restricted_launcher_exit":78,
         "new_optimizer_updates":0,"native_training_wall_seconds":None,"checkpoints_created":0},
"G12-D":{"references":"PASS_MEASURED_NO_LEARNING","trained_scores_and_latent_analysis":"NOT_RUN","folds_with_trained_results":0,
        "replication_conclusion":"UNDETERMINED","scope":"Fixed replication only; Q0 separately exploratory."}}
write("G12_STAGE_STATUS.json",status)

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"svg.fonttype":"path","svg.hashsalt":tag})
teal="#176b63";warm="#ad5a2c";grey="#6b8495";blue="#25495b"
def save(fig,n):
    fig.tight_layout(pad=1.25)
    for ext in ("png","svg"):
        fig.savefig(safe/(n+"."+ext),dpi=124,facecolor="white")
    plt.close(fig)
er={(r["fold"],r["partition"]):r for r in eligible}
fig,ax=plt.subplots(figsize=(8.8,2.85))
pos=np.arange(3)
for j,(part,color,name) in enumerate([("train",teal,"Train"),("heldout",grey,"Held-out")]):
    vals=[int(er[f,part]["n"]) for f in folds]
    b=ax.bar(pos+(j-.5)*.34,vals,.32,color=color,label=name)
    ax.bar_label(b,padding=4,fmt="%d")
ax.set_ylim(0,410);ax.set_xticks(pos,folds)
ax.set_ylabel("Eligible anchor centers")
ax.set_title("New G12 input datasets | frozen-fold eligibility",loc="left",fontweight="bold")
ax.legend(frameon=False)
save(fig,"G12_ELIGIBILITY_FIGURE")

lookup={(r["fold"],r["baseline"]):r for r in baselines}
fig,axes=plt.subplots(1,2,figsize=(8.8,3.0))
for ax,key,scale,label in zip(axes,["raw_mse","scaled_mse"],[1000,1],["Raw MSE (x 1e-3)","Train-scaled MSE"]):
    for j,(ref,color,tag0) in enumerate([("train_mean",grey,"Train mean"),("geo_k8_natural",blue,"Terrain lookup"),("geo_k8_two_group",teal,"Terrain + shape lookup")]):
        ax.bar(pos+(j-1)*.24,[scale*float(lookup[f,ref][key]) for f in folds],.22,color=color,label=tag0)
    ax.set_xticks(pos,folds);ax.set_ylabel(label)
    ax.set_ylim(0,1.50 if key=="scaled_mse" else 1.2)
axes[0].set_title("G12 GEO references | no fitted parameters or Transformer training",loc="left",fontweight="bold")
axes[0].legend(frameon=False,fontsize=8,loc="upper right")
save(fig,"G12_REFERENCE_FIGURE")

fig,axes=plt.subplots(1,2,figsize=(8.8,2.9))
q=[x for x in q0 if x["context"]=="TARGET_HIDDEN_GEO_CONTEXT"]
for ax,key,refkey,scale,label in zip(axes,["raw_mse","scaled_mse"],["reference_mse","reference_scaled_mse"],[1000,1],["Raw MSE (x 1e-3)","Train-scaled MSE"]):
    b=ax.bar(["Natural","Simult.","Staged"],[scale*float(r[key]) for r in q],color=[grey,teal,warm],width=.62)
    ax.bar_label(b,fmt="%.3f",padding=4,fontsize=9)
    ax.axhline(scale*float(q[0][refkey]),color=blue,ls="--",label="Q0 train mean")
    ax.set_ylim(0,.85);ax.set_ylabel(label)
axes[0].legend(frameon=False,fontsize=8,loc="lower right")
axes[0].set_title("Exploratory G11-NEXT Q0 | archived results only",loc="left",fontweight="bold")
save(fig,"G12_Q0_REFERENCE_FIGURE")

title="LIT Phase5 G12 固定仕様の地域間再現性検証"
lead="事前登録・Q1〜Q3実入力・無学習基準 PASS / MPS学習・学習済み64D解析 NOT_RUN"
chapters=[
("G12-A/B 仕様固定と実入力",[
 "Q1〜Q3の入力準備前に、適格数・GEO主評価・成功条件・学習契約をGitHubの固定コミットに保存し、SHA-256を照合した。1 seed 42、3アーム×60更新、バッチ16、可視8・地理6・全遮断2、段階投入は30更新後に複合へ切り替える。",
 "訓練／保留の適格点はQ1 342／90、Q2 348／84、Q3 343／90。すべて事前閾値256／64を満たす。保留側でH27または筆が使える割合は84.4%、100%、100%。G12の対象データにQ0は含まれない。",
 "G7の分割指紋を継承し、32セル除外帯に地形56セル、S2 4セルの保守的支持拘束を加えた。S2近傍は9セル離し、10セル間隔で対象を選ぶ。H27/筆のポリゴン全体と30m文脈を同じ区画に保持し、訓練内だけで正規化した。",
 "支持検査33件と起動前の独立検査25件に合格。Q0指定と折の付け替えを拒否。G7の全資産再検収やC11/C12の元処理を再実行していない。56/4セルは支持包絡であり、センサーの寄与重みを復元したものではない。"
],"G12_ELIGIBILITY_FIGURE"),
("G12-D 無学習参照と判定方法",[
 "Q1〜Q3で無学習基準4種ずつを実測。訓練平均のGEO生MSEはQ1 0.0009846、Q2 0.0008899、Q3 0.0008057。標準化MSEは1.3285、1.1476、1.0012。",
 "地形と地物形状を用いる固定k=8参照のGEO生MSEはQ1 0.0008061、Q2 0.0007757、Q3 0.0007877。訓練平均からの差はfold間で異なる。これは係数学習を伴わない参照で、新しいTransformerの再現性ではない。",
 "事前の判定は、GEOの生MSEと訓練標準化MSEの両方が1%以上改善したfoldを数える。3foldすべて評価可能で2fold以上が達し、いずれの尺度でも5%超悪化したfoldがないことを条件とした。同じ地理情報を使うk=8との比較は別に集計する。",
 "通常Macで学習後、10バンドのMSE・MAE、最悪fold、自然対複合と段階対同時のpaired差を算出する。64Dの有効ランク・成分分散・近遠類似性・入力アブレーションは現時点でNOT_RUN。"
],"G12_REFERENCE_FIGURE"),
("G12-C 起動待ちと解釈の境界",[
 "G11-NEXTのQ0は保存済み180更新の探索結果として回読した。二群同時・二群段階のGEO生／標準化MSEは訓練平均を下回る。マスク配分がQ0診断後に選ばれたため、G12の判定にQ0は含めない。",
 "通常Mac MPS用ランナーは、Q1〜Q3のみを許可し、fold・入力SHA・正規化・初期値・標本順・マスク割付を照合する。制限付きCodexでは起動前ガードが終了コード78を返した。新規更新0／最大540、学習wall timeとチェックポイントは未取得。",
 "本評価は固定仕様のfold間再現性。Q1〜Q3が過去の手法検討に関与した可能性があり、外部の完全未見地域での検証とは区別する。1 seedと重なりのある訓練領域から、統計的有意性を主張しない。",
 "実学習後に、地理条件の誤差・地域差・有効ランクを読み、独立の景観境界・同質性・異質性は別に検証する。予測性能の改善だけで景観区分の成立を推定しない。"
],"G12_Q0_REFERENCE_FIGURE")]
refs=[("G12事前登録固定版",lock["remote"]),
 ("G12正式指示","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G12_FROZEN_PROTOCOL_Q1_Q3_AGENT_RUNBOOK_20270102.md"),
 ("G11-NEXT Q0探索記録","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G11_NEXT_NATIVE_MPS_180_UPDATE_SCIENCE_ACCEPTANCE_20270102.md")]
md=[f"# {title}",f"`{tag}`",lead]
for heading,paras,img in chapters:
    md.extend([f"## {heading}",*paras,f"![{img}]({img}.png)"])
md += ["## 固定プロトコル","事前登録SHA-256 `"+lock["sha256"]+"`。",
       "## 通常Macターミナルでの起動","入力・マスクを確認するだけなら末尾に `--check` を付ける。通常ターミナルで引数なしで起動すると、適格foldのみのMPS実験と集計を連続実行する。","\n".join(["```bash",'bash "$HOME/LIT/LIT_Phase5_G12_Runs/'+tag+'/safe/run_g12_native.sh"',"```"]),
       "## 参照","\n".join(f"- [{name}]({u})" for name,u in refs)]
markdown_text="\n\n".join(md)+"\n"
(safe/"G12_REPORT_JA.md").write_text(markdown_text)
body=markdown.markdown(markdown_text,extensions=["fenced_code","tables"])
for _,_,name in chapters:
    b=(safe/(name+".png")).read_bytes()
    body=body.replace(f'src="{name}.png"',f'src="data:image/png;base64,{base64.b64encode(b).decode()}" data-sha256="{sha256(b).hexdigest()}"')
html='<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>body{max-width:900px;margin:3rem auto;padding:0 1.2rem;font:17px/1.8 system-ui,sans-serif;color:#173140}h1,h2{line-height:1.25}h2{border-top:1px solid #b9ccca;padding-top:1rem}img{width:100%;height:auto}a{color:#145f58}pre{overflow:auto;background:#eff4f4;padding:1rem}</style><main>'+body+"</main></html>"
(safe/"G12_REPORT_JA.html").write_text(html)
images=re.findall(r'data:image/png;base64,([^"]+)" data-sha256="([^"]+)"',html)
assert len(images)==3 and all(sha256(base64.b64decode(raw)).hexdigest()==h==info(safe/(f+".png"))["sha256"]
                              for (raw,h),(_,_,f) in zip(images,chapters))
def wrap(s,width):
    out=[];line="";span=0
    for part in re.findall(r"[\x21-\x7e]+|\s+|.",s):
        w=sum(2 if unicodedata.east_asian_width(c) in ("W","F") else 1 for c in part)
        if line and span+w>width:
            out.append(line.strip());line="";span=0
        line+=part;span+=w
    return out+[line.strip()]
font=FontProperties(fname="/Library/Fonts/Arial Unicode.ttf")
plt.rcParams["pdf.fonttype"]=42
with PdfPages(safe/"G12_REPORT_JA.pdf",metadata={"Title":title,"Subject":tag}) as pdf:
    for i,(name,paras,fig_name) in enumerate(chapters,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.083,.927,"LIT Phase5  /  G12",fontsize=11,color=teal,weight="bold")
        fig.text(.083,.886,name,fontproperties=font,fontsize=21,color="#142d3a")
        fig.text(.083,.848,tag+" / "+lead,fontproperties=font,fontsize=8.65,color="#344d5f")
        y=.797
        for p in paras:
            for line in wrap(p,101):
                fig.text(.083,y,line,fontproperties=font,fontsize=10.15,color="#142d3a");y-=.022
            y-=.012
        assert y>.39
        ax=fig.add_axes([.06,.165,.88,.255]);ax.imshow(plt.imread(safe/(fig_name+".png")));ax.axis("off")
        fig.text(.083,.066,"G12 / 技術報告",fontproperties=font,fontsize=9,color=teal)
        fig.text(.88,.066,f"{i} / {len(chapters)}",fontsize=9,color="#344d5f")
        pdf.savefig(fig);plt.close(fig)

items=sorted(p for p in safe.iterdir() if p.is_file() and p.name not in {"SHA256SUMS","G12_RUN_MANIFEST.json"})
manifest=dict(run_id=tag,registration=lock,state=status,replication_classification="FROZEN_PROTOCOL_CROSS_FOLD_REPLICATION",
              timestamp=datetime.now().astimezone().isoformat(timespec="seconds"),preparation_seconds=prep["seconds"],
              nonlearning_reference_seconds=controls["seconds"],native_check_seconds=preflight["seconds"],native_training_seconds=None,
              new_optimizer_updates=0,prior_q0_optimizer_updates=180,
              commands=["lit/bin/python -B prepare_g12.py RUN","run_g12_native.sh --check","lit_p5_mps/bin/python -B score_g12.py RUN --controls",
                        "lit_p5_mps/bin/python -B score_g12.py RUN","python3 -B report_g12.py RUN"],
              reference_code="Pinned G10 prepare_g10.py and G11 evaluate_g11.py/model_g11.py under original local run directories.",
              html_inline_figures_sha256_pass=len(images),safe_artifacts={x.name:info(x) for x in items})
write("G12_RUN_MANIFEST.json",manifest);items.append(safe/"G12_RUN_MANIFEST.json")
sums=safe/"SHA256SUMS";sums.write_text("".join(info(f)["sha256"]+"  "+f.name+"\n" for f in items));items.append(sums)
archive=root/("LIT-"+tag+"-v0.1.zip")
with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for f in items:z.write(f,f.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist())==len(items)
    assert all(sha256(z.read(f.name)).hexdigest()==info(f)["sha256"] for f in items)
r=info(archive)
(root/(archive.name+".sha256")).write_text(r["sha256"]+"  "+archive.name+"\n")
print(json.dumps(dict(members=len(items),**r)))
