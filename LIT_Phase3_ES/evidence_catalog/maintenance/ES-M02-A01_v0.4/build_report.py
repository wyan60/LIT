import pathlib,base64,html,re,json
p=pathlib.Path(__file__).parent
a=json.loads((p/'source_boundary_summary.json').read_text());b=json.loads((p/'broad_local_summary.json').read_text());c=json.loads((p/'fixed_transfer_summary.json').read_text());d=json.loads((p/'candidate_label_summary.json').read_text())
def bars(name,title,subtitle,rows,maximum):
 w=900;h=120+len(rows)*52;s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{title}</title><rect width="{w}" height="{h}" fill="#f1f5f8" rx="12"/><text x="24" y="34" font-family="sans-serif" font-size="23" font-weight="bold" fill="#183e5a">{title}</text><text x="24" y="62" font-family="sans-serif" font-size="15" fill="#43586a">{subtitle}</text>']
 for i,(lab,v,col,txt) in enumerate(rows):
  y=85+i*52;bw=v/maximum*345;s.append(f'<text x="24" y="{y+20}" font-family="sans-serif" font-size="17" fill="#203348">{lab}</text><rect x="345" y="{y}" width="{bw}" height="26" fill="{col}" rx="4"/><text x="{357+bw}" y="{y+19}" font-family="sans-serif" font-size="16" fill="#17354d">{txt}</text>')
 s.append('</svg>');(p/'figures'/name).write_text(''.join(s))
blue='#244b70';green='#4a907e';amber='#d29c45';red='#aa6056'

v=a['line_length_inside_fujisawa_pct']
bars('01_boundary.svg','Official road length and municipal boundary','2026 municipal polygon / 13,882 official features',[('Inside Fujisawa',v,green,f'{v:.2f}%'),('Outside Fujisawa',100-v,amber,f'{100-v:.2f}%')],100)
rows=[]
for z in b['scores']:
 i=z['tile_id']
 rows.extend([(f'Tile {i:02d} before',z['baseline_holdout'],blue,f"{z['baseline_holdout']:.3f}"),(f'Tile {i:02d} fitted',z['fit_holdout'],green if i in (3,4,5) else amber,f"{z['fit_holdout']:.3f}")])
bars('02_local_holdout.svg','Held-out spatial blocks: local translation','Gaussian proximity score, NOT accuracy; no shift adopted',rows,1)
rows=[]
for k,name in [('median_m','Median'),('p90_m','90th percentile'),('capped_mean_m','Capped mean (15 m)')]:
 for t,col in [('before',blue),('after',green)]:rows.append((name+' '+t,c[t][k],col,f"{c[t][k]:.2f} m"))
bars('03_transfer.svg','Fixed displacement transfer: 5,893 paired points','Outside all six reviewed tiles; same official source',rows,50)
# Stacked counts as actual descriptive observations.
w=900;h=430;s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" rx="12" fill="#f1f5f8"/><text x="24" y="34" fill="#183e5a" font-family="sans-serif" font-size="23" font-weight="bold">AI visual review: six per stratum</text><text x="24" y="60" font-family="sans-serif" font-size="15" fill="#43586a">Not population accuracy or a road-ID validation</text>']
cats=[('route_stroke',green),('non_route',red),('ambiguous',amber)]
for i,z in enumerate(d['strata']):
 y=85+i*48;x=250
 s.append(f'<text x="24" y="{y+22}" font-family="sans-serif" font-size="17">{z["color"]} {z["band"]} m</text>')
 for k,col in cats:
  n=z[k]
  if n:s.append(f'<rect x="{x}" y="{y}" width="{n*80}" height="30" fill="{col}"/><text x="{x+n*40}" y="{y+21}" text-anchor="middle" font-family="sans-serif" font-size="16" fill="white">{n}</text>')
  x+=n*80
for i,(k,col) in enumerate(cats):
 x=24+i*270;s.append(f'<rect x="{x}" y="388" width="20" height="20" fill="{col}"/><text x="{x+28}" y="403" font-family="sans-serif" font-size="16">{k}</text>')
s.append('</svg>');(p/'figures/04_labels.svg').write_text(''.join(s))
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
