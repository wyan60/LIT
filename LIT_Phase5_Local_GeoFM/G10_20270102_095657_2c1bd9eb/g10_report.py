"""Assemble G10 source-safe preparation report; never read text or model artifacts."""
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

root=Path(sys.argv[1]).resolve()
safe=root/"safe"
tag=root.name
auth="P5-G10-DIRECTOR-RESEARCH-GO-20270102"
def load(n):
    return json.loads((safe/n).read_text())
def write(n,obj):
    (safe/n).write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
def csv_read(p):
    with p.open() as f:
        return list(csv.DictReader(f))
def csv_out(n,rows):
    with (safe/n).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader(); w.writerows(rows)
def info(p):
    return dict(bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())

prep=load("G10_INPUT_PREPARATION.json")
qa=load("G10_READINESS_QA.json")
folds=csv_read(safe/"G10_FOLD_COVERAGE.csv")
baselines=csv_read(safe/"G10_NO_LEARNING_BASELINES.csv")
source=csv_read(root/"qa/G8_INHERITED_SOURCE_MATRIX.csv")
guard=load("G10_FOLD_SELECTION.json")
ev=load("G10_EVIDENCE_INDEX.json")
assert len(source)==9 and prep["fit_counts"]["train"]["eligible_centers"]==345
assert prep["fit_counts"]["heldout"]["eligible_centers"]==86 and qa["native_runner_blocked_exit"]==78
assert guard["chosen"]=="Q0" and all(x["heldout_text_anchors"]=="0" for x in folds)
limits={
"N-01":("PREPARED_CONTEXT","G7 Physical13 b1–b13, context only; original TIFF band13 ratio is documented, ENV full semantic order open; DEM epoch unknown, derive 56-cell support envelope."),
"N-02":("PREPARED_CONTEXT_AND_SELF_SUPERVISED_TARGET","S2 raw-observation bands only. Mask center; 4 disjoint neighbor offsets and 4-cell footprint margin; compare on native-support-separated target grid."),
"N-03":("OPTIONAL_SENSITIVITY_NOT_RUN","100m relative summer/winter; separate native support; excluded from primary pilot."),
"O-01":("PREPARED_H27_SHAPE_ONLY","One building group. PLATEAU matched-coverage/roof-edge and attribute sensitivity is designed, not loaded in this run. 13,313 prior pairs provisional."),
"O-02":("PREPARED_SHAPE_ONLY","G7 Fude geometry area/context links. No labels or Morphology24."),
"T-01":("HOLD_SPATIAL_ELIGIBILITY","Exact historic TXT SHA matched. Restricted 100m aggregation with at least 3 contributor groups; no eligible holdout anchor in any tested fold."),
"T-02":("EXCLUDED_FOR_PILOT","1661 XLS overlaps TXT candidate; no silent reconciliation or duplicative use."),
"T-03":("HOLD_UNKNOWN_GEOGRAPHIC_SUPPORT","Lexical denominator and support not established; no vocabulary learnt from this register."),
"T-04":("HOLD_NO_BOUND_ROUTE_OR_REGION_SUPPORT","2 events and 12 assertions carried as prior records; no hard join or reconstruction of footprints.")
}
csv_out("G10_SOURCE_LICENSE_AND_PROVENANCE.csv",[
 {"source_id":s["source_id"],"source":s["source"],"scope_and_epoch":s["support_and_epoch"],
  "g10_internal_authorization":auth,"status":limits[s["source_id"]][0],"g10_method_limits":limits[s["source_id"]][1],
  "third_party_evidence_scope":s["verified_scope_and_limits"],"research_release":"HOLD_RESTRICTED_SOURCE_AND_WEIGHTS",
  "evidence":s["evidence_urls"]} for s in source])
state={"G10-A":{"status":"WAITING_FOR_NATIVE_TERMINAL_EXECUTION","launcher_validation":"PASS_SYNTAX_PRIVATE_INPUT_READBACK"},
       "G10-1":{"input_preparation":"PASS_REAL_INPUT","baselines":"PASS_EXECUTED","training":"NOT_RUN"},
       "G10-2":{"input_preparation":"PASS_H27_AND_FUDE_SHAPE","training":"NOT_RUN","plateau_sensitivity":"NOT_RUN"},
       "G10-3":{"input_preparation":"PASS_RESTRICTED_TRANSFORM_AND_FOLD_SCREEN","status":"HOLD_NO_ELIGIBLE_HELDOUT_TEXT","training":"NOT_RUN"},
       "G10-4":{"two_group_comparison":"NOT_RUN_WAITING_FOR_NATIVE_TERMINAL","three_group_comparison":"NOT_RUN_TEXT_COVERAGE_HOLD"},
       "real_optimizer_updates":0,"synthetic_optimizer_updates":0,"scientific_model_validation":"NOT_RUN","checkpoints_created":0}
