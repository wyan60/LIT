"""Generate UTF-8 Markdown, embedded HTML, PNG/SVG and printable PDF."""
import base64,hashlib,html,json,sys
from pathlib import Path
import markdown
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch

d=Path(sys.argv[1]).resolve()
cfg=json.loads((d/"REPORT_CONTENT.json").read_text())
phase=cfg["phase"];run=d.parent.name
ink="#173143";blue="#04766d"
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
fig,ax=plt.subplots(figsize=(8,2.5),layout="constrained")
ax.set(xlim=(0,10),ylim=(0,2.9));ax.axis("off")
for i,(label,small) in enumerate(cfg["diagram"]):
    x=.25+3.32*i
    ax.add_patch(FancyBboxPatch((x,.68),2.82,1.40,
                    boxstyle="round,pad=.09,rounding_size=.12",facecolor=["#e8f4f0","#edf1fa","#fcf2e8"][i],edgecolor=["#6eaa9e","#96a8ce","#c2a38b"][i]))
    ax.text(x+1.41,1.62,label,ha="center",weight="bold",fontsize=11,color=ink)
    ax.text(x+1.41,1.15,small,ha="center",fontsize=9,color=ink)
    if i<2:ax.annotate("",(x+3.18,1.38),(x+2.95,1.38),arrowprops={"arrowstyle":"->","color":blue})
ax.text(.30,.29,cfg["diagram_footer"],fontsize=9,color=ink)
for ext in ("png","svg"):fig.savefig(d/f"{phase}_LINEAGE.{ext}",dpi=126,bbox_inches="tight")
plt.close(fig)
original=d/f"{phase}_LINEAGE.png"
md=f'# {phase}｜{cfg["title"]}\n\nRun `{run}`\n'
for i,(title,paragraphs) in enumerate(cfg["sections"]):
    md+="\n## "+title+"\n\n"+"\n\n".join(paragraphs)+"\n"
    if i==0:md+=f'\n![{cfg["caption"]}]({original.name})\n\n{cfg["caption"]}\n'
md+="\n## 主要資料\n\n"+"\n".join(f"- [{x}]({y})" for x,y in cfg["links"])+"\n"
stem=phase+"_REPORT_JA"
(d/(stem+".md")).write_text(md)
b=original.read_bytes()
h=markdown.markdown(md).replace(f'src="{original.name}"','src="data:image/png;base64,'+base64.b64encode(b).decode()+f'" data-source-sha256="{hashlib.sha256(b).hexdigest()}"')
(d/(stem+".html")).write_text(f"""<!doctype html><html lang="ja"><meta charset="utf-8"><title>{phase} {html.escape(cfg["title"])}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{{background:#eef4f2;color:#193743;font:16px/1.85 system-ui}}main{{max-width:810px;margin:2rem auto;background:#fff;padding:2rem}}h1,h2{{color:#00695f}}img{{max-width:100%}}</style><main>"""+h+"</main></html>\n")
with PdfPages(d/(stem+".pdf"),metadata={"Title":f"LIT Phase5 {phase}","Subject":run}) as pdf:
    for i,(title,paras) in enumerate(cfg["sections"]):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.952,f"LIT Phase5  /  {phase}",fontsize=12,color=blue)
        fig.text(.09,.904,title,fontsize=22,fontproperties=font,color=ink)
        fig.text(.09,.87,run,fontsize=9,color=ink)
        y=.824
        for para in paras:
            line="";width=0
            for ch in para:
                v=1 if ord(ch)<128 else 2
                if width+v>72:
                    fig.text(.09,y,line,fontproperties=font,fontsize=10.8,color=ink)
                    y-=.024;line="";width=0
                line+=ch;width+=v
            fig.text(.09,y,line,fontproperties=font,fontsize=10.8,color=ink)
            y-=.043
        if i==0:
            a=fig.add_axes([.09,.15,.82,.24]);a.imshow(plt.imread(original));a.axis("off")
            fig.text(.09,.135,cfg["caption"],fontproperties=font,fontsize=9,color=ink)
        fig.text(.91,.051,f"{i+1} / {len(cfg['sections'])}",ha="right",fontsize=9)
        pdf.savefig(fig);plt.close(fig)
