"""Build the G16 preflight/HOLD report without loading research arrays."""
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
safe=root/"safe"
proto=json.loads((safe/"G16_PROTOCOL.json").read_text())
receipt=json.loads((root/"qa/G16_SOURCE_INTEGRITY.json").read_text())
probe=json.loads((root/"qa/MPS_PROBE_SUMMARY.json").read_text())
id_run=proto["run_id"]
rows=receipt["assets"]
assets={r["asset"]:r for r in rows}
assert receipt["state"]=="PASS_SELECTED_SOURCE_BYTES" and probe["inferences"]==0
assert not (root/"restricted/native_parity").exists()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def output(name,content):
    (safe/name).write_text(content.rstrip()+"\n")


def writecsv(name, rows):
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with (safe/name).open("w",newline="") as out:
        writer=csv.DictWriter(out,fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


for name,note in [
    ("S2_NATIVE_10M_20M","G7 prepared Sentinel-2 2017 10-band layer; tile source contribution/support and resampling check pending"),
    ("PHYSICAL13_TERRAIN_56_CELL","G7 prepared C11 terrain; verify 56-cell supported window and edge mask only after parity"),
    ("H27_BUILDING_POLYGONS","G7 C11 H27 HOUSE2015 four-city ROI; original geometry, anchor IDs and presence/absence support pending"),
    ("FUDE2021_PARCEL_POLYGONS","G7 C11 Fude2021 four-city ROI; original geometry, contextual intersections and support pending"),
    ("G14_INDEPENDENT_REFERENCE","Independent geographic landscape truth unavailable; retain scientific HOLD"),
]:
    rows.append(dict(asset=name,status="HOLD",check_basis="DEFERRED_UNTIL_PARITY" if not name.startswith("G14") else
                     "INDEPENDENT_REFERENCE_UNAVAILABLE",notes=note))
writecsv("SOURCE_LINEAGE.csv",rows)
writecsv("PARITY_QA.csv",[dict(context=m,fold=proto["chosen_fold"],arm=proto["arm"],archived_n=90,latent_dimensions=64,
                              replay_n=0,max_abs=None,max_relative=None,exact_values=None,exact_rows=None,
                              status="PARITY_HOLD_NO_NATIVE_MPS",atol=proto["parity"]["latent_atol"],
                              rtol=proto["parity"]["latent_rtol"]) for m in proto["contexts"]])
writecsv("SUPPORT_QA.csv",[dict(test=t,status="NOT_RUN_PARITY_GATE",validated_cells=None,note=v) for t,v in [
    ("GRID_AND_FOLD","Confirm CRS/affine, 10m center, same valid fold heldout support; exclude train and purge"),
    ("S2_NATIVE_RESAMPLING","Trace native 10m/20m contributors and G12 ±9 cells offsets; holes cannot become observed zero"),
    ("TERRAIN_56_CELL","Require full inherited conservative terrain receptive envelope"),
    ("BUILDING_PARCEL","Validate polygons, source IDs, 30m associations, valid observation flags and spatial support"),
    ("MISSINGNESS_AND_TIME","Separate observed no-object, numeric zero, unknown absence and unsupported cell; keep source years"),
]])
writecsv("TILE_OVERLAP_QA.csv",[dict(comparison="TILE_A_VS_TILE_B",status="NOT_RUN_PARITY_GATE",n_overlap=None,
                                  max_abs=None,median_abs=None,cosine_distance=None,excluded_cells=None),
                              dict(comparison="TILES_VS_UNION_IF_FEASIBLE",status="NOT_RUN_PARITY_GATE",n_overlap=None,
                                   max_abs=None,median_abs=None,cosine_distance=None,excluded_cells=None)])
manifest=dict(run_id=id_run,start=json.loads((safe/"G16_PROTOCOL_RECEIPT.json").read_text())["fixed_at"],
              evidence_finished=receipt["finished"],recorded_at=datetime.now().astimezone().isoformat(),
              source_stage="PASS_SELECTED_SOURCE_BYTES",technical_status="PARITY_HOLD",
              native_runtime_status="WAITING_FOR_NATIVE_TERMINAL_EXECUTION",
              tile_selection="NOT_RUN",support_qa="NOT_RUN",tile_inference="NOT_RUN",
              scientific_status="SCIENTIFIC_HOLD_INDEPENDENT_REFERENCE_UNAVAILABLE",
              landscape_accuracy="NOT_TESTED",archive_state="LOCAL_BUILD_THEN_REMOTE_READBACK",
              fold="Q1",arm="TWO_GROUP_SIMULTANEOUS",seed=42,checkpoint_sha256=assets["checkpoint_one_arm"]["sha256"],
              normalizer_sha256=assets["train_only_normalizer_ymean_yscale_tmean_tscale"]["sha256"],
              input_sha256=assets["prepared_fold_input"]["sha256"],
              mask_sha256=assets["g7_selected_q1_train_test_purge"]["sha256"],
              archived_heldout_npz_sha256=assets["archived_heldout_npz"]["sha256"],
              heldout_n=90,numeric_tolerances=proto["parity"],prospective_tile_tolerances=proto["future_tile_overlap"],
              source_integrity_rows=32,source_integrity_seconds=receipt["seconds"],
              execution_environment=dict(host="Mac arm64",agent_runtime="Codex sandbox",mps_executed=False,
                                         expected_native_torch=proto["expected_torch"],probe=probe),
              new_optimizer_updates=0,heldout_inference_calls=0,private_tile_cells_inferred=0,
              no_tiles_selected=True,excluded_tiles_or_cells=None,
              checkpoint_byte_hash_computed=True,checkpoint_deserialized=False,per_anchor_values_exported=False,
              frozen_protocol_sha256=receipt["protocol_sha256"])
output("G16_RUN_MANIFEST.json",json.dumps(manifest,ensure_ascii=False,indent=2))
output("G16_VALIDATION_LOG.json",json.dumps(dict(source_same_byte_rows=32,synthetic_numeric_fixtures_pass=4,
       static_shell_syntax_pass=True,native_guard_exit=78,probe=probe,no_native_parity_output=True,
       html_browser_display="NOT_VERIFIED"),indent=2))

output("README.md",f"""# Phase5 G16 保存成果

`{id_run}` — PARITY_HOLD。

通常のMacターミナルで `/bin/bash "/Users/w.yan16/LIT/LIT_Phase5_G16_Runs/{id_run}/safe/run_g16_native.sh"` を実行すると、Q1の同時投入モデル1本で保存済み保留点を照合する。ファイルの実バイトを再確認し、MPS・版・既存マスクの条件が揃った場合だけ、3条件の再推論を実施する。出力先は同じrunの `restricted/native_parity/`。新規学習は含まれない。タイルの選定と実行には手順2の結果が必要。

コード、事前固定許容差、来歴、未実施のQA表、技術報告を収録。ZIPにはモデル重み、入力原本、行列座標、点単位の結果を含めない。
""".replace("/Users/w.yan16/LIT/", "$HOME/LIT/"))

ink="#162d3d"; accent="#0b746c"
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
mpl.rcParams.update({"svg.fonttype":"path","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False})
def figsave(fig,name):
    for ext in ("png","svg"):
        fig.savefig(safe/(name+"."+ext),dpi=120,facecolor="white")
    plt.close(fig)

def gate():
    fig,ax=plt.subplots(figsize=(7.6,2.1))
    ax.axis("off")
    cells=[("1. Source","Byte readback PASS","#dcefe8"),("2. Replay","MPS runtime HOLD","#f9e3c8"),
           ("3–4. Grid & support","Not run","#eaf0f4"),("5. Overlap","Not run","#eaf0f4")]
    for i,(title,state,color) in enumerate(cells):
        x=.01+i*.247
        ax.add_patch(FancyBboxPatch((x,.25),.228,.5,boxstyle="round,pad=.008,rounding_size=.02",
                                   facecolor=color,linewidth=0,transform=ax.transAxes))
        ax.text(x+.018,.57,title,color=ink,weight="bold",fontsize=10,transform=ax.transAxes)
        ax.text(x+.018,.41,state,color=ink,fontsize=9,transform=ax.transAxes)
    fig.subplots_adjust(left=.014,right=.99,bottom=0,top=1)
    figsave(fig,"G16_STAGE_GATE")


def support():
    fig,ax=plt.subplots(figsize=(7.6,3.2))
    keys=["checkpoint_one_arm","prepared_fold_input","archived_heldout_npz","g7_bound_fold_masks"]
    labels=["One checkpoint","Prepared fold NPZ","Saved heldout NPZ","Fold masks NPZ"]
    values=[assets[k]["bytes"]/1000 for k in keys]
    bars=ax.barh(labels,values,color=["#168476","#448b99","#bc7c43","#61748b"])
    ax.bar_label(bars, labels=[f"{assets[k]['bytes']:,} B" for k in keys],padding=6,fontsize=9)
    ax.set_xlim(0,max(values)*1.28)
    ax.invert_yaxis()
    ax.set_xlabel("Read-only file size (kB)")
    ax.set_title("Selected archived artifacts | actual bytes read",loc="left",weight="bold")
    ax.set_axisbelow(True)
    ax.grid(axis="x",alpha=.23)
    fig.tight_layout()
    figsave(fig,"G16_BYTE_READBACK")

support()
gate()
sections=[
("原本指紋の検収",[
"対象をG12 Q1の二群同時投入モデル1本に固定した。G15、G13、G14およびG12の登録記録を選択参照。G14の独立参照なしを継承した。",
"チェックポイント291,721 B、準備済み入力171,094 B、G7 foldマスク19,100 Bを実際に読み、SHA-256と既存の期待サイズに一致した。正規化の埋込値184 B、選定foldの空間マスク、前処理コードとG12の設定も登録済み指紋に一致した。",
"保留点アーカイブ70,140 BのSHA-256は今回採取した。元のバイトSHAは選択参照した記録に見当たらず、新規指紋として区別した。保留90点の位置・順序・観測配列の一致と、3条件の埋込・予測の形状および有限性を確認した。",
"元のトークン順序とG12のマスク関数を読取り専用で利用。source availability、GEO、可視、全入力遮断マスクを指紋化した。32件の内訳と照合基準はSOURCE_LINEAGE.csvに収録した。"],"G16_BYTE_READBACK"),
("ネイティブ再現ゲート",[
"Codex制限環境のlit_p5_mpsでPyTorchのimportがXbyak Error 11で終了（終了値134）。MPS利用確認・モデルのデシリアライズ・保留点の再推論には到達しなかった。追加学習と推論は0。差分値と完全一致件数は未測定。",
"許容差は実測前に固定した。64Dの各成分は atol 2×10⁻⁵、rtol 2×10⁻⁵。逆正規化後の予測は atol 2×10⁻⁶、rtol 2×10⁻⁵。通常のMacターミナル用ランナーは元の16点バッチ・マスク・重みを用い、3条件すべての数値照合を実施する。",
"技術状態はPARITY_HOLD。タイル選定・10 m推論・重複比較・ネイティブ支持の検証はNOT_RUN。除外セル数も未測定。再現PASS後にのみ、halo、元画素の支持、fold/purge、地形56セル、建物・筆形状、欠損を確認する。",
"科学的状態はSCIENTIFIC_HOLD。景観分類精度はNOT_TESTED。Mac閉域に元座標・重み・点単位配列を保持した。通常のMacターミナルで実行する手順はREADMEに収録した。"],"G16_STAGE_GATE")]
md=f"# LIT Phase5 G16 ネイティブ小タイル検収\n\n`{id_run}`  /  PARITY_HOLD\n"
for title, paragraphs, name in sections:
    md+=f"\n## {title}\n\n"+"\n\n".join(paragraphs)+f"\n\n![{title}]({name}.png)\n"
output("G16_REPORT_JA.md",md)

def text_lines(paragraph,width=42):
    s="";n=0
    for token in re.findall(r"[A-Za-z0-9_./+–~,%-]+|.",paragraph):
        w=sum(1 if unicodedata.east_asian_width(c) in "WF" else .61 for c in token)
        if s and n+w>width:
            yield s.rstrip()
            s="";n=0
        if s or token.strip():
            s+=token;n+=w
    if s: yield s

with PdfPages(safe/"G16_REPORT_JA.pdf",metadata={"Title":"LIT Phase5 G16 小タイル検収の再現ゲート","Subject":id_run}) as pdf:
    for page,(title,paragraphs,name) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.09,.948,"LIT Phase5 / G16",fontproperties=font,color=accent,fontsize=12)
        fig.text(.09,.906,title,fontproperties=font,color=ink,fontsize=26)
        fig.text(.09,.874,id_run+"  /  2027-01-02",color="#496786",fontsize=9)
        y=.827
        for paragraph in paragraphs:
            for line in text_lines(paragraph):
                fig.text(.09,y,line,fontproperties=font,color=ink,fontsize=11)
                y-=.019
            y-=.019
        assert y>.35,(page,y)
        ax=fig.add_axes([.08,.115,.84,.263])
        ax.imshow(plt.imread(safe/(name+".png")))
        ax.set_axis_off()
        fig.text(.09,.054,"LIT Phase5 / Technical report",color=accent,fontsize=8.5)
        fig.text(.91,.054,f"{page} / {len(sections)}",ha="right",color=ink,fontsize=8.5)
        pdf.savefig(fig)
        plt.close(fig)

html=markdown.markdown(md)
for _,_,name in sections:
    b=(safe/(name+".png")).read_bytes()
    d=base64.b64encode(b).decode()
    assert sha(base64.b64decode(d,validate=True))==sha(b)
    html=html.replace(f'src="{name}.png"',f'src="data:image/png;base64,{d}"')
assert html.count('src="data:image/png;base64,')==2
output("G16_REPORT_JA.html","""<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT Phase5 G16</title>
<style>body{margin:0;background:#edf7f5;color:#162d3d;font:16px/1.85 system-ui,sans-serif}
main{max-width:820px;margin:auto;background:white;padding:2rem 5vw}h2{color:#0b746c}img{width:100%;height:auto}</style>
</head><body><main>"""+html+"</main></body></html>")
paths=sorted(f for f in safe.iterdir() if f.is_file() and f.name!="SHA256SUMS")
output("SHA256SUMS","\n".join(f"{sha(f.read_bytes())}  {f.name}" for f in paths))
bundle=root/f"LIT-{id_run}-v0.1.zip"
with zipfile.ZipFile(bundle,"w",zipfile.ZIP_DEFLATED) as z:
    for f in paths+[safe/"SHA256SUMS"]:
        z.write(f,f.name)
with zipfile.ZipFile(bundle) as z:
    assert z.testzip() is None
    assert all(z.read(name)==(safe/name).read_bytes() for name in z.namelist())
bundle.with_suffix(".zip.sha256").write_text(f"{sha(bundle.read_bytes())}  {bundle.name}\n")
print(f"{len(paths)+1} artifacts packaged and byte checked, ZIP {bundle.stat().st_size} bytes")
