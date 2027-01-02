"""Build G9-B illustrated decision report and source-safe archive."""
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
def read(n):
    return json.loads((safe/n).read_text())
def csv_read(n):
    with (safe/n).open() as f:
        return list(csv.DictReader(f))
def info(p):
    return dict(bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())

a=read("G9A_INHERITED_MPS_RECEIPT.json")
ex=read("G9B_EXECUTION.json")
decisions=csv_read("G9B_SOURCE_DECISION_MATRIX.csv")
qa=csv_read("G9B_CONTRACT_QA.csv")
assert len(decisions)==9 and all(x["SCIENTIFIC_INPUT_FITNESS"].startswith("HOLD") for x in decisions)
assert len(qa)==ex["executed_contract_tests"]==33 and all(t["result"]=="PASS" for t in qa)
assert a["observed"]["steps"]==3 and ex["real_optimizer_steps"]==ex["synthetic_optimizer_steps"]==0

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"svg.fonttype":"path","svg.hashsalt":tag})
teal="#13665c"
orange="#a5522c"
slate="#728394"
def finish(fig,name):
    fig.tight_layout(pad=1.3)
    for ext in ("png","svg"):
        fig.savefig(safe/(name+"."+ext),dpi=135,facecolor="white")
    plt.close(fig)
def bar(name,labels,data,colors,title):
    fig,ax=plt.subplots(figsize=(8.5,2.7))
    y=list(range(len(labels)))
    bars=ax.barh(y,data,color=colors,height=.55)
    ax.set_yticks(y,labels)
    ax.invert_yaxis()
    ax.set_xlim(0,max(data)*1.28)
    ax.bar_label(bars,padding=5,fmt="%d")
    ax.set_title(title,loc="left",fontweight="bold")
    ax.set_xlabel("Count")
    finish(fig,name)

fig,ax=plt.subplots(figsize=(8.5,2.7))
los=a["observed"]["losses"]
ax.plot([1,2,3],los,color=teal,marker="o",lw=2.5)
for i,loss in enumerate(los,1):
    ax.annotate(f"{loss:.3f}",(i,loss),xytext=(0,8),textcoords="offset points",ha="center")
ax.set_ylim(min(los)-.08,max(los)+.12)
ax.set_xticks([1,2,3])
ax.set_xlabel("Optimizer update in G9-A")
ax.set_ylabel("Synthetic fixture loss")
ax.set_title("Inherited G9-A MPS smoke (normal Mac Terminal)",loc="left",fontweight="bold")
finish(fig,"G9A_MPS_RESULT")
used_rights=[d["RIGHTS_FOR_LOCAL_TRAINING"] for d in decisions]
bar("G9B_ADMISSION_STATUS",["Rights unknown","Rights on hold","Scientific approval on hold"],
    [used_rights.count("UNKNOWN"),used_rights.count("HOLD"),len(decisions)],[slate,orange,orange],"G9-B review of the nine source groups")
bar("G9B_QA_STATUS",["Expected rejection verified","Expected acceptance verified"],
    [ex["expected_rejections"],len(qa)-ex["expected_rejections"]],[teal,slate],"G9-B synthetic contract checks (no model run)")

