"""Render aggregate-only G18-2 pre-inference evidence."""
import base64
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import markdown

safe = Path(__file__).resolve().parent
def read(name):
    return json.loads((safe / name).read_text())
def write(name, body):
    (safe / name).write_text(body, encoding="utf-8")

design = read("G18_2_DESIGN_QA.json")
inputs = read("G18_2_INPUT_QA.json")
receipt = read("PRE_REGISTRATION_RECEIPT.json")
lock = read("G18_2_EXECUTION_LOCK.json")
probe = json.loads((safe.parent / "qa/G18_2_MPS_PROBE.json").read_text())
run_id = design["run_id"]
stages = {"G18-2.0": "PASS", "G18-2.A_input": "MODEL_INPUT_PASS",
          "G18-2.A_MPS": "WAITING_FOR_NATIVE_TERMINAL_EXECUTION", "G18-2.B": "NOT_RUN"}
manifest = {
    "run_id": run_id, "fold": "Q3", "arm": "TWO_GROUP_SIMULTANEOUS",
    "stages": stages, "selected_centers": design["selected_centers"],
    "selected_blocks": design["selected_blocks"], "actual_optimizer_updates": 0,
    "actual_model_forward_calls": 0, "actual_embeddings_read": 0,
    "execution": {"design_start": design["start"], "design_end": design["end"],
                  "design_wall_seconds": design["seconds"],
                  "input_accepted": inputs["created"], "input_wall_seconds": inputs["seconds"],
                  "native_environment": "~/miniforge3/envs/lit_p5_mps/bin/python",
                  "sandbox_runtime_probe": probe},
    "preregistration": receipt, "execution_lock": lock,
    "input_qa": inputs, "training_membership_qa": design["actual_membership"],
    "scientific_status": "EXPLORATORY_PREREGISTERED_CROSS_FOLD_REPLICATION_PENDING",
    "independent_boundary": design["independent_boundary"],
    "landscape_accuracy": design["landscape_accuracy"],
    "knowledge_core": "NOT_RUN",
    "archive_readback": "SEPARATE_RECEIPT"
}
write("G18_2_RUN_MANIFEST.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
write("G18_2_ANALYSIS_STATUS.csv", "metric,status,value\n" + "".join(
    f"{metric},NOT_RUN,\n" for metric in (
        "geo_fude_distance_adjusted_rho", "geo_fude_terrain_matched_rho",
        "geo_terrain_rho", "geo_building_rho", "geo_spectral_rho",
        "geo_effective_rank", "geo_pc1_share", "geo_g17_comparison", "knowledge_core_readback")))
font = FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams.update({"svg.fonttype":"path", "pdf.fonttype":42,
                            "axes.spines.top":False, "axes.spines.right":False})
figures = {}
def save(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(safe / f"{name}.{ext}", dpi=130, bbox_inches="tight")
    figures[name] = safe / f"{name}.png"
    plt.close(fig)
fig, ax = plt.subplots(figsize=(7, 2.7), layout="constrained")
for offset, key, label, color in ((-.17, "fude", "Fude2021", "#007d78"),
                                  (.17, "building", "H27", "#bd723a")):
    bars = ax.bar([i + offset for i in range(4)], [b[key] for b in inputs["blocks"]],
                  width=.32, label=label, color=color)
    ax.bar_label(bars, padding=3, fontsize=8)
ax.set(xticks=list(range(4)), xticklabels=[b["block"] for b in inputs["blocks"]],
       ylim=(0, 78), ylabel="Centers with active object slots")
ax.legend(frameon=False, loc="upper left", ncol=2)
save(fig, "G18_2_OBJECT_SUPPORT")
with (safe / "G18_2_BLOCK_SEPARATION.csv").open(newline="") as f:
    pairs = list(csv.DictReader(f))
fig, ax = plt.subplots(figsize=(7, 2.7), layout="constrained")
ax.scatter([int(r["chebyshev_center_distance_m"]) for r in pairs],
           [int(r["terrain_halo_overlap_cells"]) for r in pairs],
           color="#007d78", s=45)
ax.set(xlabel="Minimum Chebyshev center distance (m)",
       ylabel="Shared terrain halo (cells)", ylim=(0, 10000))
ax.grid(axis="y", alpha=.22)
save(fig, "G18_2_TERRAIN_SUPPORT")
sections = [
    ("事前登録と実行状況", [
        "G18-1のQ3候補6,078中心・4,904窓を再確認した。候補地理と有効支持だけで4窓を決定し、選定SHAを地物検査より前に固定した。",
        "4窓の全256中心をQ3訓練時の正規化で13×36に組み立てた。GEO条件では地形枠を保持し、S2近傍とテキストの枠は全中心で遮断した。",
        "全4窓で事前に定めた農地筆の比較可能性を満たした。農地筆の有効枠は241中心、H27建物の有効枠は107中心。未リンク枠は元モデルの入力規則に従い遮断し、地物不存在の証拠には使わない。",
        "CodexのMPS環境ではPyTorch読み込み時にXbyak Error 11が発生した。通常Macターミナル実行待ち。推論・64D閲覧・学習更新はいずれも0。関連係数、有効ランク、PCAは未算出。"
    ], "G18_2_OBJECT_SUPPORT", "図1｜窓別の有効地物枠を持つ中心数（各窓64中心）"),
    ("空間支持と学習履歴", [
        "G17の96中心までの最短チェビシェフ距離は1,620m。新規窓は中心セルを共有せず、窓間の最短は430m。地形56セルの保守的支持は6窓ペアすべてで重なり、共有は1,980〜9,120セル。",
        "G17の96中心すべてがQ3学習側地理マスクに含まれる。保存済みQ3入力とサンプル順を照合すると、実抽出に完全一致したのは1中心、4回。周辺入力の支持共有は別途あり得る。Q2/Q3学習地理マスクの共有は既存値68,278セル。",
        "同じ学習方式の別fold・別地点を対象にした探索。独立した外部試験への一般化は評価対象外。派生10m S2の来歴は継承し、ネイティブ20m寄与の完全復元は実施対象外。",
        "G18-0 HOLD_NO_SEPARATED_TILE、G18-1 SUPPORT_POSSIBLE_PREREG_REQUIRED、G14 INDEPENDENT_REFERENCE_UNAVAILABLE、景観分類精度 NOT_TESTED を継承する。"
    ], "G18_2_TERRAIN_SUPPORT", "図2｜窓間の中心距離と保守的な地形支持の重複"),
    ("固定済み解析計画", [
        "主指標はGEO潜在距離と農地筆幾何の距離帯調整済み順位関連。農地筆支持のある窓内ペアは計7,174組。潜在値取得後は地形差で層化し、距離帯・地形層ごとのペア支持と欠損を示す。",
        "4窓は記述単位とし、空間依存を考慮して窓別の効果方向と範囲を示す。ペア単位の独立性や検定を仮定しない。地形・建物・S2・有効ランク・PCAは副次診断。",
        "G17の参照値である農地筆0.583、地形0.536、建物0.090は選定や閾値に使用していない。地形と農地筆は学習入力由来であり、独立景観の精度を評価する真値はない。",
        "通常Macの固定ランナーは同一重み・入力の照合後に推論し、数値解析を固定する。Knowledge Coreの事後照合は解析の固定後に限る。本報告時点の照合は未実施。"
    ], None, None)
]
readme = f"""# G18-2｜Q3別fold・事前選定再現性試験

Run {run_id}

事前登録と入力QAは完了。通常Mac MPSによる推論と事後解析は未実行。技術報告、事前登録、入力・地物支持QA、固定コードを収録する。

通常Macターミナルからの再開

```bash
/bin/bash "$HOME/LIT/LIT_Phase5_G18_Runs/{run_id}/safe/run_g18_2_native.sh"
```

チェックポイント、座標、入力配列、個別埋め込みはMac閉域で管理する。保存回読は別のレシートに記録する。
"""
write("README.md", readme)
write("G18_2_LIMITATIONS.md", "# G18-2 解釈上の制約\n\n" +
      "\n\n".join(sections[1][1] + sections[2][1][1:]) + "\n")
md = f"# G18-2｜Q3別fold・事前選定再現性試験\n\nRun `{run_id}`\n"
for heading, paras, picture, caption in sections:
    md += "\n## " + heading + "\n\n" + "\n\n".join(paras) + "\n"
    if picture:
        md += f"\n![{caption}]({picture}.png)\n\n{caption}\n"
md += ("\n## 再開と指紋\n\n" + readme[readme.index("通常Macターミナル"):].split("チェックポイント、")[0]
       + f"事前登録 SHA-256 `{design['protocol_sha256']}`\n\n"
       + f"選定 SHA-256 `{design['selection_sha256']}`\n")
write("G18_2_REPORT_JA.md", md)
html = markdown.markdown(md, extensions=["fenced_code"])
for name, image in figures.items():
    data = image.read_bytes()
    html = html.replace(f'src="{name}.png"', 'src="data:image/png;base64,' +
                        base64.b64encode(data).decode() + f'" data-source-sha256="{hashlib.sha256(data).hexdigest()}"')
write("G18_2_REPORT_JA.html", """<!doctype html><html lang="ja"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>G18-2 Q3別fold・事前選定再現性試験</title>
<style>body{margin:0;background:#f0f7f6;color:#173343;font:16px/1.85 system-ui,sans-serif}
main{max-width:800px;margin:3rem auto;padding:2rem 3rem;background:#fff}h1,h2{color:#006960}
h2{border-bottom:1px solid #b9d4ce}img{display:block;width:100%}pre{white-space:pre-wrap}
code{overflow-wrap:anywhere}@media(max-width:660px){main{margin:0;padding:1rem}}</style><main>""" +
    html + "</main></html>\n")
with PdfPages(safe / "G18_2_REPORT_JA.pdf", metadata={"Title":"LIT Phase5 G18-2 Q3別fold", "Subject":run_id}) as pdf:
    for page, (heading, paras, picture, caption) in enumerate(sections, 1):
        fig = plt.figure(figsize=(8.27, 11.69))
        fig.text(.09, .952, "LIT Phase5  /  G18-2", color="#007d78", fontsize=12)
        fig.text(.09, .902, heading, fontproperties=font, fontsize=24, color="#173343")
        fig.text(.09, .875, run_id, fontsize=9, color="#456676")
        y = .825
        for para in paras:
            line = ""
            measure = 0
            for ch in para:
                size = 1 if ord(ch) < 128 else 2
                if measure + size > 72:
                    fig.text(.09, y, line, fontproperties=font, fontsize=10.6, color="#173343")
                    y -= .022
                    line, measure = "", 0
                line += ch
                measure += size
            fig.text(.09, y, line, fontproperties=font, fontsize=10.6, color="#173343")
            y -= .042
        if picture:
            ax = fig.add_axes([.09, .155, .82, .27])
            ax.imshow(plt.imread(figures[picture])); ax.axis("off")
            fig.text(.09, .135, caption, fontproperties=font, fontsize=10, color="#173343")
        fig.text(.09,.055,"LIT Phase5 / Technical report",color="#007d78",fontsize=9)
        fig.text(.91,.055,f"{page} / 3",ha="right",fontsize=9)
        pdf.savefig(fig)
        plt.close(fig)
