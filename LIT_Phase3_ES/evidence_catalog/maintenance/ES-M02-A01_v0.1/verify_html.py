from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
p=Path(sys.argv[1]).resolve(); v=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else None
with sync_playwright() as pwt:
 b=pwt.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':1000}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(p.as_uri(),wait_until='load')
 checks={'title':page.title(),'img_count':page.locator('img').count(),'inline_svg_count':page.locator('svg').count(),'images_ok':page.evaluate("Array.from(document.images).every(x=>x.complete&&x.naturalWidth>0)"),'local_links':page.evaluate("Array.from(document.querySelectorAll('a[href]')).map(a=>a.getAttribute('href')).filter(x=>!x.startsWith('http')&&!x.startsWith('#'))")}
 checks['local_links_exist']=all((p.parent/x).exists() for x in checks['local_links']); checks['page_errors']=errors[:]; checks['horizontal_overflow']=page.evaluate('document.documentElement.scrollWidth>innerWidth')
 if v:
  errors.clear();page.goto(v.as_uri(),wait_until='load');page.locator('#map').wait_for();page.wait_for_timeout(300)
  vm={'options':page.locator('#layer option').count(),'image_loaded':page.locator('#map').evaluate('(i)=>i.complete&&i.naturalWidth>0')}
  if vm['options']==4:
   page.select_option('#layer','1');page.locator('#map').click(position={'x':200,'y':200});vm['inspection']= '正式価格: 未割当' in page.locator('#inspect').inner_text()
  vm['js_errors']=errors[:];checks['private_viewer']=vm
 print(json.dumps(checks,ensure_ascii=False,indent=2))
 b.close()
