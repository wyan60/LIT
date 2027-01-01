"""Build and verify the source-safe G8 report packet from the measured CSVs."""
import base64
import csv
from datetime import datetime
from hashlib import sha256
import html
import json
from pathlib import Path
import re
import sys
import unicodedata
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties

root=Path(sys.argv[1]).resolve()
safe=root/"safe"
pid=root.name
stamp=datetime.now().astimezone().isoformat(timespec="seconds")
prefix="LIT-"+pid+"-v0.1"
root_url="https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/"
g7_url="https://github.com/wyan60/LIT/tree/fe5d71afab4407130d822cc3dc0fab3fb1d49f55/LIT_Phase5_Local_GeoFM/G7_20270101_233230_51608616"


def js(name):
    return json.loads((safe/name).read_text())


def csv_in(name):
    with (safe/name).open() as f:
        return list(csv.DictReader(f))


def dump(name,d):
    (safe/name).write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n")


def csv_out(name,rows):
    with (safe/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def info(p):
    return dict(bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())


env=csv_in("G8_ENVIRONMENT_COMPARISON.csv")
sysctl=csv_in("SYSCTL_PROBES.csv")
adm=csv_in("SOURCE_ADMISSION_MATRIX.csv")
qa=csv_in("G8_CONTRACT_QA.csv")
smoke=csv_in("G8_64D_BACKWARD_SMOKE.csv")
c=js("G8_C_SESSION.json")
a=js("G8_RUNTIME_SESSION.json")
host=js("G8_HOST.json")
native=js("G8_NATIVE_DIAGNOSTIC.json")
cap=js("G8_CAPABILITY_FAILURE.json")
assert len(env)==4 and sum(x["import_status"]=="XBYAK_ABORT" for x in env)==2
assert len(native["g7_crash_stacks"])==3 and cap["errno_name"]=="EPERM"
assert len(qa)==c["tests"]==55 and all(x["status"]=="PASS" for x in qa)
assert len(adm)==9 and sum(x["SCIENTIFIC_ADMISSION_APPROVED"]=="HOLD" for x in adm)==9
assert all(x["optimizer_steps"]=="0" for x in smoke)
assert sum(int(x["backwards"]) for x in smoke)==2
gates={
"A":{"diagnosis":"PASS","mps_runtime":"MPS_RUNTIME_HOLD_CPU_FALLBACK_AVAILABLE","cause":"sysctlbyname(hw.optional.floatingpoint) returned EPERM in this Mac/Codex context, causing Xbyak Error(11) in oneDNN static initialization","control":"native 2.16.0 abort both inherited and clean; x86_64 fallback 2.2.2 CPU forward/backward PASS"},
"B":{"admission_evidence_review":"PASS","science":"HOLD","local_training_rights":"HOLD","source_groups":9,"scientifically_admitted":0},
"C":{"contract_checks":"PASS","checks":len(qa),"negative_controls":c["rejections"],"cpu_backward_smokes":2,"real_pilot":"GATE_D_HOLD","real_optimizer_updates":0,"synthetic_optimizer_updates":0},
"D":{"local_package":"PASS_ON_VERIFIED_BUILD","remote":"See storage receipt","research_release":"HOLD"}
}
dump("G8_GATES.json",dict(run_id=pid,gates=gates))
activities=[
("G8-A","CPU/MPS environment comparison","EXECUTED","4 child imports, 2 Xbyak aborts, CPU fallback verified, one MPS query false"),
("G8-A","G7 crash attribution and capability probe","EXECUTED","3 installed-image UUID matches; EPERM measured for exact CPU capability key"),
("G8-A","Unified system log","ATTEMPTED_ACCESS_HOLD","log show exited 64 in sandbox; targeted G7 .ips read"),
("G8-A","Native MPS operations, original-prefix upgrade, network install","NOT_RUN","Primary import aborts; cached native wheel is same version; existing environments remain intact"),
("G8-B","Rights/provenance review","EXECUTED","9 source rows, 0 newly admitted; primary terms are evidence only"),
("G8-B","Raw source files, G4/G5/G7 geospatial recomputation","NOT_RUN","Reused validated evidence and matched G7 metadata blobs only"),
("G8-C","Policy leakage tests and 64D CPU backward","EXECUTED","55 checks, 46 expected rejections; two backward smokes zero optimizers"),
("G8-C","Real optimizer, T0 repeat, cache/weight export","NOT_RUN","No purpose-specific training approval; no need to repeat existing negative result"),
("G8-D","Source-safe local reports and archive","EXECUTED","SVG/PNG/HTML/PDF/ZIP and SHA required; external receipt follows"),
("G8-D","Private source/model/publication release","HOLD","Requires explicit purpose, rights and disclosure approval"),
]
csv_out("G8_EXECUTED_VS_NOT_RUN.csv",[dict(gate=g,activity=a,status=s,evidence=e) for g,a,s,e in activities])
dump("G8_RESTART_DECISIONS.json",dict(gates=[
 {"gate":"A","decision":"Native runtime gate","minimum":"At next authorized Mac run, rerun the short original-prefix import/CPU/MPS smoke under the intended execution context. If reproducible there, validate a known-different compatible ARM64 wheel in a new named environment after acquisition approval. No change to original prefix."},
 {"gate":"B","decision":"Scientific and rights admission","minimum":"Record source edition, applicable terms/attribution, support and epoch, and approve purposes and fields. Prior corpus intake and technical QA do not provide the two approvals."},
 {"gate":"C","decision":"Multimodal pilot and text rules","minimum":"Approve a text encoder and retained fields, verify fold isolation against real support and establish visible-patch and blind regional baselines before any real update."},
 {"gate":"D","decision":"Research publication","minimum":"Separate authorization required before external release of restricted source bytes, coordinates, match rows or weights."}
]))

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"svg.fonttype":"path","svg.hashsalt":pid})
def chart(filename,labels,values,colors,title,xlabel):
    fig,ax=plt.subplots(figsize=(8.4,2.65))
    y=range(len(labels))
    bars=ax.barh(list(y),values,color=colors,height=.55)
    ax.set_yticks(list(y),labels)
    ax.invert_yaxis()
    ax.set_title(title,loc="left",fontweight="bold",pad=11)
    ax.set_xlabel(xlabel)
    ax.set_xlim(0,max(values)*1.34)
    ax.bar_label(bars,fmt="%g",padding=5)
    fig.tight_layout(pad=1.15)
    for ext in ("png","svg"):
        fig.savefig(safe/(filename+"."+ext),dpi=135,facecolor="white")
    plt.close(fig)

