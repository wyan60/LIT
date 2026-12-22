import pathlib,base64,re,html
p=pathlib.Path(__file__).parent
s=(p/'TECHNICAL_REPORT_JA.html').read_text()
base='https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.2/'
s=re.sub(r'href="(?!https?:)([^"]+)"',lambda m:'href="'+base+m[1]+'"',s)
root=pathlib.Path('private_v02')
figures=[
 ('image_reconcile/output_v021/coverage_geometry_PRIVATE.png','図5 原画像位置・旧footprintと新相対被覆（非公開、絶対位置未検証）'),
 ('image_reconcile/remosaic_v021/remosaic_preview_PRIVATE.jpg','図6 40原PNG再モザイク（非公開、文字・地図領域未分離）'),
 ('image_reconcile/remosaic_v021/remosaic_support_preview_PRIVATE.png','図7 画素支持数（非公開、価格有効範囲ではない）'),
 ('report_figures/diagnostic_maps_PRIVATE.png','図8 現界内のraw・距離・別rawまでの距離余裕（非公開。表示P95でclip、正式価格面ではない）')]
extra='<h2>非公開図版：再モザイクと10m診断面</h2><p>原本は同版非公開ZIPの該当パスに保存。再配布禁止。国土交通省「国土数値情報 行政区域データ」（2026年）を加工。</p>'
for path,cap in figures:
 data=base64.b64encode((root/path).read_bytes()).decode();typ='jpeg' if path.endswith('.jpg') else 'png'
 extra+=f'<figure><img width="900" src="data:image/{typ};base64,{data}" alt="{html.escape(cap)}"><figcaption>{html.escape(cap)}・原本: {path}</figcaption></figure>'
s=s.replace('<h1>','<h1>【非公開】',1).replace('</main>',extra+'</main>')
pathlib.Path('private_delivery_v02/ES-M02-A01_PRIVATE_TECHNICAL_REPORT_JA_v0.2.1.html').write_text(s)
