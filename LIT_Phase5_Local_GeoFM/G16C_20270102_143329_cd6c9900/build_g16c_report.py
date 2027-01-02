"""Create source-safe G16C figures, bilingual audit tables, and Japanese reports."""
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
from matplotlib.patches import FancyBboxPatch

os.umask(0o077)
root=Path(sys.argv[1])
safe,priv=root/"safe",root/"restricted"

def read(p):
    return json.loads(p.read_text())

def sha(data):
    return hashlib.sha256(data).hexdigest()

def put(name,value):
    (safe/name).write_text(value.rstrip()+"\n")

def save_table(name,rows):
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with (safe/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

cfg=read(safe/"G16C_CONFIG.json")
src=read(safe/"G16C_SOURCE_REFERENCES.json")
qa=read(priv/"BOUNDED_QA.json")
g10=read(priv/"G10_OBJECT_SLOT_QA.json")
choice=read(priv/"G16C_MIXED_CHOICE.json")
sel=read(priv/"TILE_SELECTION.json")
initial=read(priv/"FIRST_SERIALIZED_CANDIDATE/BOUNDED_QA.json")
objects=qa["objects"]
run_id=cfg["run_id"]
assert qa["selection_mixed"] and len(objects)==2 and len(g10["sources"])==2
assert all(x["identical_payload_and_masks"] for x in g10["sources"])
assert sel["overlap_cells"]==32 and sel["union_cells"]==96
assert not qa["model_loaded"] and qa["inference_calls"]==0 and not g10["slotted_full_model_input"]

bands=[]
for i,(name,native) in enumerate(zip("B2 B3 B4 B5 B6 B7 B8 B8A B11 B12".split(),[10,10,10,20,20,20,10,20,20,20])):
    bands.append(dict(band=name,native_pixel_size_m=native,product="2017 COPERNICUS/S2_HARMONIZED L1C TOA",
        temporal_rule="54 dates in C11; annual band median at >=15 eligible days; Cloud Score+ cs_cdf >=0.60",
        derived_asset="C11_Spectral2017_Final10m",derived_grid="EPSG:32654; 10m; affine origin retained on Mac",
        derived_valid_centers=qa["counts"]["per_band_derived_valid"][i],
        native_transform="NOT_VERIFIED",native_crs_for_recorded_contributors="NOT_VERIFIED",
        interpolation="BILINEAR_INTENT_IN_C11" if native==20 else "PRODUCTION_GRID_ALIGNMENT_NOT_VERIFIED",
        production_script="NOT_ACCESSIBLE_IN_CURRENT_CONNECTOR_SCOPE",
        post_export_audit_code="READBACK_PASS_NOT_ORIGINAL_PRODUCTION",
        provenance_strength="SOURCE_SPEC_AND_PRODUCT_LINEAGE_VERIFIED",
        actual_contributor_pixels="NOT_VERIFIED",
        native_scene_or_contributor_data="NOT_FOUND_IN_INSPECTED_REGISTERED_LOCATIONS",
        gate="NATIVE_S2_CONTRIBUTOR_HOLD",
        evidence=src["c11_report"]["url"]))
save_table("S2_BAND_CONTRIBUTORS.csv",bands)
obj_rows=[]
for f,t,initial_obj in zip(objects,g10["sources"],initial["objects"]):
    row={k:v for k,v in f.items() if not isinstance(v,dict)}
    for name in ("context_domain","area_domain","context_compare","area_compare","area_weight_compare"):
        row.update({name+"_"+k:v for k,v in f[name].items()})
    row.update(first_candidate_linked_centers=initial_obj["tile_context_linked"],
               bounded_token_acceptance="PASS_POSITIVE_CONTEXT_ON_ALL_SELECTED_CENTERS",
               g10_object_slots_in_union=t["raw_object_tokens"],
               g10_overlap_object_inputs="EXACT_32_A_B_UNION",full_13x36_no_model_test="NOT_RUN",
               absence_semantics="NO_INFERRED_ZERO; positive context only; exhaustive observation footprint NOT_VERIFIED")
    obj_rows.append(row)
save_table("OBJECT_10M_SUPPORT_QA.csv",obj_rows)

lineage=[dict(source=cfg["prior_run"]+" G16A native result",sha256=qa["inherited_g16a_sha"],state="REUSE_PARITY_PASS",
              evidence="Selected checkpoint and normalizer bindings; read actual private result and parity CSV"),
         dict(source=cfg["prior_run"]+" G16B private result",sha256=qa["inherited_g16b_sha"],state="REUSE_PRIOR_SUPPORT_HOLD",
              evidence="Read actual private result; 9 sources checked against G7 and frozen G12 pins; G16B did not run again"),
         dict(source="Q1 checkpoint",sha256=qa["inherited_checkpoint_sha"],state="REUSE_BINDING_ONLY",
              evidence="Authoritative G16A checkpoint match; did not deserialize or modify"),
         dict(source="Q1 normalizer",sha256=qa["inherited_normalizer_sha"],state="REUSE_BINDING_ONLY",
              evidence="G16A and G12 agree. Training parameters not fitted or applied to a complete tile model input"),
         dict(source="C11 original Earth Engine production code",state="NOT_ACCESSIBLE",evidence="Registered in author's Code Editor, outside consulted GitHub/Drive connector scope"),
         dict(source="C11 upstream contributor grid, dates and pixels",state="NOT_FOUND_IN_INSPECTED_REGISTERED_LOCATIONS",evidence="Consulted specialized index, existing Phase2/G4/G7 records. Existence outside that scope undetermined."),
         dict(source="C11 spectral method report",state="READBACK_PASS",evidence=src["c11_report"]["url"]),
         dict(source="C11 S4 post-export JS",state="READBACK_PASS",evidence=src["c11_postexport_audit_code"]["url"]),
         dict(source="G10 object code",sha256=g10["pinned_prepare_sha256"],state="REUSE_EXACT_PINNED_CODE",
              evidence="Bound object-only replay on A/B/union. Same mask convention and three-slot cap.")]
lineage.extend(dict(source=name,sha256=value,state="REUSE_G16B_BYTE_SHA_CONFIRMED_AGAINST_G7_G12",
                    evidence="Prior byte fingerprint, current file size/permission and bounded readback; no redundant whole-source rehash")
               for name,value in qa["dependencies"].items())
save_table("SOURCE_LINEAGE.csv",lineage)
items=[
    ("G16A_PARITY","REUSE_PASS","90 anchors × 3 contexts, 17,280 exact float32 latent components; 0 maximum abs difference"),
    ("G16B_ORIGINAL_RECEIPT","REUSE_SUPPORT_HOLD","6,360 eligible centers, 306 candidates; no rerun"),
    ("SELECTED_PAIR_AND_FOLD","PASS_BOUNDED_DERIVED_SUPPORT","96 union centers; 32 common; Q1 derived valid, selected centers outside train and purge"),
    ("TERRAIN_56","PASS_BOUNDED_DERIVED_SUPPORT","All 96 windows satisfied the 56-cell derived validity and Q1 mask"),
    ("S2_DERIVED_10M_R4","PASS_BOUNDED_DERIVED_SUPPORT","All 96 centers and four ±9 offset windows pass R4 derived mask"),
    ("S2_NATIVE_CONTRIBUTORS","NATIVE_S2_CONTRIBUTOR_HOLD","Native transform, contributing dates, cells and weights NOT_VERIFIED; use S2_BAND_CONTRIBUTORS.csv"),
    ("H27_POSITIVE_CONTEXT","PASS_BOUNDED_OBJECT_MAP","96/96 positive 30 m links; positive intersections, geometric IDs and Q1 support match"),
    ("FUDE_POSITIVE_CONTEXT","PASS_BOUNDED_OBJECT_MAP","96/96 positive 30 m links; geometry IDs and Q1 support match"),
    ("OBJECT_MISSINGNESS","LIMITED_TO_POSITIVE_CONTEXT","No missing center in final windows; no proof of true absence for unlinked centers elsewhere. Whole survey footprint NOT_VERIFIED."),
    ("G10_OBJECT_SLOT_OVERLAP","PASS_OBJECT_INPUT_ONLY","Object slots and masks bitwise identical for 32 common cells in A/B/union. No latent comparison."),
    ("FULL_13x36_INPUT_ACCEPTANCE","NOT_RUN_SUPPORT_GATE","No full model tensor built; reserved no-text slots not populated"),
    ("NATIVE_MPS_TILES","NOT_RUN_SUPPORT_GATE","No model load, no new inference, no TILE_OVERLAP_QA.csv"),
    ("LANDSCAPE_ACCURACY","NOT_TESTED","G14 independent boundary reference unavailable")
]
save_table("SUPPORT_QA.csv",[dict(check=k,status=v,evidence=e) for k,v,e in items])
m=dict(run_id=run_id,created=datetime.now().astimezone().isoformat(),fold=cfg["fold"],arm=cfg["arm"],
    inherited_native_parity="PARITY_PASS",inherited_g16a_sha256=qa["inherited_g16a_sha"],
    inherited_g16b_state="SUPPORT_HOLD_NATIVE_20M_PROVENANCE_AND_OBJECT_COVERAGE",
    inherited_g16b_sha256=qa["inherited_g16b_sha"],g16a_parity_csv_sha256=qa["g16a_qa_sha"],
    inherited_native_runtime=qa["g16a_runtime"],current_execution_environment="Mac ARM64 bounded CPU GIS and Parquet QA",
    inherited_checkpoint_sha256=qa["inherited_checkpoint_sha"],inherited_normalizer_sha256=qa["inherited_normalizer_sha"],
    inherited_eligible_centers=qa["counts"]["eligible_from_g16b"],inherited_candidate_pairs=qa["counts"]["candidate_pairs_from_g16b"],
    private_selection_sha256=sha((priv/"TILE_SELECTION.json").read_bytes()),
    public_selection=dict(windows=2,shape=[8,8],overlap_shape=[8,4],overlap_centers=32,union_centers=96,
        audited_first_candidate=True,bounded_mixed_candidates_tested=choice["candidate_pairs_checked_for_bounded_support"]),
    technical_status="SUPPORT_HOLD",blocking_status="NATIVE_S2_CONTRIBUTOR_HOLD",
    object_state="PASS_BOUNDED_POSITIVE_CONTEXT_AND_OBJECT_SLOT_OVERLAP",
    scientific_status="SCIENTIFIC_HOLD_INDEPENDENT_REFERENCE_UNAVAILABLE",landscape_accuracy="NOT_TESTED",
    preexisting_overlap_tolerances=cfg["overlap_when_allowed"],new_optimizer_updates=0,new_inference_calls=0,
    checkpoint_deserialized=False,model_tile_cells_inferred=0,full_13x36_input_acceptance="NOT_RUN",
    tile_overlap_latent_qa="NOT_RUN",per_anchor_contents_exported=False,
    model_inference_excluded_cells=None,model_input_tileqa_failed_before_execution=True,
    seconds=dict(selected_geometry=qa["seconds"],object_only_slots=g10["seconds"]),
    archive="LOCAL_PACKAGE_THEN_REMOTE_READBACK")
put("G16C_RUN_MANIFEST.json",json.dumps(m,ensure_ascii=False,indent=2))
put("DECISIONS_AND_LIMITATIONS.md","""# G16C 判定と限界

## 判定
G16Aは実際のMac MPS結果を回読してPARITY_PASSを継承。後続パリティ結果と、当初のG16アーカイブにある履歴上のPARITY_HOLDを区別した。G16Bの候補全体は再計算していない。

G16Bで保存された先頭候補には農地筆リンクがなかった。先頭から各軸±32セルに範囲を限定し、共通32中心と結合96中心での両地物リンク数、56セル支持後の境界余裕、距離、行列順で順位付けした。最上位1組だけを支持確認し、元のG16B候補条件を満たした。作図・予測の結果による地点選別はしていない。正確な窓、affine、セルIDはMac閉域に保持。

既存G10に渡す地理foldとG7の有効地形マスクを区別した。G12の地理foldに地形有効域を交差させると、G7のtrain/heldout/purgeと一致した。地物の有効IDと全形状を確認し、2タイルと結合窓に対する地物スロットだけを再現した。元のG10仕様どおり上位3件を保持し、面積重複の合算やオブジェクトの同一視を行っていない。未リンクは観測上の欠如を意味しない。

## 再開条件
C11の生産版GEE処理と紐付く登録済みの寄与ログ、またはバンド別の元グリッド・対象日・マスク・セル重みからの追跡が必要。元画素が見つかっただけでは出力との接続は確認できない。今回は元データ取得・再処理を行っていない。S2の復元に必要な証拠が成立した時点で、凍結済みQ1の13×36入力を先に非学習で検収し、2タイルの推論を実施できる。

G14の独立境界なしを維持。地物の時点（H27建物2015、農地筆2021公開版）とS2 2017の差を保持する。景観精度、全域推論、因果的な情報群比較は今回の検収範囲外。
""")

ink="#172f40";green="#137b72"
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
mpl.rcParams.update({"svg.fonttype":"path","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False})

def fig_save(fig,name):
    for ext in ("png","svg"):
        fig.savefig(safe/(name+"."+ext),dpi=120,facecolor="white")
    plt.close(fig)

fig,ax=plt.subplots(figsize=(7.5,2.1))
ax.set_axis_off()
cards=[("G16A","MPS parity PASS","#def0e9"),("G16B","306 archived pairs","#eaf2f3"),
       ("G16C object","32 common PASS","#def0e9"),("G16C model","S2 provenance HOLD","#f7e7d1")]
for i,(heading,status,bg) in enumerate(cards):
    x=.01+.247*i
    ax.add_patch(FancyBboxPatch((x,.26),.226,.49,boxstyle="round,pad=.009,rounding_size=.02",
                               facecolor=bg,lw=0,transform=ax.transAxes))
    ax.text(x+.016,.56,heading,fontweight="bold",fontsize=10,color=ink,transform=ax.transAxes)
    ax.text(x+.016,.41,status,fontsize=8.5,color=ink,transform=ax.transAxes)
fig.subplots_adjust(left=.015,right=.990,bottom=0,top=1)
fig_save(fig,"G16C_STAGE_GATE")

fig,ax=plt.subplots(figsize=(7.5,3.1))
x=[0,1]
for i,(name,key,color) in enumerate([("30m context","tile_context_linked",green),
                                  ("Positive area","tile_area_linked","#b46b3d")]):
    bars=ax.bar([w+(.3*i-.15) for w in x],[o[key] for o in objects],width=.27,label=name,color=color)
    ax.bar_label(bars,padding=3,fontsize=10)
ax.set_xticks(x,["H27 buildings","Fude2021 parcels"])
ax.set_ylim(0,119)
ax.set_ylabel("Centers in the union (n=96)")
ax.set_title("Mixed candidate | verified object links",loc="left",fontweight="bold",color=ink)
ax.legend(loc="upper right",frameon=False)
ax.set_axisbelow(True)
ax.grid(axis="y",alpha=.21)
fig.tight_layout()
fig_save(fig,"G16C_OBJECT_LINKS")

sections=[
("実測で引き継いだ範囲と判定",[
"G16AのMac MPS結果を実ファイルから回読。Q1の二群同時投入モデルで保留90点×3条件、64Dの17,280成分がFP32ビット一致、最大絶対差0。G16Bの6,360適格中心・306候補は既存結果を継承し、両工程を再実行していない。",
"C11は2017年 Sentinel-2 L1Cの54日を使う合成を記録している。B2・B3・B4・B8はネイティブ10 m、残り6バンドは20 m。C11の報告は20 mから10 mへのバイリニア補間を意図している。取得元の各日・各バンドの有効画素と出力の寄与関係は別途必要。",
"既存の事後Asset監査コードと派生10 m製品の系譜は確認した。生産版コードは研究者のGEE Code Editorにあり、今回の接続範囲では回読できなかった。探索先で元画素・重みの根拠が得られず、ネイティブ支持はNATIVE_S2_CONTRIBUTOR_HOLD。",
"総合判定はSUPPORT_HOLD。13×36モデル入力の全体検収、MPSタイル推論、64D重複比較はいずれも未実施。追加学習と追加推論は0。G14の独立境界なしを継承し、景観精度はNOT_TESTED。"],
"G16C_STAGE_GATE"),
("建物・農地筆の10 m支持",[
"既存G7コンテキスト表で、Q1の疎点に使う格子外の10 m IDを実測。H27は117,969 ID、農地筆は122,002 IDが疎点のstride格子外だった。リンク表のID域と観測上の全域被覆は別の記録。",
"保存済み先頭候補は農地筆リンクがなく、近傍を限定して混合候補を順位付けした。選んだ8×8の2窓は結合96中心、共通32中心。派生S2の4セル支持と±9セル近傍、地形56セル支持、Q1のheldout/purgeを選定窓だけで照合した。",
"結合96中心すべてで両地物の30 mコンテキストが元形状と一致した。面積交差が正の中心は建物57、農地筆54。選定範囲の有効形状・ID・折境界を確認し、未リンクを不在値に置き換えていない。",
"固定G10コードで、地物のみを再構成した。結合で建物284、農地筆254の実トークンを得た。共通32中心における地物スロットとマスクはA/B/結合で完全一致。これはモデルへの全入力や埋め込みの一致を示す結果ではない。"],
"G16C_OBJECT_LINKS")]
md=f"# LIT Phase5 G16C ネイティブ寄与と地物コンテキスト\n\n`{run_id}`  /  SUPPORT_HOLD\n"
for title,paras,name in sections:
    md+=f"\n## {title}\n\n"+"\n\n".join(paras)+f"\n\n![{title}]({name}.png)\n"
md+="\n## 再開条件\n\nC11の登録済み生産版または、元グリッド・日付別マスク・寄与セルと重みを派生10 m出力へ紐付ける証跡を確認する。詳細な根拠はSOURCE_LINEAGE.csvとS2_BAND_CONTRIBUTORS.csvに記録した。\n"
put("G16C_REPORT_JA.md",md)
put("README.md",f"""# Phase5 G16C 保存資料

`{run_id}` は候補窓に限定した既存成果の検収。G16AのMPS再現PASSを継承し、C11のネイティブ寄与未検証によりSUPPORT_HOLD。地物単独はPASS、フル入力検収とタイル推論はNOT_RUN。

G16C_RUN_MANIFEST.json、SUPPORT_QA.csv、S2_BAND_CONTRIBUTORS.csv、OBJECT_10M_SUPPORT_QA.csv、SOURCE_LINEAGE.csv、報告と原図を収録。私的窓はMacのrestricted/TILE_SELECTION.jsonに保持。TILE_OVERLAP_QA.csvは推論未実施のため作成していない。
""")
def lines(para,width=42):
    running=""; size=0
    for token in re.findall(r"[A-Za-z0-9_./+–×~,%-]+|.",para):
        n=sum(1 if unicodedata.east_asian_width(ch) in "WF" else .61 for ch in token)
        if running and size+n>width:
            yield running.rstrip()
            running="";size=0
        if running or token.strip():
            running+=token;size+=n
    if running: yield running

with PdfPages(safe/"G16C_REPORT_JA.pdf",metadata={"Title":"LIT Phase5 G16C ネイティブ寄与と地物コンテキスト","Subject":run_id}) as pdf:
    for page,(title,paras,name) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.09,.950,"LIT Phase5 / G16C",fontproperties=font,color=green,fontsize=12)
        fig.text(.09,.91,title,fontproperties=font,color=ink,fontsize=25)
        fig.text(.09,.879,run_id+"  /  2027-01-02",color="#557080",fontsize=9)
        y=.826
        for para in paras:
            for line in lines(para):
                fig.text(.09,y,line,fontproperties=font,fontsize=10.8,color=ink)
                y-=.019
            y-=.017
        assert y>.355,(page,y)
        ax=fig.add_axes([.08,.102,.84,.263])
        ax.imshow(plt.imread(safe/(name+".png")))
        ax.set_axis_off()
        fig.text(.09,.052,"LIT Phase5 / Technical report",color=green,fontsize=8.5)
        fig.text(.91,.052,f"{page} / {len(sections)}",ha="right",color=ink,fontsize=8.5)
        pdf.savefig(fig)
        plt.close(fig)

html=markdown.markdown(md)
image_hashes={}
for _,_,name in sections:
    png=(safe/(name+".png")).read_bytes()
    data=base64.b64encode(png).decode()
    assert sha(base64.b64decode(data,validate=True))==sha(png)
    html=html.replace(f'src="{name}.png"',f'src="data:image/png;base64,{data}"')
    image_hashes[name+".png"]=sha(png)
assert html.count('src="data:image/png;base64,')==2
put("G16C_REPORT_JA.html","""<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT Phase5 G16C</title>
<style>body{margin:0;background:#edf7f5;color:#172f40;font:16px/1.85 system-ui,sans-serif}
main{max-width:830px;margin:auto;background:white;padding:2rem 5vw}h2{color:#137b72}img{width:100%;height:auto}</style>
</head><body><main>"""+html+"</main></body></html>")
put("G16C_VALIDATION_LOG.json",json.dumps(dict(source_receipts_reused=["G16A","G16B"],
      only_local_candidates_evaluated=True,full_model_input_constructed=False,
      private_tile_selection_hash=m["private_selection_sha256"],obj_input_replay=g10["sources"],
      embedded_pngs_sha256=image_hashes,html_browser_display="NOT_VERIFIED",pdf_pages=2),ensure_ascii=False,indent=2))
files=sorted(f for f in safe.iterdir() if f.is_file() and f.name!="SHA256SUMS")
put("SHA256SUMS","\n".join(f"{sha(f.read_bytes())}  {f.name}" for f in files))
archive=root/f"LIT-{run_id}-v0.1.zip"
with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED) as z:
    for f in files+[safe/"SHA256SUMS"]:
        z.write(f,f.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert all(z.read(n)==(safe/n).read_bytes() for n in z.namelist())
archive.with_suffix(".zip.sha256").write_text(f"{sha(archive.read_bytes())}  {archive.name}\n")
print(f"{len(files)+1} safe artifacts, {archive.stat().st_size} archive bytes")