write("G10_STAGE_STATUS.json",state)
config={"purpose":auth,"seed":42,"pilot_fold":"Q0","base_purge_cells":32,"terrain_support_radius_cells":56,
        "spectral_support_radius_cells":4,"target_anchor_stride_cells":10,"model":"fresh 64D 2 layers 4 heads",
        "native_device":"MPS only with lit_p5_mps; separately labelled CPU control allowed if native MPS runtime fails",
        "natural_channels":23,"target":"center S2 L1C TOA 10 observations; terrain used as context; no ancillary target replaced",
        "arms":["G10_1_NATURAL","G10_2_SIMULTANEOUS_TWO_GROUPS","G10_4_STAGED_TWO_GROUPS"],
        "text_stage":"No text slots activated in this real snapshot. Three-group path only if eligible text on both partition sides (minimum four anchors per side).",
        "optimizer":{"adamw_learning_rate":0.001,"steps_per_mps_arm":60,"batch":16,"cpu_control_updates":30},
        "paired_parity":"Same input digest, model init SHA, slot layout, support split fingerprint, per-step sample/mask pattern, targets and same update count. Stage variant activates composite for steps 31–60 only.",
        "metric_masks":"Visible targets have separate S2 contributor envelopes from visible observations; strict blind masks all local tokens for both arms.",
        "optional_sensitivities":"LST kept separate at 100m. PLATEAU shape and height/floors/usage can be studied later only over matched partial coverage with the same folds, one building group, missingness masks and controlled ablations.",
        "release":"Source-safe execution summary and code only; raw text, locations and checkpoints remain private."}
write("G10_RUN_CONFIG.json",config)

teal="#176e64";amber="#ad532e";blue="#687f96"
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"svg.fonttype":"path","svg.hashsalt":tag})
def save(fig,n):
    fig.tight_layout(pad=1.2)
    for ext in ("png","svg"):
        fig.savefig(safe/(n+"."+ext),dpi=135,facecolor="white")
    plt.close(fig)
fig,ax=plt.subplots(figsize=(8.45,2.72))
labels=["Eligible anchors","H27 context","Parcel context"]
tr=[345,prep["object_counts"][0]["samples_with_context"],prep["object_counts"][2]["samples_with_context"]]
he=[86,prep["object_counts"][1]["samples_with_context"],prep["object_counts"][3]["samples_with_context"]]
ix=range(3)
for off,data,color,name in [(-.17,tr,teal,"Training"),(.17,he,blue,"Held-out")]:
    bars=ax.barh([y+off for y in ix],data,height=.31,color=color,label=name);ax.bar_label(bars,fmt="%g",padding=4)
ax.set_yticks(list(ix),labels);ax.invert_yaxis();ax.set_xlim(0,420);ax.legend(loc="lower right",frameon=False)
ax.set_title("G10 real-input preparation | Q0",loc="left",fontweight="bold");ax.set_xlabel("Anchors")
save(fig,"G10_REAL_INPUT_FIGURE")
fig,ax=plt.subplots(figsize=(8.45,2.72))
xs=[r["fold"] for r in folds]
bar=ax.bar(xs,[int(r["train_text_anchors"]) for r in folds],color=teal,label="Training side")
ax.bar_label(bar,padding=4);ax.plot(xs,[int(r["heldout_text_anchors"]) for r in folds],marker="o",color=amber,label="Held-out side")
ax.set_ylim(-1,38);ax.legend(frameon=False,loc="upper left");ax.set_ylabel("Eligible aggregate text anchors")
ax.set_title("Historic TXT support screen | no held-out text anchors",loc="left",fontweight="bold")
save(fig,"G10_TEXT_SUPPORT_FIGURE")
fig,ax=plt.subplots(figsize=(8.45,2.72))
b=ax.barh([0,1],[float(r["mse"]) for r in baselines],color=[teal,blue],height=.5)
ax.bar_label(b,padding=5,fmt="%.7f");ax.set_xlim(0,.00084);ax.set_yticks([0,1],["Visible: neighbor mean","Strict blind: training mean"]);ax.invert_yaxis()
ax.set_title("Measured real S2 baselines | 86 held-out anchors, 10 bands",loc="left",fontweight="bold")
ax.set_xlabel("Raw reflectance MSE; separate information regimes, no trained model")
save(fig,"G10_BASELINE_FIGURE")

