"""Aggregate-only plot; no maps, original images, or OCR tokens."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
r=json.loads((p/"audit_result.json").read_text())
fig,ax=plt.subplots(1,2,figsize=(10.4,4.1),gridspec_kw={"width_ratios":[1,1.2]})
fig.patch.set_facecolor("#f7f8fa")
for a in ax:
    a.set_facecolor("#ffffff")
    a.spines[['top','right']].set_visible(False)
    a.grid(axis="y",alpha=.16,zorder=0)
c=["#2563b9","#c33f49"]
vals=[r["colors"][k]["candidate_segments"] for k in ['blue','red']]
bars=ax[0].bar(["Blue","Red"],vals,color=c,width=.56,zorder=3)
ax[0].bar_label(bars,fmt='%d',padding=4,weight="bold")
ax[0].set_title("Unverified vector candidates",loc="left",weight="bold")
ax[0].set_ylabel("Segments")
ax[0].set_ylim(0,max(vals)*1.22)
vals2=[v["numeric_token_candidates"] for v in r["ocr_pilot"]["per_image"]]
bars2=ax[1].bar(["01","02","03","04","05"],vals2,color="#7d8da9",width=.54,zorder=3)
ax[1].bar_label(bars2,fmt='%d',padding=4,weight="bold")
ax[1].set_title("OCR pilot · Ebina screenshots",loc="left",weight="bold")
ax[1].set_ylabel("Numeric token candidates (unverified)")
ax[1].set_ylim(0,2.7);ax[1].set_yticks([0,1,2])
fig.suptitle("ES-M02  |  Candidate extraction audit",x=.08,ha="left",fontsize=15,weight="bold")
fig.text(.08,.025,"No validated price values; image-derived candidates are not road truth.",fontsize=10,color="#526173")
fig.tight_layout(rect=[.035,.07,.99,.88],pad=1.5)
fig.savefig(p/"candidate_audit_v01.png",dpi=160,bbox_inches="tight")
# SVG is original figure vector resource for embedding; no source map.
fig.savefig(p/"candidate_audit_v01.svg",bbox_inches="tight")