teal="#186b64"; ocher="#aa5629"; gray="#738393"
chart("G8_RUNTIME_FIGURE",["Primary inherited / ABORT","Primary clean / ABORT","lit clean / NO TORCH","Anaconda CPU / PASS"],
      [round(1000*float(x["seconds"])) for x in env],[ocher,ocher,gray,teal],
      "Independent process probes","Elapsed milliseconds; includes import and any executed checks")
rights_hold=sum(x["RIGHTS_CONFIRMED_FOR_LOCAL_TRAINING"]=="HOLD" for x in adm)
rights_unknown=sum(x["RIGHTS_CONFIRMED_FOR_LOCAL_TRAINING"]=="UNKNOWN" for x in adm)
chart("G8_ADMISSION_FIGURE",["Rights: unknown","Rights: hold","Scientific admission: hold"],[rights_unknown,rights_hold,len(adm)],
      [gray,ocher,ocher],"Review status of nine source groups","Source groups")
chart("G8_QA_FIGURE",["Expected rejections","Accepted checks","CPU backward smokes"],[c["rejections"],len(qa)-c["rejections"],len(smoke)],
      [teal,teal,gray],"Contract tests and 64D backward smoke","Executed cases; excludes any training updates")

times=(f'診断 {a["start_jst"][11:19]}–{a["end_jst"][11:19]} / '
       f'契約・smoke {c["seconds"]:.3f} 秒（JST）')