title="LIT Phase5 G10 実行・学習準備報告"
lead="実入力準備・無学習基準 実行済み / Transformer学習 NOT_RUN"
sections=[
("実行条件と実入力",[
 "包括許可を適用し、G9-Bの研究責任者承認待ちは引き継がない。第三者権利と閉域管理を維持。G9-Aの通常Mac MPS検収を継承し、制限付きCodexからの学習起動は行っていない。",
 "G7派生資産を読取専用で再利用。Q0の32セル除外帯に加え、地形56セル、S2 4セルの支持包絡を区画内に拘束した。G7の分割指紋と一致。地形13とS2観測10は入力、予測対象は中心のS2観測10。地形の元観測時点とENV版の全バンド意味対応は未確定。",
 "10セル間隔で訓練345点、保留86点を固定。G10の実支持検査11件とランナー等の検査12件は合格。H27建物と農地筆の形状・面積配分・30m文脈を追加。PLATEAU属性・100m LSTは別感度枠で未実行。",
 "閉域の実入力一式はMacのアクセス制限付き領域に格納。公開向けZIP・Driveには原本、学習テンソル、座標、学生識別子、重みを含めていない。"
],"G10_REAL_INPUT_FIGURE"),
("G10-3 文字資料の実処理",[
 "既存歴史TXTの原本SHAが一致し、1,748件をMac内で処理。元の調査日が不明なため付与日を観測日とみなさない。XLSとの87件差は補完せず、原本文や識別子を出力しなかった。",
 "100mの支持単位で最低3寄与者をまとめ、同一寄与者・同一正規化文のfold越境を排除。文字長等と学習済み語彙を持たない文字n-gramの2表現を閉域で構築し、集計値だけを保存した。",
 "支持条件を満たす文字アンカーはQ0〜Q3の訓練側に22、20、31、19点、保留側は全て0点。モデル性能でfoldを選んでいない。文字を欠損スロットで代用して三群比較を実行することは保留。",
 "Y06は地域・経路の支持を拘束できる実体が未確認。語彙の分母・支持も未確定。現状のランナーは自然と複合の二群比較に縮約する。文字モデルの実行はNOT_RUN。"
],"G10_TEXT_SUPPORT_FIGURE"),
("基準値と通常Macランナー",[
 "実S2の86保留点で可視近傍平均の反射率MSE 0.0006107、MAE 0.0183134。完全盲検の訓練平均はMSE 0.0006298、MAE 0.0186483。二つの値は利用できる情報が異なる課題の基準。",
 "通常Mac用の非対話ランナーは、自然のみ、複合の同時投入、自然から複合への段階投入を同一Q0・seed・初期値・標本列・各60更新で実行する。可視窓と完全盲検を分離し、64D表現の近距離・遠距離診断も保存する。",
 "ランナーの制限環境ガードを確認。現在の状態はWAITING_FOR_NATIVE_TERMINAL_EXECUTION。G10の最適化更新は0回。学習曲線、モデル比較、MPSメモリ、チェックポイントは未取得。",
 "G10-1/2/4の学習は通常Macターミナルでrunnerを起動して収録する。G10-3を含む三群比較は、保留側に文書・寄与者の支持が残る分割設計が整うまでHOLD。"
],"G10_BASELINE_FIGURE")]
base="https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/"
refs=[("G10正式指示",base+"G10_REAL_LOCAL_GEOFM_AGENT_RUNBOOK_20270102.md"),("包括実験許可",base+"G10_DIRECTOR_RESEARCH_EXPERIMENT_BLANKET_AUTHORIZATION_20270102.md"),
      ("C11/C12既存検証",base+"P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md"),("歴史資料の既存来歴",base+"P5-03_G1_T1T2_REAL_SOURCE_AND_GEO_AUDIT_20270101.md")]
runpath=root/"safe/run_g10_native.sh"
md=[f"# {title}",f"`{tag}`",lead]
for name,txt,fig in sections:
    md.extend([f"## {name}",*txt,f"![{fig}]({fig}.png)"])
md.extend(["## 通常Macターミナルでの起動","実データとSHA付き入力は既存Macランフォルダにある。通常ターミナルでローカルのランナーを一度実行する。別の環境でGitHubから取得した公開ZIPに原本は含まれない。","\n".join(["```bash",'bash "$HOME/LIT/LIT_Phase5_G10_Runs/'+tag+'/safe/run_g10_native.sh"',"```"]),
           "起動ログは端末に出力し、学習ログ・比較・SHAとモデルは権限700の restricted/native_* に格納する。事前検証は --check。制限コンテキストでは起動前に終了する。",
           "## 参照","\n".join(f"- [{name}]({u})" for name,u in refs)])
md="\n\n".join(md)+"\n"
(safe/"G10_REPORT_JA.md").write_text(md)
html=markdown.markdown(md,extensions=["fenced_code","tables"])
for _,_,f in sections:
    raw=(safe/(f+".png")).read_bytes()
    html=html.replace(f'src="{f}.png"',f'src="data:image/png;base64,{base64.b64encode(raw).decode()}" data-sha256="{sha256(raw).hexdigest()}"')
