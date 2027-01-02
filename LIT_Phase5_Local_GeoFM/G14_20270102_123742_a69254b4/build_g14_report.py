import base64
import csv
import hashlib
import json
import os
import sys
import re
import unicodedata
import zipfile
from pathlib import Path

import markdown
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch

os.umask(0o077)
root = Path(sys.argv[1])
safe = root / "safe"
manifest = json.loads((safe / "G14_RUN_MANIFEST.json").read_text())
run_id = manifest["run_id"]
font = FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
ink, teal, gray = "#142d3d", "#087c73", "#4c6273"
mpl.rcParams.update({"svg.fonttype": "path", "pdf.fonttype": 42, "axes.spines.top": False,
                     "axes.spines.right": False})


def digest(data):
    return hashlib.sha256(data).hexdigest()


def put(name, content):
    (safe / name).write_text(content + ("" if content.endswith("\n") else "\n"))


def plot_files(fig, name):
    for suffix in (".png", ".svg"):
        fig.savefig(safe / (name + suffix), dpi=125, facecolor="white")
    plt.close(fig)


def coverage_figure():
    fig, ax = plt.subplots(figsize=(7.2, 3.15))
    groups = ["LU_1954_CLIP", "LU_2000_CLIP", "LEGACY_YATO_EIGHT"]
    colors = [teal, "#79aba5", "#c07937"]
    xs = [0, 1, 2]
    for index, (key, color) in enumerate(zip(groups, colors)):
        counts = manifest["geometry_readback"]["geometry"][key]["fold_points_covered_by_valid_geometry"]
        offset = (index - 1) * .24
        bars = ax.bar([v + offset for v in xs], list(counts.values()), width=.21, color=color, label=key)
        ax.bar_label(bars, padding=2, color=ink, fontsize=9)
    ax.set_xticks(xs, ["Q1 / 90", "Q2 / 84", "Q3 / 90"])
    ax.set_ylim(0, 69)
    ax.set_ylabel("Covered heldout anchors")
    ax.set_title("Existing polygons | footprint coverage only", loc="left", weight="bold", color=ink)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=.22)
    ax.legend(loc="upper right", frameon=False, fontsize=7, ncols=3)
    fig.tight_layout()
    plot_files(fig, "G14_COVERAGE")


def decision_figure():
    fig, ax = plt.subplots(figsize=(7.2, 2.0))
    ax.set_axis_off()
    cards = [(0.01, "A  Reviewed", "11 candidate lines", "#dfeee9"),
             (0.26, "Admission gate", "0 qualified sources", "#f9e8cf"),
             (0.51, "B  Not run", "Protocol not locked", "#eaf0f4"),
             (0.76, "C  Not run", "Pairs and effects: N/A", "#eaf0f4")]
    for x, title, note, bg in cards:
        ax.add_patch(FancyBboxPatch((x, .22), .225, .55, boxstyle="round,pad=0.006,rounding_size=0.02",
                                   transform=ax.transAxes, facecolor=bg, linewidth=0))
        ax.text(x+.015, .56, title, weight="bold", fontsize=10, color=ink, transform=ax.transAxes)
        ax.text(x+.015, .42, note, fontsize=8, color=gray, transform=ax.transAxes)
    fig.subplots_adjust(left=.015, right=.995, bottom=0, top=1)
    plot_files(fig, "G14_ADMISSION_FLOW")