notes=[
 ("G8-A 実行環境診断",[
  "診断 PASS、MPS 復旧 HOLD。Apple M5、arm64、macOS 26.6.2。lit_p5_mps の Python 3.11.11／Torch 2.16.0 は通常・クリーン両子プロセスで SIGABRT（終了コード -6）。MPS可否判定まで到達しなかった。",
  "G7の .ips 3件を現行 libtorch_cpu の UUID と照合。Xbyak の CpuInfoMac::setHwCap、oneDNN のキャッシュ参照、ロード時初期化の順で確認した。クラッシュ位置の分岐と命令参照先を照合し、hw.optional.floatingpoint の照会失敗で Error(11) に到達することを特定した。",
  "同じ実行制約下で当該キーを直接照会すると EPERM。別の実行コンテキストでの再現性は未確認。lit はTorch未導入。既設Anacondaは x86_64／Torch 2.2.2 で CPU の順逆伝播に成功し、MPS available は false。",
  "OS統合ログはサンドボックスで取得不可。キャッシュ内のネイティブwheelは同じ2.16.0のみだった。別環境の新設と既設環境の更新は行っていない。"
 ],"G8_RUNTIME_FIGURE"),
 ("G8-B 来歴・権利と採用",[
  "9ソース群の来歴、学習利用権、科学的採用を個別記録した。今回の目的に対して明示的に承認されたソースは0。上流利用条件を確認した項目も、保存済み派生物と承認文書の対応が未確認。",
  "Physical13はP5-02の原TIFFで第13バンドの比率式を確認済み。現行DEM5Aの継続判断を継承する。G7のENV版全バンド対応と元DEMの観測日は未確定。S2は元10 mが4、元20 mが6。LSTは2016–17の相対2変数、100 m。",
  "H27とPLATEAUは共通調査系譜の1建物群。13,313組は暫定重複。高さ17,007、階数12,472、用途17,142はG7の確認件数。2025年は製品年。農地筆は形状6,138件、2021公表／2020調製。",
  "TXT 1,748とXLS 1,661は原記録どおり区別。2006-06-30は付与日。Y06の文章は経路・地域支持を維持し、10 mセル教師にしない。原資料・座標・語彙元データは開いていない。"
 ],"G8_ADMISSION_FIGURE"),
 ("G8-C 技術試験と G8-D 保存",[
  "G7の契約・コード等11点を固定Git blobと照合。G7の4空間fold、32セルpurge、入力マスク指紋を参照した。G4/G5/G7のラスタ・地物検証は再実行していない。",
  "合成契約55件がPASS。予期した拒否46件は、地域を跨ぐ支持、欠損マスク、未承認の教師・評価入力、建物の重複、文章のセル固定など。訓練統計は保留値や欠損値の摂動で変わらないことを確認した。",
  "両方式で初期重みを照合しCPUで順逆伝播を各1回。段階・同時とも最適化更新0回。G7の両手法が無学習基準に負けた結果を継承し、性能比較の再実験は実施していない。",
  "再開判断は、想定するMac実行コンテキストでの最小smoke、用途別の原資料利用権・科学採否、文章エンコーダと支持境界、公開範囲。学習開始と研究公開はHOLD。保存・回読の結果は保存レシートに記録する。"
 ],"G8_QA_FIGURE")
]
links=[
 ("G8正式指示書", root_url+"G8_AGENT_RUNTIME_RECOVERY_AND_ADMISSION_RUNBOOK_20270102.md"),
 ("G7固定版",g7_url),
 ("P5-02 Physical13 原TIFF第13バンド照合",root_url+"P5-02_PHYSICAL13_CODE_NUMERIC_REPLAY_v0.1.html"),
 ("P5-02 現行DEM5A継続判断",root_url+"P5-02_DIRECTOR_DEM5A_DEM5B_TEMPORAL_DECISION_v0.1.md"),
 ("Physical13 国土地理院 利用規約", "https://service.gsi.go.jp/kiban/app/help/"),
 ("Copernicus Sentinel 利用条件", "https://cds.climate.copernicus.eu/licences/ec-sentinel"),
 ("Cloud Score+ データカタログ", "https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_CLOUD_SCORE_PLUS_V1_S2_HARMONIZED"),
 ("USGS Landsat 利用条件", "https://www.usgs.gov/faqs/are-there-any-restrictions-use-or-redistribution-landsat-data"),
 ("藤沢市 3D都市モデル", "https://www.city.fujisawa.kanagawa.jp/tosikei/machizukuri/toshi/3dtosimodel.html"),
 ("国土交通省 PLATEAU FAQ","https://www.mlit.go.jp/plateau/faq/"),
 ("農林水産省 筆ポリゴン利用規約", "https://www.maff.go.jp/j/tokei/porigon/attach/pdf/hudeporidl-1.pdf"),
]
title="LIT Phase5 G8 実行報告"
lead="2027-01-02 JST / 技術診断・契約試験 PASS / MPS復旧と実データ学習 HOLD"
md=[f"# {title}",f"`{pid}`",lead,times]
blocks=[f"<h1>{title}</h1>",f"<p><code>{pid}</code></p>",f"<p>{lead}</p>",f"<p>{times}</p>"]
for heading, lines, figure in notes:
    md.extend([f"## {heading}",*lines,f"![{figure}]({figure}.png)"])
    png=(safe/(figure+".png")).read_bytes()
    encoded=base64.b64encode(png).decode()
    blocks.extend([f"<section><h2>{heading}</h2>",*(f"<p>{html.escape(p)}</p>" for p in lines),
                   f'<img src="data:image/png;base64,{encoded}" data-sha256="{sha256(png).hexdigest()}" alt="{figure}"></section>'])
