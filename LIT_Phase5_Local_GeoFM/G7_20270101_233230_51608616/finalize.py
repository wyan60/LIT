"""Verify restricted bytes in place and build the source-safe G7 evidence package."""
import base64
import csv
from datetime import datetime
from hashlib import sha256
from html import escape
import importlib.metadata as metadata
import json
from pathlib import Path
import platform
import re
import sys
import textwrap
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import numpy as np
import pyarrow.parquet as pq
import rasterio

from prepare import BLUEPRINT, FUDE, H27, PLATEAU, RIGHTS, SPECTRAL, TERRAIN, THERMAL, write_csv, write_json

root = Path(sys.argv[1]).resolve()
safe, private = root/"safe", root/"restricted"
package = "LIT-" + root.name + "-v0.1"


def read(name):
    return json.loads((safe/name).read_text())


def file_info(path):
    return dict(bytes=path.stat().st_size, sha256=sha256(path.read_bytes()).hexdigest())


def readback():
    checked = {}
    for source, (_, indices, _, _) in BLUEPRINT.items():
        path = private/(source+".npz")
        with np.load(path, allow_pickle=False) as f:
            assert f["valid"].shape == f["values"].shape == f["source_weights"].shape
            assert np.array_equal(np.isfinite(f["values"]), f["valid"])
            assert np.all(f["source_weights"][f["valid"]] > 0)
            assert np.count_nonzero(f["valid"].all(0)) == natural["groups"][source]["all_band_valid"]
            assert sha256(f["valid"].tobytes()).hexdigest() == natural["groups"][source]["mask_sha256"]
            assert f["valid"].shape[0] == len(indices) and np.array_equal(f["ids"].ravel(), np.arange(f["ids"].size))
        checked[path.name] = file_info(path)
    path = private/"terrain_folds.npz"
    with np.load(path, allow_pickle=False) as f:
        for masks, fold in zip(f["splits"],natural["folds"]):
            assert list(masks.sum(axis=(1,2))) == [fold[k] for k in ("train","heldout","purge")]
            assert sha256(masks.tobytes()).hexdigest() == fold["sha256"]
    checked[path.name] = file_info(path)
    for source, result in objects["qa"].items():
        for suffix, key in (("_candidate","rows"),("_anchor_area","area_links"),("_anchor_context","context_links_30m")):
            path = private/(source+suffix+".parquet")
            f = pq.ParquetFile(path)
            assert f.metadata.num_rows == result[key]
            if suffix != "_candidate":
                indices = f.read(columns=["object_index", "anchor_id"])
                oi = indices["object_index"].to_numpy()
                ai = indices["anchor_id"].to_numpy()
                assert oi.min() >= 0 and oi.max() < result["rows"]
                assert ai.min() >= 0 and ai.max() < 402*431
            checked[path.name] = file_info(path)
    path = private/"building_provisional_overlaps.parquet"
    assert pq.ParquetFile(path).metadata.num_rows == objects["overlap"]["pairs"]
    checked[path.name] = file_info(path)
    write_json(private/"G7_RESTRICTED_OUTPUT_MANIFEST.json", dict(run_id=root.name, artifacts=checked))
    return dict(files=len(checked), bytes=sum(v["bytes"] for v in checked.values()),
                private_manifest_sha256=file_info(private/"G7_RESTRICTED_OUTPUT_MANIFEST.json")["sha256"],
                verification="LOCAL_READBACK_PASS",
                locator="Mac isolated run directory / restricted / G7_RESTRICTED_OUTPUT_MANIFEST.json")


