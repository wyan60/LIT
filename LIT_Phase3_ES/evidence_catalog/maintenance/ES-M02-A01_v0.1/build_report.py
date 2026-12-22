import json,pathlib,base64,html,re
p=pathlib.Path(__file__).parent
r=json.loads((p/'retry_v011/nearest_summary.json').read_text())
g=r['grid'];d=r['official_distance_inside_boundary_m'];k=r['parallel_fine15_connectivity_sensitivity']
def fig(name,title,rows):
    w=800;h=90+len(rows)*48;m=max(v for _,v,_ in rows)
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{title}</title><rect width="{w}" height="{h}" fill="#f0f5f8" rx="12"/><text x="24" y="34" font-family="sans-serif" font-size="21" font-weight="bold" fill="#183e5a">{title}</text>']
    for i,(lab,v,color) in enumerate(rows):
        y=58+i*48;bw=v/m*340
        s.append(f'<text x="24" y="{y+20}" font-family="sans-serif" font-size="16" fill="#203348">{lab}</text><rect x="310" y="{y}" width="{bw}" height="25" fill="{color}" rx="4"/><text x="{318+bw}" y="{y+18}" font-family="sans-serif" font-size="14" fill="#17354d">{v:,}</text>')
    s.append('</svg>');(p/'figures'/name).write_text(''.join(s))
fig('01_grid_diagnostic.svg','10m grid: diagnostic scope, not production coverage',[('Valid landscape cells',g['valid'],'#244b70'),('Raw diagnostic / old Fujisawa',g['historic_boundary_inside'],'#4a907e'),('Outside old Fujisawa',g['historic_boundary_outside'],'#d29c45'),('Accepted price cells',0,'#aa6056')])
fig('02_distance_quantiles.svg','Nearest official road distance (m), old Fujisawa',[('P25',d['p25'],'#6fa5af'),('Median',d['median'],'#4a907e'),('P75',d['p75'],'#4a907e'),('P90',d['p90'],'#d29c45'),('P95',d['p95'],'#c37c44'),('Maximum',d['max'],'#aa6056')])
fig('03_connectivity.svg','Fine15 components (not final 16 classes)',[('4 neighbors',k['4']['components'],'#244b70'),('8 neighbors',k['8']['components'],'#4a907e')])
fig('04_evidence.svg','Audit counts (different denominators)',[('Grid click tests',86,'#244b70'),('Prior image records',41,'#d29c45'),('Fujisawa label-field matches',10,'#4a907e'),('Ebina redundant-image matches',5,'#aa6056')])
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
