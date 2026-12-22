import pathlib,base64,html,re,json
p=pathlib.Path(__file__).parent
a=json.loads((p/'color_vector_summary.json').read_text());b=json.loads((p/'alignment_summary.json').read_text());c=json.loads((p/'ocr_link_summary.json').read_text())
def bars(name,title,subtitle,rows,maximum):
 w=900;h=120+len(rows)*52;s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{title}</title><rect width="{w}" height="{h}" fill="#f1f5f8" rx="12"/><text x="24" y="34" font-family="sans-serif" font-size="23" font-weight="bold" fill="#183e5a">{title}</text><text x="24" y="62" font-family="sans-serif" font-size="15" fill="#43586a">{subtitle}</text>']
 for i,(lab,v,col,txt) in enumerate(rows):
  y=85+i*52;bw=v/maximum*345;s.append(f'<text x="24" y="{y+20}" font-family="sans-serif" font-size="17" fill="#203348">{lab}</text><rect x="345" y="{y}" width="{bw}" height="26" fill="{col}" rx="4"/><text x="{357+bw}" y="{y+19}" font-family="sans-serif" font-size="16" fill="#17354d">{txt}</text>')
 s.append('</svg>');(p/'figures'/name).write_text(''.join(s))
blue='#244b70';green='#4a907e';amber='#d29c45';red='#aa6056'
# Diagram of actual branching and approval gate, labels are kept short for legibility.
s=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="360" viewBox="0 0 900 360"><rect width="900" height="360" rx="12" fill="#f1f5f8"/><text x="24" y="31" font-family="sans-serif" font-size="23" font-weight="bold" fill="#183e5a">Road Price Map Toolkit: separate acquisition and validation</text>']
nodes=[(30,60,'Capture viewer','REUSE',blue),(325,60,'Register / remosaic','REUSE',blue),(620,60,'Color + vector','NEW',green),(30,154,'Official datum / boundary','REUSE',blue),(325,154,'Holdout + OCR links','NEW / UPDATE',green),(620,154,'Price integration','HOLD',red),(30,248,'10 m proxy diagnostics','REUSE',blue),(325,248,'Viewer diagnostic','REUSE',blue),(620,248,'Agent evidence gate','NEW',green)]
for x,y,t,st,col in nodes:
 s.append(f'<rect x="{x}" y="{y}" width="250" height="66" rx="8" fill="white" stroke="{col}" stroke-width="2"/><text x="{x+12}" y="{y+25}" font-family="sans-serif" font-size="17" fill="#183e5a">{t}</text><text x="{x+12}" y="{y+48}" font-family="sans-serif" font-size="14" font-weight="bold" fill="{col}">{st}</text>')
for x,y,x2,y2 in [(280,93,325,93),(575,93,620,93),(745,126,745,154),(280,187,325,187),(575,187,620,187),(155,220,155,248),(280,281,325,281),(575,281,620,281)]:
 s.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#7a91a3" stroke-width="2"/>')
s.append('<text x="30" y="343" font-family="sans-serif" font-size="14" fill="#43586a">Public code + aggregate evidence / private spatial inputs and outputs. Production remains unapproved.</text></svg>');(p/'figures/01_tool_workflow.svg').write_text(''.join(s))
rows=[]
for col,color in [('blue',blue),('red',red)]:
 t=a['colors'][col];rows.extend([(col+' old vector candidates',t['old_reported_segments'],amber,f"{t['old_reported_segments']:,}"),(col+' new vector candidates',t['new_candidate_segments'],color,f"{t['new_candidate_segments']:,}")])
bars('02_color_vector.svg','Old versus new candidate segments','Different mask/algorithm; not a quality improvement claim',rows,6500)
rows=[(name+' '+s,b[name][k]['median_m'],color,f"{b[name][k]['median_m']:.2f} m") for name in ('training','holdout') for k,s,color in [('zero','original',blue),('trained_shift','fitted',green if name=='training' else red)]]
bars('03_alignment.svg','Spatial holdout: median candidate distance','Fitted global translation worsens holdout; no correction adopted',rows,25)
rows=[]
for name in ('ebina','named'):
 t=c['results'][name]['reused_ocr_tokens']
 for k,label,col in [('no_candidate_within_radius','none',red),('one_candidate_within_radius','one',green),('multiple_candidates_within_radius','multiple',amber)]:
  rows.append((name+' '+label,t[k],col,str(t[k])))
bars('04_ocr_links.svg','Existing OCR tokens: nearby candidate lines','15 m exploratory search; no verified road IDs or price assignment',rows,180)
md=(p/'TECHNICAL_REPORT_JA.md').read_text()
title=md.splitlines()[0][2:]
parts=[f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>body{{margin:0;background:#edf2f6;color:#1c3143;font:16px/1.75 system-ui,sans-serif}}main{{max-width:940px;margin:auto;background:#fff;padding:34px 45px}}h1{{background:#193e5d;color:#fff;padding:24px;border-radius:12px;font-size:26px;line-height:1.4}}h2{{font-size:20px;color:#193e5d;border-left:5px solid #4a907e;padding-left:12px;margin-top:34px}}figure{{margin:18px 0 25px}}figure img{{max-width:100%;height:auto;display:block}}figcaption{{font-size:14px;color:#43586a}}a{{color:#145883;overflow-wrap:anywhere}}@media(max-width:700px){{main{{padding:18px}}}} </style></head><body><main>']
for line in md.splitlines():
    if not line:continue
    if line.startswith('# '):parts.append('<h1>'+html.escape(line[2:])+'</h1>')
    elif line.startswith('## '):parts.append('<h2>'+html.escape(line[3:])+'</h2>')
    elif line.startswith('!['):
        cap,file=re.fullmatch(r'!\[(.*?)\]\((.*?)\)',line).groups();data=base64.b64encode((p/file).read_bytes()).decode()
        parts.append(f'<figure><img width="800" src="data:image/svg+xml;base64,{data}" alt="{html.escape(cap)}"><figcaption>{html.escape(cap)}・<a href="{file}">図版原本</a></figcaption></figure>')
    elif line.startswith('- ['):
        label,url=re.fullmatch(r'- \[(.*?)\]\((.*?)\)',line).groups();parts.append(f'<p><a href="{html.escape(url)}">{html.escape(label)}</a></p>')
    else:parts.append('<p>'+html.escape(line)+'</p>')
parts.append('</main></body></html>');(p/'TECHNICAL_REPORT_JA.html').write_text('\n'.join(parts))
