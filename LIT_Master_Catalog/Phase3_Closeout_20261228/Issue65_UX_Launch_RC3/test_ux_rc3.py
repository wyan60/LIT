from pathlib import Path
import re,zipfile,hashlib,json,subprocess,tempfile,html.parser
ROOT=Path('/mnt/data/LIT_I65_UX_NEXT'); V=ROOT/'viewer';P=Path('/mnt/data/LIT_I65_FINAL_RC2/LIT-P3-ISSUE65-FINAL-INTEGRATION_v1.0-rc2_20261228_PRIVATE.zip');Z=zipfile.ZipFile(P)
results=[]
def check(name,condition):
 results.append({'id':name,'pass':bool(condition)})
 if not condition: raise RuntimeError(name)
def data(f):return (V/f).read_text()
check('parent_zip_nonempty', P.stat().st_size>12000000)
check('all_parent_entries_preserved',all((V/n[len('viewer/'):]).exists() for n in Z.namelist() if n.startswith('viewer/') and not n.endswith('/')))
modified=[]
for name in Z.namelist():
 if name.startswith('viewer/') and not name.endswith('/'):
  p=V/name[len('viewer/'):]
  if p.read_bytes()!=Z.read(name):modified.append(name)
check('exactly_four_source_html_modified',set(modified)=={'viewer/modules/M02.html','viewer/modules/M05.html','viewer/modules/M06.html','viewer/coefficient_explorer/index.html'})
check('M02_source_dataset_identical',re.search(r'<script id="model"[^>]*>(.*?)</script>',data('modules/M02.html'),re.S).group(1)==re.search(r'<script id="model"[^>]*>(.*?)</script>',Z.read('viewer/modules/M02.html').decode(),re.S).group(1))
check('M05_source_data_identical',data('modules/M05.html').split('const db=',1)[1].split(';',1)[0]==Z.read('viewer/modules/M05.html').decode().split('const db=',1)[1].split(';',1)[0])
check('M06_source_dataset_identical',data('modules/M06.html').split('const DATA=',1)[1].split(';',1)[0]==Z.read('viewer/modules/M06.html').decode().split('const DATA=',1)[1].split(';',1)[0])
check('M02_realname_dictionary_and_local_scope', '../z03_names.js' in data('modules/M02.html') and 'window.LIT_G3_Z03_NAMES' in data('modules/M02.html'))
check('M05_16_labels_and_candidate', '施設農業（候補）' in data('modules/M05.html') and 'ES16 ${x.code} ${safe(esDisplayNames[x.code]' in data('modules/M05.html'))
check('U01_all36_series_displayname',len(re.search(r'const uxNames=(\{.*?\});',data('coefficient_explorer/index.html')).group(1).split(':'))>=36)
check('M06_six_faq', data('modules/M06.html').count('data-faq=')==6 and "document.querySelectorAll('[data-faq]')" in data('modules/M06.html'))
check('launcher_optional_links', all(a in data('launch/index.html') for a in ['../base/LIT-AE/index.html','../index.html']) and b'launch/' not in Z.read('viewer/index.html'))
check('G4_grid_display_sha_unchanged',(V/'base/LIT-AE/data/z03_grid_display_only.geojson').read_bytes()==Z.read('viewer/base/LIT-AE/data/z03_grid_display_only.geojson'))
check('C9_readonly_code_sha_unchanged',(V/'kc_adapter/c9_connect.py').read_bytes()==Z.read('viewer/kc_adapter/c9_connect.py'))
check('AE_ES_bridge_sha_unchanged',(V/'ae_es_bridge/bridge.js').read_bytes()==Z.read('viewer/ae_es_bridge/bridge.js'))
check('M01_M03_M04_sha_unchanged',all((V/f'modules/{m}.html').read_bytes()==Z.read(f'viewer/modules/{m}.html') for m in ['M01','M03','M04']))
# Syntax check all inline runnable JS scripts only (skip application/json)
for rel in ['modules/M02.html','modules/M05.html','modules/M06.html','coefficient_explorer/index.html']:
 s=data(rel)
 inline=[]
 for m in re.finditer(r'<script\b([^>]*)>(.*?)</script>',s,re.S):
  if 'application/json' not in m.group(1) and 'src=' not in m.group(1): inline.append(m.group(2))
 assert inline,rel
 for i,js in enumerate(inline):
  with tempfile.NamedTemporaryFile(suffix='.js',mode='w',encoding='utf8') as ff:
   ff.write(js);ff.flush();r=subprocess.run(['node','--check',ff.name],capture_output=True,text=True)
   check(f'node_syntax_{rel}_{i}',r.returncode==0)
output={'parent_sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'modified_from_parent':modified,'new_files':['viewer/launch/index.html'],'tests':results,'passed':sum(x['pass'] for x in results),'failed':sum(not x['pass'] for x in results)}
(ROOT/'UX_TEST_RESULTS.json').write_text(json.dumps(output,ensure_ascii=False,indent=2))
print(json.dumps(output,ensure_ascii=False,indent=2)[:4500])
