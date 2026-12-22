from pathlib import Path
import json,html,re,base64
p=Path(__file__).parent
d=json.loads((p/'tile_review_summary.json').read_text())
s=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="325" viewBox="0 0 900 325"><rect width="900" height="325" rx="10" fill="#f1f5f8"/><text x="24" y="32" font-size="23" font-weight="bold" fill="#183e5a" font-family="sans-serif">Municipal coverage after frozen shift</text><text x="24" y="58" font-size="15" fill="#43586a" font-family="sans-serif">Reference: Fujisawa R8 roads; Chigasaki road reference unavailable</text>']
for i,t in enumerate(d['tiles']):
 z=t['placements']['fixed'];y=90+i*100;f=z['municipal_pct']['14205'];ch=z['municipal_pct']['14207'];r=z['inside_fujisawa_skeleton']['within3m_pct'];s.append(f'<text x="24" y="{y+20}" font-size="18" font-family="sans-serif" fill="#183e5a">Tile {t["tile_id"]:02d}</text><rect x="140" y="{y}" width="{f*6}" height="28" fill="#468f80"/><rect x="{140+f*6}" y="{y}" width="{ch*6}" height="28" fill="#d5a044"/><text x="{140+f*3}" y="{y+19}" text-anchor="middle" font-size="16" fill="white" font-family="sans-serif">{f:.1f}%</text><text x="{140+(f+ch/2)*6}" y="{y+19}" text-anchor="middle" font-size="14" font-weight="bold" fill="#392e1e" font-family="sans-serif">{ch:.1f}%</text><text x="140" y="{y+52}" font-family="sans-serif" fill="#183e5a" font-size="17">Fujisawa skeleton pixels within 3 m: {r:.1f}% (diagnostic)</text>')
s.append('<rect x="24" y="287" width="18" height="18" fill="#468f80"/><text x="50" y="301" font-family="sans-serif" font-size="16">Fujisawa</text><rect x="180" y="287" width="18" height="18" fill="#d5a044"/><text x="206" y="301" font-family="sans-serif" font-size="16">Chigasaki</text></svg>')
(p/'figures/01_municipal_conditioned.svg').write_text(''.join(s))
md=(p/'TECHNICAL_REPORT_JA.md').read_text();title=md.splitlines()[0][2:]
parts=[f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><style>body{{margin:0;background:#edf2f6;color:#1c3143;font:16px/1.75 system-ui,sans-serif}}main{{max-width:1100px;margin:auto;background:#fff;padding:32px}}h1{{background:#193e5d;color:white;padding:24px;border-radius:12px;font-size:25px}}h2{{font-size:20px;border-left:5px solid #4a907e;padding-left:12px}}figure{{margin:20px 0}}figure img{{max-width:100%;height:auto}}figcaption{{font-size:14px}}a{{color:#145883}}@media(max-width:700px){{main{{padding:18px}}}}</style></head><body><main>']
for line in md.splitlines():
 if not line:continue
 if line.startswith('# '):parts.append('<h1>'+html.escape(line[2:])+'</h1>')
 elif line.startswith('## '):parts.append('<h2>'+html.escape(line[3:])+'</h2>')
 elif line.startswith('!['):
  cap,f=re.fullmatch(r'!\[(.*?)\]\((.*?)\)',line).groups();data=base64.b64encode((p/f).read_bytes()).decode();parts.append(f'<figure><img width="900" src="data:image/svg+xml;base64,{data}" alt="{html.escape(cap)}"><figcaption>{html.escape(cap)}・<a href="{f}">図版原本</a></figcaption></figure>')
 elif line.startswith('- ['):
  label,url=re.fullmatch(r'- \[(.*?)\]\((.*?)\)',line).groups();parts.append(f'<p><a href="{url}">{html.escape(label)}</a></p>')
 else:parts.append('<p>'+html.escape(line)+'</p>')
parts.append('</main></body></html>');out='\n'.join(parts);(p/'TECHNICAL_REPORT_JA.html').write_text(out)
base='https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.4.1/'
out=re.sub(r'href="(?!https?:)([^"]+)"',lambda m:'href="'+base+m[1]+'"',out)
extra='<h2>非公開の実画像：位置補正候補と市境界</h2><p>左＝元配置、中＝旧局所最良ピーク、右＝固定共通変位候補。桃色が藤沢R8公式道路、緑破線が2026年藤沢市境界。正式補正・価格は未承認。</p>'
for f in sorted(Path('private_v041').glob('*.png')):
 data=base64.b64encode(f.read_bytes()).decode();extra+=f'<figure><img width="1100" src="data:image/png;base64,{data}" alt="{f.stem}"><figcaption>原本: {f.name}</figcaption></figure>'
out=out.replace('<h1>','<h1>【非公開】',1).replace('</main>',extra+'</main>')
Path('private_delivery_v041/ES-M02-A01_PRIVATE_TECHNICAL_REPORT_JA_v0.4.1.html').write_text(out)
print('Public 1 aggregate + private 2 original panels embedded')
