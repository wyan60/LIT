import pathlib,base64,re,html,json
p=pathlib.Path(__file__).parent
s=(p/'TECHNICAL_REPORT_JA.html').read_text()
base='https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/'
s=re.sub(r'href="(?!https?:)([^"]+)"',lambda m:'href="'+base+m[1]+'"',s)
q=pathlib.Path('private_v03/figures');extra='<h2>非公開実図版</h2><p>位置・OCR原値・原本の再配布は禁止。以下は画像由来の候補であり正式な道路・価格面ではありません。</p>'
for name,caption in [('candidates_and_ocr_PRIVATE.png','図5 新抽出線・既存OCR候補の相対位置（非公開）'),('alignment_holdout_PRIVATE.png','図6 保持ブロックの候補線距離残差（非公開）')]:
 data=base64.b64encode((q/name).read_bytes()).decode();extra+=f'<figure><img width="900" src="data:image/png;base64,{data}" alt="{html.escape(caption)}"><figcaption>{html.escape(caption)}・原本: figures/{name}</figcaption></figure>'
s=s.replace('<h1>','<h1>【非公開】',1).replace('</main>',extra+'</main>')
pathlib.Path('private_delivery_v03/ES-M02-A01_PRIVATE_TECHNICAL_REPORT_JA_v0.3.0.html').write_text(s)