html='<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>body{max-width:880px;margin:3rem auto;padding:0 1.25rem;font:17px/1.8 system-ui,sans-serif;color:#173140}h1,h2{line-height:1.25}h2{border-top:1px solid #b9ccca;padding-top:1rem}img{width:100%;height:auto}a{color:#145f58}pre{overflow:auto;background:#eff4f4;padding:1rem}</style><main>'+html+"</main></html>"
(safe/"G10_REPORT_JA.html").write_text(html)
images=re.findall(r'data:image/png;base64,([^"]+)" data-sha256="([^"]+)"',html)
assert len(images)==3 and all(sha256(base64.b64decode(b)).hexdigest()==h==info(safe/(f+".png"))["sha256"]
                              for (b,h),(_,_,f) in zip(images,sections))

def wrap(s,width):
    lines=[];line="";span=0
    for part in re.findall(r"[\x21-\x7e]+|\s+|.",s):
        w=sum(2 if unicodedata.east_asian_width(c) in ("W","F") else 1 for c in part)
        if line and span+w>width:
            lines.append(line.strip());line="";span=0
        line+=part;span+=w
    return lines+[line.strip()]
font=FontProperties(fname="/Library/Fonts/Arial Unicode.ttf")
plt.rcParams["pdf.fonttype"]=42
with PdfPages(safe/"G10_REPORT_JA.pdf",metadata={"Title":title,"Subject":tag}) as pdf:
    for i,(heading,lines,figure) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.083,.927,"LIT Phase5  /  G10",fontsize=11,color=teal,weight="bold")
        fig.text(.083,.886,heading,fontproperties=font,fontsize=21,color="#142d3a")
        fig.text(.083,.848,tag+" / "+lead,fontproperties=font,fontsize=8.8,color="#344d5f")
        y=.798
        for p in lines:
            for line in wrap(p,100):
                fig.text(.083,y,line,fontproperties=font,fontsize=10.2,color="#142d3a")
                y-=.022
            y-=.012
        assert y>.39
        ax=fig.add_axes([.06,.175,.88,.245])
        ax.imshow(plt.imread(safe/(figure+".png")));ax.axis("off")
        fig.text(.083,.066,"G10 / 技術報告",fontproperties=font,fontsize=9,color=teal)
        fig.text(.88,.066,f"{i} / 3",fontsize=9,color="#344d5f")
        pdf.savefig(fig);plt.close(fig)

members=sorted(p for p in safe.iterdir() if p.is_file() and p.name not in {"SHA256SUMS","G10_RUN_MANIFEST.json"})
manifest={"run_id":tag,"preparation_started_jst":prep["started_jst"],"packaged_jst":datetime.now().astimezone().isoformat(timespec="seconds"),
          "status":state,"authorization":auth,"runtime":"Codex Mac limited; prior G9-A native MPS PASS inherited. Native G10 invocation refused before Torch with exit 78.",
          "measured_seconds":{"private_preparation":prep["seconds"],"fold_coverage":guard["seconds"],"readiness_and_real_baselines":qa["seconds"]},
          "commands":["lit/bin/python -B prepare_g10.py RUN G7_RESTRICTED","lit/bin/python -B probe_text_folds.py RUN G7_RESTRICTED",
                      "python3 -B qa_g10.py RUN","bash run_g10_native.sh --check","python3 -B g10_report.py RUN"],
          "input_preparation_sha256":info(safe/"G10_INPUT_PREPARATION.json")["sha256"],
          "effective_split_sha256":prep["effective_center_split_sha256"],"native_inputs_sha256_restricted":prep["inputs_sha256"],
          "archive_member_sha256":{p.name:info(p) for p in members},"html_figures_sha_match":len(images),
          "code_git_commit":"See the immutable associated GitHub archive commit and the local G10_CODE_COMMIT.txt receipt.",
          "private_output":"Native losses/metrics/model state and hashes written only to isolated restricted/native_* when native runner is started."}
write("G10_RUN_MANIFEST.json",manifest);members.append(safe/"G10_RUN_MANIFEST.json")
sums=safe/"SHA256SUMS";sums.write_text("".join(info(p)["sha256"]+"  "+p.name+"\n" for p in members));members.append(sums)
zip_path=root/("LIT-"+tag+"-v0.1.zip")
with zipfile.ZipFile(zip_path,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in members:
        z.write(p,p.name)
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None and len(z.namelist())==len(members)
    assert all(sha256(z.read(p.name)).hexdigest()==info(p)["sha256"] for p in members)
result=info(zip_path)
(root/(zip_path.name+".sha256")).write_text(result["sha256"]+"  "+zip_path.name+"\n")
print(json.dumps(dict(members=len(members),**result)))
