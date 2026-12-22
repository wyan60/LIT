import pathlib,base64,html,re,csv,json
p=pathlib.Path(__file__).parent
def fig(name,title,subtitle,rows,maximum,suffix=''):
    w=900;h=120+len(rows)*52
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{title}</title><rect width="{w}" height="{h}" fill="#f1f5f8" rx="12"/><text x="24" y="34" font-family="sans-serif" font-size="23" font-weight="bold" fill="#183e5a">{title}</text><text x="24" y="62" font-family="sans-serif" font-size="15" fill="#43586a">{subtitle}</text>']
    for i,(lab,v,color,value) in enumerate(rows):
        y=85+i*52;bw=v/maximum*355
        s.append(f'<text x="24" y="{y+20}" font-family="sans-serif" font-size="17" fill="#203348">{lab}</text><rect x="345" y="{y}" width="{max(bw,0)}" height="26" fill="{color}" rx="4"/><text x="{357+bw}" y="{y+19}" font-family="sans-serif" font-size="16" fill="#17354d">{value}</text>')
    s.append('</svg>');(p/'report_figures'/name).write_text(''.join(s))
blue='#244b70';green='#4a907e';amber='#d29c45';red='#aa6056'
im=json.loads((p/'image_reconcile/remosaic_summary.json').read_text())
fig('01_image_coverage.svg','43 grid cells: image support','Different footprint methods, not valid road or price coverage', [('Old footprint (withdrawn)',77.3449,amber,'77.34%'),('Relative rectangle potential',100,blue,'100%'),('40-image remosaic pixel support',im['grid_pixel_support_percent_within_canvas'],green,'100%')],100)
g=json.loads((p/'modern_grid/modern_grid_result.json').read_text())
fig('02_transform_impact.svg','Impact of official datum transformation','Cells inside current boundary; two change counts are not additive',[('Raw attribute unchanged',g['raw_same_common'],green,f"{g['raw_same_common']:,}"),('Raw attribute changed',g['nearest_raw_changed_common'],red,f"{g['nearest_raw_changed_common']:,}"),('Source FID changed',g['nearest_fid_changed_common'],amber,f"{g['nearest_fid_changed_common']:,}")],g['inside_both'])
rows=list(csv.DictReader((p/'modern_sensitivity/scenario_counts.csv').open()))
r=[x for x in rows if x['scenario_distance_m']=='50']
fig('03_sensitivity.svg','50 m scenario: fixed-line query shift','Not an adopted distance or validated positional-error limit',[('Shift '+x['hypothetical_query_shift_m']+' m',int(x['distance_and_value_margin_cells']),blue if x['hypothetical_query_shift_m']=='0' else green,f"{int(x['distance_and_value_margin_cells']):,}") for x in r],g['inside_both'])
fig('04_ocr.svg','OCR exact match on selected truth samples','Not population accuracy; denominators differ',[('Fujisawa held-out, baseline',0,amber,'0/5'),('Fujisawa held-out, rotated',20,green,'1/5'),('Ebina, previous RGB',4,amber,'1/25'),('Ebina, seven directions',32,green,'8/25'),('Nine named images, fixed settings',20,blue,'3/15')],100)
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