md+=["## 参照資料","\n".join(f"- [{t}]({u})" for t,u in links)]
blocks+=["<h2>参照資料</h2><ul>",*(f'<li><a href="{u}">{t}</a></li>' for t,u in links),"</ul>"]
(safe/"G8_REPORT_JA.md").write_text("\n\n".join(md)+"\n")
envelope='<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>body{max-width:900px;margin:3rem auto;padding:0 1.2rem;font:17px/1.8 system-ui,sans-serif;color:#142d3a}h1,h2{line-height:1.25}h2{border-top:1px solid #b9ccca;padding-top:1rem}img{display:block;width:100%;height:auto}a{color:#145f58}code{font-size:.88em}li{margin:.35rem 0}</style><main>'+"\n".join(blocks)+"</main></html>"
(safe/"G8_REPORT_JA.html").write_text(envelope)
embedded=re.findall(r'data:image/png;base64,([^"]+)" data-sha256="([^"]+)" alt="([^"]+)"',envelope)
assert len(embedded)==3
for data,h,name in embedded:
    assert sha256(base64.b64decode(data)).hexdigest()==h==info(safe/(name+".png"))["sha256"]


def wrap(s,limit):
    out=[]; line=""; cells=0
    for word in re.findall(r"[\x21-\x7e]+|\s+|.",s):
        w=sum(2 if unicodedata.east_asian_width(ch) in ("W","F") else 1 for ch in word)
        if line and cells+w>limit:
            out.append(line.strip());line="";cells=0
        line+=word;cells+=w
    return out+[line.strip()]

jp=FontProperties(fname="/Library/Fonts/Arial Unicode.ttf")
plt.rcParams["pdf.fonttype"]=42
with PdfPages(safe/"G8_REPORT_JA.pdf",metadata={"Title":title,"Subject":pid}) as pdf:
    for i,(heading,lines,figure) in enumerate(notes,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.083,.927,"LIT Phase5  /  G8",fontsize=11,color=teal,weight="bold")
        fig.text(.083,.886,heading,fontproperties=jp,fontsize=21,color="#142d3a")
        fig.text(.083,.848,pid+"  /  "+lead,fontproperties=jp,fontsize=8.9,color="#344d5f")
        y=.797
        for p in lines:
            for line in wrap(p,100):
                fig.text(.083,y,line,fontproperties=jp,fontsize=10.2,color="#142d3a")
                y-=.022
            y-=.012
        assert y>.385
        ax=fig.add_axes([.059,.175,.88,.235])
        ax.imshow(plt.imread(safe/(figure+".png")));ax.axis("off")
        fig.text(.083,.115,times,fontproperties=jp,fontsize=9,color="#344d5f")
        fig.text(.083,.066,"G8 / 技術報告",fontproperties=jp,fontsize=9,color=teal)
        fig.text(.88,.066,f"{i} / 3",fontsize=9,color="#344d5f")
        pdf.savefig(fig);plt.close(fig)