def make_figures():
    plt.rcParams.update({"font.size":10, "axes.spines.top":False, "axes.spines.right":False, "svg.fonttype":"path"})
    fig, axes = plt.subplots(1,2,figsize=(9,3.0))
    axes[0].bar(["Physical13", "S2 2017"], [natural["groups"][x]["all_band_valid"] for x in (TERRAIN,SPECTRAL)], color=["#196a64","#439a93"])
    axes[1].bar(["LST 2016-17"], [natural["groups"][THERMAL]["all_band_valid"]],color="#b85c2b")
    for ax, title, limit in zip(axes,["10 m stored grid","100 m native grid"],[402*431,44*41]):
        ax.set_title(title,loc="left",fontweight="bold")
        ax.set_ylim(0,limit*1.18)
        ax.axhline(limit,color="#8796a3",ls="--",lw=1,label="Grid cells")
        ax.bar_label(ax.containers[0],fmt="{:,.0f}",padding=3)
    axes[0].set_ylabel("All selected bands valid")
    axes[1].legend(frameon=False,loc="lower right")
    save_figure(fig,"G7_NATURAL_COUNTS")

    fig, ax = plt.subplots(figsize=(9,3.0))
    matched = objects["overlap"]["plateau_with_overlap"]
    unmatched = objects["overlap"]["plateau_without_positive_overlap"]
    for y, n, label, color in [(1,matched,"Positive-area overlap","#196a64"),(0,unmatched,"No positive-area overlap","#b85c2b")]:
        bar = ax.barh(y,n,color=color,height=.56)
        ax.bar_label(bar,fmt="{:,.0f}",padding=6)
    ax.set_yticks([0,1],["No positive-area overlap","Positive-area overlap"])
    ax.set_xlim(0,14500)
    ax.set_xlabel("Valid PLATEAU polygons (provisional overlap against H27)")
    ax.set_title("Overlap does not establish building identity",loc="left",fontweight="bold")
    save_figure(fig,"G7_OBJECT_OVERLAP")

    fig, axes = plt.subplots(1,2,figsize=(9,3.0))
    for ax, regime, title in zip(axes,["within_heldout_window","blind_heldout_region"],
                                ["Visible held-out window","Blind held-out region"]):
        rows = [r for r in comparison if r["regime"] == regime]
        vals = [float(rows[0][k]) for k in ("no_learning_mse","model_mse")] + [float(rows[1]["model_mse"])]
        bars = ax.bar(["Baseline","Staged","Simultaneous"],vals,color=["#8796a3","#196a64","#b85c2b"])
        ax.bar_label(bars,fmt="%.4f",padding=4,fontsize=9)
        ax.set_ylim(0,max(vals)*1.22)
        ax.set_title(title,loc="left",fontweight="bold")
        ax.set_ylabel("MSE")
    save_figure(fig,"G7_SIMULATED_COMPARISON")


def save_figure(fig,name):
    fig.tight_layout(pad=1.4)
    for ext in ("png","svg"):
        fig.savefig(safe/(name+"."+ext),dpi=135,facecolor="white")
    plt.close(fig)


natural = read("G7_NATURAL_INPUT_CONTRACT.json")
objects = read("G7_BUILDING_AND_PARCEL_TOKEN_CONTRACT.json")
text_contract = read("G7_TEXT_SUPPORT_CONTRACT.json")
fixture = read("G7_FIXTURE_QA.json")
with (safe/"G7_SYNTHETIC_COMPARISON.csv").open() as handle:
    comparison = list(csv.DictReader(handle))
with (safe/"G7_RUNTIME_METRICS.csv").open() as handle:
    runtime = list(csv.DictReader(handle))
assert all(row["exit_code"] == "0" for row in runtime)
assert len(comparison) == 4 and all(float(row["model_mse"]) > float(row["no_learning_mse"]) for row in comparison)
checked = readback()
gates = {
    "A": {"technical":"PASS", "decision":RIGHTS, "scope":"3 local raster candidates, masks/epoch/support, terrain-only fold masks; no multimodal fit",
          "exclusions":"PC1–PC3, missing/nonfinite; exact Physical13 band semantics still unverified"},
    "B": {"technical":"PASS_WITH_EXCLUSIONS", "decision":RIGHTS, "scope":"One building group with H27 or PLATEAU ablation; geometry-only parcels",
          "exclusions":"18 invalid/empty geometries, no definitive match or double counting; H27 repeated original IDs use unique feature_uid"},
    "C": {"technical":"SIMULATED_CONTRACT_PASS", "decision":RIGHTS, "scope":"Metadata and placeholder only",
          "exclusions":"No real content encoder, original text, or hard assignment of broad support"},
    "D": {"technical":"SIMULATED_COMPARISON_PASS", "decision":RIGHTS, "real_pilot":"NOT_RUN",
          "real_optimizer_updates":0, "synthetic_optimizer_updates":120}
}
write_json(safe/"G7_GATE_A_B_C_D.json", dict(run_id=root.name, gates=gates))
decisions = [
    ("A","Physical13","Exact 13-band mapping/native support, DEM source epoch and clearance for this training purpose"),
    ("A","S2 2017","License/admission for stored TOA and 20m support; propagation of seasonal and mask limitations"),
    ("A","LST 2016–17","License/admission for separate 100m relative LST group, temporal coverage limitations"),
    ("B","H27 2015 + PLATEAU 2025","Purpose-specific rights; height/floors/usage ablation and survey epoch; common lineage"),
    ("B","Fude2021","Rights/admission for geometry-only use, 2020 preparation versus 2021 publication"),
    ("C","Survey TXT/XLS","Private text/points, 1748 versus 1661 rows, assigned date, processing and purpose-specific rights"),
    ("C","Lexical register","49 terms/16 series; confirm denominator, scope/rights, encoder admission"),
    ("C","Y06","Source and web publication status; route/region scope and event validity, original text rights"),
    ("D","Multimodal pilot","Written per-source rights and scientific admission, approved text encoder, fold support isolation and restricted checkpoint location"),
    ("D","Research release","Separate publication authorization for real sources, data and weights"),
]
write_csv(safe/"G7_UNRESOLVED_DECISIONS.csv", [dict(gate=g, source=s, required=d,status=RIGHTS) for g,s,d in decisions])

