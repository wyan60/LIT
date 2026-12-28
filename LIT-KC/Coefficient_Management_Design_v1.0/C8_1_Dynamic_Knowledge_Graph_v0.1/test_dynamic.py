from playwright.sync_api import sync_playwright
import json,re
from pathlib import Path
root=Path('/mnt/data/LIT_C8_Integration/viewer')
with sync_playwright() as p:
  browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']); page=browser.new_page(viewport={'width':1360,'height':860},device_scale_factor=1)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  html=(root/'knowledge_explorer/index.html').read_text();html=re.sub(r'<script[^>]*src="\.\./kc_adapter/[^>]+></script>','',html)
  page.set_content(html,wait_until='domcontentloaded')
  data=json.loads((root/'kc_adapter/public_catalog_v1.json').read_text())
  page.evaluate('(data)=>{window.fetch=()=>Promise.resolve({ok:true,json:()=>Promise.resolve(data)})}',data)
  page.add_script_tag(content=(root/'kc_adapter/dynamic_graph.js').read_text())
  page.add_script_tag(content=(root/'kc_adapter/content_ui.js').read_text())
  page.wait_for_selector('#c81-graph-status');page.wait_for_function("() => document.querySelector('#c81-graph-status').textContent.includes('参考')",timeout=10000)
  status1=page.locator('#c81-graph-status').inner_text();labels1=page.locator('#knowledge-graph-section svg g[data-node-id]').all_text_contents()
  assert 'EC01_mean' in status1,status1
  page.locator('#c8-content select').select_option('PR02_Paddy2024');page.wait_for_timeout(100)
  status2=page.locator('#c81-graph-status').inner_text();labels2=page.locator('#knowledge-graph-section svg g[data-node-id]').all_text_contents()
  assert 'PR02_Paddy2024' in status2,status2
  assert labels1!=labels2
  assert 'LU_101' in ' '.join(labels2)
  page.locator('#knowledge-graph-section [data-node-id="phase2"]').click()
  assert 'LU_101' in page.locator('#c81-node-detail').inner_text()
  page.locator('#c81-overview').click();assert '全体構成' in page.locator('#c81-graph-status').inner_text()
  assert page.locator('#nodes g').count()==9
  page.locator('#c81-current').click();assert page.locator('#nodes g').count()==7
  page.locator('#c8-content select').select_option('EN04_electric_Q1')
  assert '上流HOLD' in page.locator('#c81-graph-status').inner_text()
  page.locator('#c8-content select').select_option('PR03_NonfacilityResidual')
  assert '最終出力なし' in page.locator('#c81-graph-status').inner_text()
  page.locator('#c8-content select').select_option('PR02_Paddy2024')
  page.locator('#knowledge-graph-section').screenshot(path='/mnt/data/LIT_C8_Integration/dynamic_graph_PR02.png')
  assert not errors,errors
  print({'PASS':True,'tests':10,'initial':status1,'selected':status2,'graph_changed':labels1!=labels2,'console_errors':errors})
  browser.close()