sections = [
("独立参照の判定", [
"既存のC11/C12資料とMaster Catalog・Driveの関連記録を絞って確認した。11候補を棚卸しし、今回の景観境界の条件を満たす原本は0件だった。判定は INDEPENDENT_REFERENCE_UNAVAILABLE。",
"1954年と2000年の土地利用クリップは実在する。ローカルの既存GISから有効ポリゴン1,324件と6,334件を確認し、両版ともG13の保留点を138/264点覆った。地図の時点は2017年S2より63年、17年前。原図縮尺・境界位置誤差は未検収で、H12は細分類の意味も保留。",
"旧谷戸GISの変換済みポリゴン8件は80/264点を覆った。既存調査の内外枠と同じ境界かを確認できず、線の作成時点・絶対位置精度も未確定。位置合わせ済み2006年図の約10 mは市町境界との登録残差で、谷戸線の測量精度には使えない。",
"図は既存ポリゴンに含まれる点数。保留点または元資料の座標を含まず、景観境界や両側ペアの被覆を示すものではない。"],
"G14_COVERAGE"),
("比較結果と再開条件", [
"C11のAE区分はモデル由来。C12の谷戸候補はDEM・TPI・傾斜の探索閾値由来で、G12のPhysical13と共通の地形情報を持つ。2015年H27土地利用は同じ行政調査系の建物情報との共有基盤があり、単独の独立参照に採用しなかった。",
"Q1/Q2/Q3の保留点は90/84/90。適格参照なしのため事前登録を作らず、境界内・跨ぎペア、距離・地形のバランス、潜在距離の効果と不確実性はすべて未計算。追加学習・再推論は0回。G12/G13のS2回帰と潜在表現の診断から景観境界の妥当性は判断できない。",
"次に照合する資料は、既存の旧谷戸GISの原凡例・調査票にある内外枠の定義と版、線の作成・観測年、作図尺度または位置誤差の根拠。確認できれば時代差を明示した歴史比較候補として扱う。同時期の検証には2015〜2017年頃の独立した景観判読資料が必要。",
"参照を検収できた段階で、位置誤差バッファと両側支持を確認し、距離・地形・地物利用条件と空間対照を事前固定する。境界原図と点単位の資料は既存閉域に保持した。"],
"G14_ADMISSION_FLOW"),
]


def report_lines(paragraph, width=42):
    current = ""
    length = 0
    for token in re.findall(r"[A-Za-z0-9_./+–~-]+|.", paragraph):
        size = sum(1 if unicodedata.east_asian_width(char) in "WF" else .62 for char in token)
        if current and length + size > width:
            yield current.rstrip()
            current, length = "", 0
        if current or token.strip():
            current += token
            length += size
    if current:
        yield current


def pdf_report():
    with PdfPages(safe / "G14_REPORT_JA.pdf", metadata={"Title": "LIT Phase5 G14 独立景観境界の適格性", "Subject": run_id}) as pdf:
        for page, (heading, paragraphs, figure) in enumerate(sections, start=1):
            fig = plt.figure(figsize=(8.27, 11.69), facecolor="white")
            fig.text(.09, .955, "LIT Phase5 / G14", fontproperties=font, color=teal, fontsize=13, weight="bold")
            fig.text(.09, .909, heading, fontproperties=font, fontsize=26, color=ink)
            fig.text(.09, .88, run_id + "  /  2027-01-02", color=gray, fontsize=9)
            y = .83
            for paragraph in paragraphs:
                for line in report_lines(paragraph):
                    fig.text(.09, y, line, fontproperties=font, fontsize=11, color=ink)
                    y -= .021
                y -= .023
            ax = fig.add_axes([.09, .105, .82, .28])
            ax.imshow(plt.imread(safe / (figure + ".png")))
            ax.set_axis_off()
            fig.text(.09, .063, "G14 / LIT Phase5  •  Technical report", fontsize=9, color=teal)
            fig.text(.91, .063, f"{page} / {len(sections)}", ha="right", fontsize=9, color=gray)
            pdf.savefig(fig)
            plt.close(fig)


coverage_figure()
decision_figure()
matrix = list(csv.DictReader((safe / "G14_REFERENCE_LINEAGE_MATRIX.csv").open()))
def matrix_line(row):
    return "| " + " | ".join(row[k] for k in ("source_id", "independence", "admissible_use")) + " |"

body = f"# LIT Phase5 G14 独立景観境界の適格性\n\n`{run_id}`\n"
for title, paragraphs, figure in sections:
    body += f"\n## {title}\n\n" + "\n\n".join(paragraphs) + f"\n\n![{title}]({figure}.png)\n"