titles = ["G7-1 自然系入力", "G7-2 建物・農地筆", "G7-3 文字資料と G7-4 合成比較"]
figs = ["G7_NATURAL_COUNTS","G7_OBJECT_OVERLAP","G7_SIMULATED_COMPARISON"]
sections = [
    [
        "Phase2 の既存 ENV コピーを読み取り専用で使用。G4 の対象9ファイルの記録済み SHA-256 と G5 の検収を継承した。P5-03 の別 TIFF との画素同一性は未検証。",
        "Physical13 13バンド、S2 10バンド、100 m LST 2バンドを保存。全選択バンド有効はそれぞれ 163,898、168,021、1,640 セル。10 m 群は同一アンカー、LST は独立した100 m 格子。",
        "値、GDAL マスク、既存マスク重みを突き合わせ、非有限値と NoData を除外した。正当なゼロを保持し、S2 の PC1–PC3 を除外した。S2 20 m 観測の10 m 出力と LST の100 m 支持を来歴に明記した。",
        "2017年 S2 L1C TOA は C11 の15日以上と Cloud Score+ 条件を継承。季節均衡は先行感度分析。LST 2016–17 の夏冬相対値は観測日偏りを含む。Physical13 は順序照合済みの b1–b13 で保持。各バンドの名前・支持と DEM 観測年は保留。",
        "Physical13 の4象限で 32セルの除外帯を検証。訓練可能だった共通有効セルは各 108,237–109,911。後続の複合入力には、元の支持範囲単位で越境を遮断する別途の検証が必要。",
    ],
    [
        "H27 2015 建物 18,071件中18,061件、藤沢部分収録 PLATEAU 17,142件中17,134件、農地筆6,138件中6,138件の有効形状を使用。18件の不正・空形状を除外。",
        "正面積の重複13,313組を暫定記録。うち IoU 0.5以上は11,766組。H27 の元IDに重複分488件があり、行の再追跡には既存の一意な feature_uid を使用。",
        "H27 と PLATEAU の共通調査系譜を継承し、建物グループは H27 基準または PLATEAU 代替の一方を使う。欠落範囲は未観測。未対応 PLATEAU 4,448件を別実体とは判定しない。",
        "PLATEAU 高さ17,007、地上階数12,472、用途コード17,142件を確認。屋根縁は地上輪郭と異なり、2025は製品年度。農地筆は2021公表／2020調製を記録し、特徴は形状のみ。",
        "10 m セルと有効ポリゴンの正面積交差、セル中心から30 m以内の文脈を逆参照可能に保存。接触のみは面積配分から除外。Morphology24 と H27 土地利用ラベルは入力範囲外。",
    ],
    [
        "文字資料はメタデータ契約を作成。私的 TXT 1,748行、XLS 1,661行、49語／16系列、Y06 の2イベント・12主張は既存記録の件数。2006-06-30 は付与日。語彙の分母と Y06 の Web 公開日は不明。",
        "点・面・経路・地域・不明の合成試験5件に合格。面・経路・地域のセル固定、時点欠損、非合成入力の否定5件を拒否した。原文、座標、外部言語モデルの入力は0件。",
        "合成64D Transformer は2層・4ヘッド。共通シード42、バッチ16、同一サンプラー、各60更新。96訓練窓・32除外・64保留窓。並べ替え最大差 9.54e-7、保留値摂動の隔離試験を通過。",
        "見える保留窓は段階0.00301／同時0.00463／比較基準0.00200。盲検地域は段階0.60418／同時0.57876／比較基準0.52706。両方式とも両評価で無学習基準を下回った。盲検は学習時と入力可用性が異なる。",
        "先行T0の17モデル・2,720更新では可視窓平均を上回らなかった。G7の実データ学習は0更新。研究上の性能や採否は未判定。実データの科学・権利承認が揃うまで Gate D は HOLD。",
    ],
]
summary = f"Run {root.name} | 2027-01-01 JST | 技術候補・科学採用 HOLD"
platform_note = "lit_p5_mps の PyTorch 読込が Xbyak error 11 で異常終了。G7-4 は既設 Anaconda PyTorch 2.2.2 の CPU で実行。G7-2 は既設 lit の Shapely を使用。指定ホーム直下への書込が拒否されたため、隔離ワークスペースの非公開領域に保存。"
times = " / ".join(f'{r["stage"]} {float(r["seconds"]):.2f}秒' for r in runtime)
source_links = [
    ("正式指示書","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G7_OVERNIGHT_AGENT_HANDOFF_RUNBOOK_20270101.md"),
    ("C11/C12 再利用根拠","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md"),
    ("文字入力の先行記録","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-03_G1_HETEROGENEOUS_TOKEN_INTAKE_20270101.md"),
    ("空間ブロックの先行記録","https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-03_G2_CONTIGUOUS_CV_20270101.md"),
]
local_note = f"非公開計算原本 {checked['files']} ファイル・{checked['bytes']:,} bytes。制限付きの run 内 restricted/ に格納。ローカル manifest の SHA-256 は G7_RUN_MANIFEST.json 参照。"
make_figures()
md = ["# LIT Phase5 G7 実行報告",summary,platform_note,times,local_note]
body = ["<h1>LIT Phase5 G7 実行報告</h1>"] + [f"<p>{escape(t)}</p>" for t in md[1:]]
for title, paragraphs, figure in zip(titles,sections,figs):
    img = (safe/(figure+".png")).read_bytes()
    image = base64.b64encode(img).decode()
    md.extend(["## "+title,*paragraphs,f"![{figure}]({figure}.png)"])
    body.extend([f"<section><h2>{escape(title)}</h2>",*(f"<p>{escape(p)}</p>" for p in paragraphs),
                 f'<img src="data:image/png;base64,{image}" alt="{figure}" data-sha256="{sha256(img).hexdigest()}"></section>'])