source_evidence={
  "runbook_blob":"f848de27cdbe1b89fca95aec7eda230176417089",
  "g7_commit":js("G7_PINNED_EVIDENCE.json")["commit"],
  "g7_git_blobs":js("G7_PINNED_EVIDENCE.json")["files"],
  "c11_reuse_review_blob":"8598a2bf0e050bba58115ed11a916a39bd96e0c8",
  "p5_01_material_decision_blob":"a698e102601bda5389470f85fd17f3237ba9ab34",
  "p5_02_physical_original_tiff_review_blob":"353ca722946d2f72c587a0b1ade1b630551293d6",
  "p5_02_dem5a_continuation_blob":"1a0fe17d409e3d46a04e7bc34d0291e96fd6d9aa",
  "source_register_ids":["LIT-DATA-TER-001","LIT-DATA-H27-004","LIT-P5-04-G6-AGENT-INTAKE-GATE-001","LIT-P5-PHYS13CODE01-001","LIT-P5-DEM-TIME-DECISION-001"]
}
manifest=dict(run_id=pid,start_jst=a["start_jst"],computation_end_jst=c["end_jst"],archive_build_jst=stamp,
    runner="local Codex Mac process; bounded child subprocesses",runner_pid=a["pid"],
    runtime_code_exit={"diagnose_runtime":0,"native_stack_uuid":0,"capability_failure":0,"validate_experiment_attempt1":1,"validate_experiment":0},
    runtime_commands={"G8-A":"python3 -B diagnose_runtime.py RUN; python3 -B inspect_native.py RUN; lit_p5_mps/bin/python -B capability_failure.py RUN",
                      "G8-B":"Existing GitHub dossiers and targeted authority clauses; no original source download",
                      "G8-C":"Anaconda/bin/python3 -I -B validate_experiment.py RUN G7_SAFE",
                      "G8-D":"python3 -B package_g8.py RUN; pdfinfo/pdftoppm; SHA256 and CRC readback; GitHub and Google Drive connectors"},
    host=host,gates=gates,minutes_scope="Diagnostics and contract tests have actual timestamps. Packaging/storage follow; no background execution.",
    input_evidence=source_evidence,html_embedded_png_byte_checks=len(embedded),formal_research_release="HOLD",
    restricted_runtime_log_receipts={p.name:info(p) for p in sorted((root/"restricted").iterdir()) if p.is_file()},
    private_notes="Restricted logs contain system diagnostics; external archive contains summaries and fingerprints only. No scientific raw inputs read.")
manifest["safe_artifacts"]={p.name:info(p) for p in sorted(safe.iterdir()) if p.is_file() and p.name not in {"SHA256SUMS","G8_RUN_MANIFEST.json"}}
dump("G8_RUN_MANIFEST.json",manifest)
members=sorted(p for p in safe.iterdir() if p.is_file() and p.name!="SHA256SUMS")
sums=safe/"SHA256SUMS"
sums.write_text("".join(f'{info(p)["sha256"]}  {p.name}\n' for p in members))
members.append(sums)
archive=root/(prefix+".zip")
with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in members:
        z.write(p,p.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist())==len(members)
    assert all(sha256(z.read(p.name)).hexdigest()==info(p)["sha256"] for p in members)
data=info(archive)
(root/(archive.name+".sha256")).write_text(f'{data["sha256"]}  {archive.name}\n')
print(json.dumps(dict(members=len(members),**data,finished_jst=datetime.now().astimezone().isoformat(timespec="seconds"))))