title="LIT Phase5 G9-B 学習採用の判断資料"
lead="通常Mac MPS検収を継承 / 判断資料と技術設計 PASS / GATE_D_HOLD"
sections=[
("実行根拠と採用境界",[
 "通常MacターミナルのG9-A実績は、arm64・Python 3.11.11・PyTorch 2.16.0の64D Transformer。2層、4ヘッド、バッチ8、12トークン、合成3更新を0.815606秒で完了。結果JSONのSHA-256と、ダウンロード済みスクリプトのGitHub一致を確認した。",
 "先行G8のXbyak異常終了は制限付き実行環境での記録として保持。G9-BはPyTorchやMPSを起動せず、環境を変更していない。C11/C12、G4〜G9の既存検証を資料として再利用した。",
 "G8の9群を権利・科学・エンコーダ・空間支持・保存先・公開範囲に分離。用途別権利の確認済みは0、UNKNOWN 4、HOLD 5。科学採用0。上流の利用条件や素材採用記録は、保管派生物の学習承認とは別に記録した。",
 "研究責任者に必要なのは、選ぶ版・項目・用途と証拠の記録。後年文脈を許す複合時点の研究か、2015年時点を再現する計画かを確定する。後者なら後年の入力を外し、計画を分ける。"
],"G9A_MPS_RESULT"),
("9ソース群の個別判断",[
 "Physical13はENV版の13項目順と元窓、DEM測量時点・派生物の利用条件を確定。S2は2017 TOAの元10/20m支持、季節偏りと帰属を承認。LSTは100m相対2項目の別感度分析に限定する提案。",
 "建物群はH27形状または藤沢PLATEAU形状の片方を選ぶ。暫定重複13,313組から実体同定を推定しない。2025は製品年度。農地筆は2020調製・2021公表の6,138件、形状のみを候補とする。",
 "旧TXT 1,748件とXLS 1,661件の差87件を保持。付与日を観測日とせず、許可された列と閉域処理を選ぶ。語彙49語・16系列は分母と支持を確認。Y06は2イベント・12主張、経路/地域と公開時点の証拠を確認する。",
 "文字を使う場合は原文権利と対象列に加え、エンコーダ・固定版・処理場所を明示承認する。制限付きチェックポイントの保存先、アクセスと保存期間、研究公開範囲は別決裁。判断用CSVと記入用JSONを添付した。"
],"G9B_ADMISSION_STATUS"),
("承認後の比較と評価",[
 "T0は既存17モデルの参照のみ。主比較は自然23項目、建物1群、筆形状、支持付き文字で、段階投入対同時投入。同じfold・seed・初期値・更新予算・入力順・評価マスクを使用する案。LSTは別感度枠。",
 "G7由来の4fold、32セル除外帯の指紋を継承。元画素、補間元、地物・文章支持、モデル参照範囲の全体で分割し、越境は除外。訓練のみで正規化。範囲が足りないときは分割と除外帯を承認前に再設計する。",
 "保留地域内の可視窓は近傍平均、空間盲検地域は訓練fold平均を基準とする。利用可能な情報・評価母集団・目標マスクを揃え、ネイティブ支持単位でMSE・MAEと被覆を報告。既報G7の無学習基準に対する負の結果は保持。",
 "G9-Bでは合成契約33件がPASS。実原資料の追加読込0、モデル実行0、最適化更新0。実用上意味のある差、必要な有効支持数、公開判断は未決。承認と支持境界を確定するまで実学習はHOLD。"
],"G9B_QA_STATUS")
]
refs=[
 ("G9正式指示","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G9/G9_MPS_AND_SOURCE_ADMISSION_HANDOFF_20270102.md"),
 ("G8権利判断表","https://github.com/wyan60/LIT/blob/28b8ee84eb2774c3fb42701c76557573587bb27b/LIT_Phase5_Local_GeoFM/G8_20270102_080401_1dc1725e/SOURCE_ADMISSION_MATRIX.csv"),
 ("C11/C12既存検証再利用","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md"),
 ("国土地理院 基盤地図情報","https://service.gsi.go.jp/kiban/app/help/"),
 ("Copernicus Sentinel 利用条件","https://cds.climate.copernicus.eu/licences/ec-sentinel"),
 ("Cloud Score+ 利用条件","https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_CLOUD_SCORE_PLUS_V1_S2_HARMONIZED"),
 ("USGS Landsat 利用条件","https://www.usgs.gov/faqs/are-there-any-restrictions-use-or-redistribution-landsat-data"),
 ("PLATEAU FAQ","https://www.mlit.go.jp/plateau/faq/"),
 ("筆ポリゴンの利用規約","https://www.maff.go.jp/j/tokei/porigon/attach/pdf/hudeporidl-1.pdf")
]
md=[f"# {title}",f"`{tag}`",lead]
for name,paragraphs,fig in sections:
    md.extend([f"## {name}",*paragraphs,f"![{fig}]({fig}.png)"])
md.extend(["## 研究責任者の記入項目","| ID | 利用権 | 判断 |","|---|---|---|",*(f"| {r['SOURCE_ID']} | {r['RIGHTS_FOR_LOCAL_TRAINING']} | {r['DIRECTOR_DECISION']} |" for r in decisions),
  "## 参照資料","\n".join(f"- [{name}]({u})" for name,u in refs)])