md.extend(["## 判断待ち","| Gate | Source | Required |","|---|---|---|",*(f"| {g} | {s} | {d} |" for g,s,d in decisions),
           "## 参照",*(f"- [{t}]({u})" for t,u in source_links)])
body.extend(["<h2>判断待ち</h2><ul>",*(f"<li>{g} {escape(s)} / {escape(d)}</li>" for g,s,d in decisions),"</ul><h2>参照</h2><ul>",
             *(f'<li><a href="{u}">{escape(t)}</a></li>' for t,u in source_links),"</ul>"])
(safe/"G7_REPORT_JA.md").write_text("\n\n".join(md).replace("|\n\n|","|\n|")+"\n")
html = '<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>LIT Phase5 G7</title><style>body{max-width:880px;margin:3rem auto;padding:0 1.3em;font:17px/1.75 system-ui,sans-serif;color:#132a3a}h1,h2{line-height:1.3}h2{border-top:1px solid #b8cbc9;padding-top:1em}img{display:block;width:100%;height:auto}a{color:#12645c}li{margin:0.5em 0}</style><main>'+"\n".join(body)+'</main></html>'
(safe/"G7_REPORT_JA.html").write_text(html)
matches = re.findall(r'data:image/png;base64,([^"]+)" alt="([^"]+)" data-sha256="([^"]+)"',html)
assert len(matches) == 3 and all(sha256(base64.b64decode(b64)).hexdigest() == expect == file_info(safe/(n+".png"))["sha256"] for b64,n,expect in matches)

