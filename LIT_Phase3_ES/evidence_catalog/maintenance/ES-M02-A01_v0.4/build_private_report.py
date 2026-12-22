from pathlib import Path
import base64,re,html
p=Path(__file__).parent;r=Path('private_v04')
s=(p/'TECHNICAL_REPORT_JA.html').read_text()
base='https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.4/'
s=re.sub(r'href="(?!https?:)([^"]+)"',lambda m:'href="'+base+m[1]+'"',s)
extra='<h2>非公開実図版：6タイルの比較</h2><p>左＝既存地理参照、右＝学習ピークによる診断補正候補。03、04、05は形状一致をAIが目視確認。他は未採用。すべて未承認。原画像・原値・位置情報の再配布禁止。</p>'
for name in sorted((r/'broad_alignment').glob('*.png')):
 cap='局所照合 '+name.stem;data=base64.b64encode(name.read_bytes()).decode()
 extra+=f'<figure><img width="900" src="data:image/png;base64,{data}" alt="{html.escape(cap)}"><figcaption>{html.escape(cap)}・原本: {name.relative_to(r)}</figcaption></figure>'
extra+='<h2>非公開実図版：36例のAI目視分類</h2><p>上段＝画像、下段＝候補線（紫）。独立人間検証前の診断。</p>'
for name in sorted((r/'candidate_review').glob('*.png')):
 cap='候補線レビュー '+name.stem;data=base64.b64encode(name.read_bytes()).decode()
 extra+=f'<figure><img width="900" src="data:image/png;base64,{data}" alt="{html.escape(cap)}"><figcaption>{html.escape(cap)}・原本: {name.relative_to(r)}</figcaption></figure>'
s=s.replace('<h1>','<h1>【非公開】',1).replace('</main>',extra+'</main>')
Path('private_delivery_v04/ES-M02-A01_PRIVATE_TECHNICAL_REPORT_JA_v0.4.0.html').write_text(s)
print('PASS private standalone HTML, 4 public + 12 private original panels')
