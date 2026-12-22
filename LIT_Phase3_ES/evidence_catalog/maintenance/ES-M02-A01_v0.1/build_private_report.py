import pathlib,base64,re
p=pathlib.Path(__file__).parent
s=(p/'TECHNICAL_REPORT_JA.html').read_text()
base='https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.1/'
s=re.sub(r'href="(?!https?:)([^"]+)"',lambda m:'href="'+base+m[1]+'"',s)
img=base64.b64encode(pathlib.Path('private_results_v011/diagnostic_maps_PRIVATE.png').read_bytes()).decode()
s=s.replace('<header>','<header>').replace('<h1>','<h1>【非公開】',1).replace('</main>',f'<h2>非公開図版：10m診断レイヤー</h2><p>左：未承認ROSEN_K raw。中：公式線までの距離。右：未検証画像候補線までの距離。色範囲はP95で表示上クリップ。価格面ではありません。図版原本は非公開診断ZIPに保存済み。再配布禁止。</p><figure><img width="900" src="data:image/png;base64,{img}" alt="Private diagnostic map panels"><figcaption>図5：実際の10m診断地図（非公開）</figcaption></figure></main>')
pathlib.Path('private_delivery/ES-M02-A01_PRIVATE_TECHNICAL_REPORT_JA_v0.1.1.html').write_text(s)