font_file = next(Path("/System/Library/Fonts").glob("*W3.ttc"))
jp = FontProperties(fname=str(font_file))
matplotlib.rcParams["pdf.fonttype"] = 42
pdf = safe/"G7_REPORT_JA.pdf"
with PdfPages(pdf,metadata={"Title":"LIT Phase5 G7 実行報告", "Subject":root.name}) as pages:
    for i,(title,paragraphs,figure) in enumerate(zip(titles,sections,figs)):
        fig = plt.figure(figsize=(8.27,11.69),facecolor="white")
        fig.text(.085,.925,"LIT Phase5  /  G7",fontsize=11,color="#196a64",weight="bold")
        fig.text(.085,.878,title,fontproperties=jp,fontsize=22,color="#132a3a")
        fig.text(.085,.840,summary,fontproperties=jp,fontsize=9.3,color="#344d5f")
        y = .792
        for p in paragraphs:
            for line in textwrap.wrap(p,width=53,break_long_words=True,break_on_hyphens=False):
                fig.text(.085,y,line,fontsize=10.2,fontproperties=jp,color="#132a3a")
                y -= .022
            y -= .012
        ax = fig.add_axes([.06,.205,.88,.25])
        ax.imshow(plt.imread(safe/(figure+".png")))
        ax.axis("off")
        details = [times, local_note] if i == 0 else ([platform_note] if i == 2 else ["原本・行ID・座標は Mac の制限付き保存領域で管理。"])
        y = .175
        for p in details:
            for line in textwrap.wrap(p,width=68,break_long_words=True,break_on_hyphens=False):
                fig.text(.085,y,line,fontsize=8.4,fontproperties=jp,color="#344d5f")
                y -= .017
        fig.text(.085,.065,"G7 / 技術報告  •  SOURCE-SAFE",fontproperties=jp,fontsize=9,color="#196a64")
        fig.text(.88,.065,f"{i+1} / 3",fontsize=9,color="#344d5f")
        pages.savefig(fig)
        plt.close(fig)

# Dependencies and manifests are source-safe. Full shell log/paths stay within the run.
config = read("RUN_CONFIG.json")
fixture_cfg = read("RUN_CONFIG_FIXTURE.json")
manifest = dict(run_id=root.name, execution_start_jst=config["start_jst"], execution_end_jst=runtime[-1]["end_jst"],
                evidence_packaged_jst=datetime.now().astimezone().isoformat(timespec="seconds"),
                runtime=runtime, process_ids={"intake":config["pid"],"fixture":fixture_cfg["runner_pid"]},
                dependencies={"macos":platform.mac_ver()[0],"arch":platform.machine(),"python":platform.python_version(),
                              "PyTorch":fixture_cfg["torch"],"MPS":False,"rasterio":rasterio.__version__,
                              "GDAL":rasterio.__gdal_version__,"pyarrow":metadata.version("pyarrow"),"Shapely":metadata.version("shapely")},
                configuration_sha256={n:file_info(safe/n)["sha256"] for n in ("RUN_CONFIG.json","RUN_CONFIG_FIXTURE.json")},
                code_commits={"intake":config["code_git_commit"],"fixture":fixture_cfg["code_git_commit"]},
                restricted_output=checked, existing_g4_sources=config["sources"], html_images_verified=3,
                real_optimizer_updates=0, synthetic_optimizer_updates=120,
                inputs={"technical_reference":"LIT-P5-04-G6D-C11-REUSE-001","G4":"LIT-P5-04-G4-MAC-SOURCE-REUSE-001",
                        "G5":"LIT-P5-04-G5-CLOSEOUT-001","DATASET":["LIT-DATA-TER-001","LIT-DATA-H27-004"],
                        "P5-01":"LIT-P5-ADOPTION-20270101-001","text":"LIT-P5-03-G1-FUSION-INPUT-001"},
                source_fold_masks=natural["folds"],
                fixture_split_sha256=fixture["split_sha256"],
                packaging_scope="Safe reports, aggregate data, source evidence fingerprints, code and figures only")
bundle_members = sorted(p for p in safe.iterdir() if p.is_file() and not p.name.startswith(("G7_RUN_MANIFEST","SHA256SUMS","LIT-G7_")))
manifest["artifacts_excluding_manifest_and_package"] = {p.name:file_info(p) for p in bundle_members}
write_json(safe/"G7_RUN_MANIFEST.json",manifest)
bundle_members.append(safe/"G7_RUN_MANIFEST.json")
sums = safe/"SHA256SUMS"
sums.write_text("".join(f'{file_info(p)["sha256"]}  {p.name}\n' for p in bundle_members))
bundle_members.append(sums)
out = root/(package+".zip")
with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
    for member in bundle_members:
        archive.write(member,member.name)
with zipfile.ZipFile(out) as archive:
    assert archive.testzip() is None and set(archive.namelist()) == {p.name for p in bundle_members}
    assert all(sha256(archive.read(p.name)).hexdigest() == file_info(p)["sha256"] for p in bundle_members)
(root/(out.name+".sha256")).write_text(f'{file_info(out)["sha256"]}  {out.name}\n')
print(json.dumps(dict(zip=str(out),**file_info(out),members=len(bundle_members),restricted=checked),ensure_ascii=False))