body += "\n## 候補判定の要約\n\n| 候補 | 独立性 | 記録上の用途 |\n|---|---|---|\n"
body += "\n".join(map(matrix_line, matrix)) + "\n"
body += "\n出典、権利上の扱い、元の測地系と位置精度の限界は G14_REFERENCE_LINEAGE_MATRIX.csv と G14_RUN_MANIFEST.json に記録した。\n"
put("G14_REPORT_JA.md", body)
put("G14_METHOD_LIMITATIONS.md", """# G14 方法と限界

G13保留点の行列インデックスと既存10 mアフィンのメタデータだけを読み、セル中心をEPSG:32654へ変換した。既存GISの有効ポリゴンで被覆された重複なしの点数をfold別に数えた。位置精度の独立検証、地形差計算、境界内外のペア生成、64Dの読込は行っていない。保留点の被覆は参照の正しさを主張する証拠ではない。

作成時点と観測時点、測地系の同定と実際の境界位置精度、資料の独立な来歴と検証対象としての適合性を個別に判定した。旧GISの位置合わせ残差、10 mの派生格子寸法、凡例一致率は境界の絶対精度として扱えない。候補の捜索は既存資料の選択的監査であり、他の独立参照の不存在は立証していない。

モデル・G12/G13の値は既存報告を継承。追加学習、再推論、前処理、境界の推定と生成は0件。独立参照が成立するまで、プロトコルを固定せず、効果と不確実性を未推定として扱う。
""")
html = markdown.markdown(body, extensions=["tables"])
images = {}
for _, _, name in sections:
    pic = (safe / (name + ".png")).read_bytes()
    data = base64.b64encode(pic).decode()
    assert digest(base64.b64decode(data, validate=True)) == digest(pic)
    images[name + ".png"] = digest(pic)
    html = html.replace(f'src="{name}.png"', f'src="data:image/png;base64,{data}"')
assert html.count('src="data:image/png;base64,') == len(sections)
put("G14_REPORT_JA.html", """<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT Phase5 G14</title>
<style>body{margin:0;background:#f3f8f7;color:#142d3d;font:16px/1.85 system-ui,sans-serif}
main{max-width:805px;padding:2rem 6vw;margin:auto;background:white}h1{line-height:1.25}
h2{color:#087c73}img{width:100%;height:auto}table{width:100%;border-collapse:collapse;font-size:.88rem;text-align:left}
th,td{padding:.5rem;border-bottom:1px solid #dbe5eb}th{background:#e8f5f2}</style></head><body><main>"""
    + html + "</main></body></html>")
pdf_report()
put("G14_VALIDATION_LOG.json", json.dumps({
    "reference_admission_status": manifest["state"], "reference_candidates": len(matrix),
    "gis_readback_seconds": manifest["geometry_readback"]["seconds"],
    "gis_direct_readback_layers": 3, "private_position_or_latents_exposed": False,
    "matching": "NOT_RUN", "protocol_lock": "NOT_CREATED", "embedded_png_sha256": images,
    "runtime_recovery": "Local system ogrinfo could not start due to missing linked ICU; existing pyogrio used. G13 indices were converted using the G7 affine metadata.",
    "html_browser_display": "NOT_VERIFIED",
    "pdf_rendered_review_receipt": "See storage receipt",
}, ensure_ascii=False, indent=2))
files = sorted(f for f in safe.iterdir() if f.is_file() and f.name != "SHA256SUMS")
put("SHA256SUMS", "\n".join(f"{digest(f.read_bytes())}  {f.name}" for f in files))
zip_path = root / f"LIT-{run_id}-v0.1.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as out:
    for f in files + [safe / "SHA256SUMS"]:
        out.write(f, f.name)
with zipfile.ZipFile(zip_path) as out:
    assert out.testzip() is None
zip_path.with_suffix(".zip.sha256").write_text(f"{digest(zip_path.read_bytes())}  {zip_path.name}\n")
print(f"{len(files) + 1} verified archive entries, {zip_path.stat().st_size} bytes")