md="\n\n".join(md).replace("|\n\n|","|\n|")+"\n"
(safe/"G9B_REPORT_JA.md").write_text(md)
html=markdown.markdown(md,extensions=["tables"])
for _,_,figure in sections:
    img=(safe/(figure+".png")).read_bytes()
    html=html.replace(f'src="{figure}.png"',f'src="data:image/png;base64,{base64.b64encode(img).decode()}" data-sha256="{sha256(img).hexdigest()}"')
html='<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>body{max-width:880px;margin:3rem auto;padding:0 1.2rem;font:17px/1.8 system-ui,sans-serif;color:#173140}h1,h2{line-height:1.25}h2{border-top:1px solid #b9ccca;padding-top:1rem}img{width:100%;height:auto}a{color:#145f58}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #b9ccca;padding:.35em;text-align:left}</style><main>'+html+"</main></html>"
(safe/"G9B_REPORT_JA.html").write_text(html)
images=re.findall(r'data:image/png;base64,([^"]+)" data-sha256="([^"]+)"',html)
assert len(images)==3 and all(sha256(base64.b64decode(b)).hexdigest()==h for b,h in images)

def wrap(s,width):
    lines=[]; line=""; span=0
    for part in re.findall(r"[\x21-\x7e]+|\s+|.",s):
        w=sum(2 if unicodedata.east_asian_width(ch) in ("W","F") else 1 for ch in part)
        if line and span+w>width:
            lines.append(line.strip());line="";span=0
        line+=part;span+=w
    return lines+[line.strip()]
font=FontProperties(fname="/Library/Fonts/Arial Unicode.ttf")
plt.rcParams["pdf.fonttype"]=42
with PdfPages(safe/"G9B_REPORT_JA.pdf",metadata={"Title":title,"Subject":tag}) as pdf:
    for i,(heading,lines,figure) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.083,.927,"LIT Phase5  /  G9-B",fontsize=11,color=teal,weight="bold")
        fig.text(.083,.886,heading,fontproperties=font,fontsize=21,color="#142d3a")
        fig.text(.083,.848,tag+" / "+lead,fontproperties=font,fontsize=8.8,color="#344d5f")
        y=.798
        for p in lines:
            for line in wrap(p,100):
                fig.text(.083,y,line,fontproperties=font,fontsize=10.3,color="#142d3a")
                y-=.022
            y-=.013
        assert y>.385
        ax=fig.add_axes([.06,.175,.88,.245]);ax.imshow(plt.imread(safe/(figure+".png")));ax.axis("off")
        fig.text(.083,.066,"G9-B / 技術報告",fontproperties=font,fontsize=9,color=teal)
        fig.text(.88,.066,f"{i} / 3",fontsize=9,color="#344d5f")
        pdf.savefig(fig);plt.close(fig)

members=sorted(p for p in safe.iterdir() if p.is_file() and p.name not in {"SHA256SUMS","G9B_RUN_MANIFEST.json"})
manifest=dict(run_id=tag,generated_jst=datetime.now().astimezone().isoformat(timespec="seconds"),execution=ex,
              inherited_mps_json_sha256=a["json_sha256"],mps_script_git_blob=a["script_git_blob"],
              evidence_index_sha256=info(safe/"G9B_EVIDENCE_INDEX.json")["sha256"],
              packaging_command="python3 -B g9b_report.py RUN_DIR",
              source_safe_members={p.name:info(p) for p in members},html_matched_embedded_pngs=3)
m=safe/"G9B_RUN_MANIFEST.json";m.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n");members.append(m)
sums=safe/"SHA256SUMS";sums.write_text("".join(f'{info(p)["sha256"]}  {p.name}\n' for p in members));members.append(sums)
archive=root/("LIT-"+tag+"-v0.1.zip")
with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in members:z.write(p,p.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist())==len(members)
    assert all(sha256(z.read(p.name)).hexdigest()==info(p)["sha256"] for p in members)
x=info(archive)
(root/(archive.name+".sha256")).write_text(x["sha256"]+"  "+archive.name+"\n")
print(json.dumps({"zip":archive.name,"members":len(members),**x}))
