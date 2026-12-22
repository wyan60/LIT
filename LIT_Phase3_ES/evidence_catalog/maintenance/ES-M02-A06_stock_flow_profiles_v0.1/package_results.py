from pathlib import Path
from html.parser import HTMLParser
import base64, hashlib, json, re, shutil, zipfile
D=Path(__file__).parent; O=Path('private_a06_v01'); P=D/'public'; T=Path('private_delivery_a06_v01'); T.mkdir(exist_ok=False)
def meta(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
class Inspect(HTMLParser):
 def __init__(self):super().__init__();self.img=[];self.links=[]
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='img':self.img.append(a['src'])
  if t=='a':self.links.append(a['href'])
def inspect(md,ht,root,expected,allowed_pending=()):
 q=Inspect();q.feed(ht.read_text())
 refs=re.findall(r'!\[[^\]]+\]\(([^)]+)\)',md.read_text())
 assert len(q.img)==len(refs)==expected
 for ref,src in zip(refs,q.img):
  assert src.startswith('data:') and base64.b64decode(src.split(',',1)[1])==(root/ref).read_bytes()
 for target in q.links:
  assert (root/target).is_file() or target in allowed_pending,target
 return {'embedded_originals':expected,'html_links':q.links,'md_image_refs':refs}
private_html=O/'ES-M02-A06_PRIVATE_stock_flow_report_v0.1.html'
qa={'private':inspect(O/'TECHNICAL_REPORT_JA.md',private_html,O,5),'public':inspect(P/'TECHNICAL_REPORT_JA.md',P/'TECHNICAL_REPORT_JA.html',P,1,('RUN_MANIFEST.json',)), 'browser_render':'failed: Chromium launcher present but executable absent (127); static verification only', 'charts':'visual contact sheet checked; scatter unlabelled color encoding removed in final source; 5 originals retained','report_revision':'first figure-generation script, log and revised Z03 figure precursor preserved in attempt_01','nexus':'deferred'}
print(json.dumps(qa,ensure_ascii=False,indent=2))
(O/'REPORT_QA.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2))
files={str(p.relative_to(O)):p for p in O.rglob('*') if p.is_file()}
files.update({'workflow/'+str(p.relative_to(D)):p for p in D.rglob('*') if p.is_file() and 'public' not in p.parts and p.name!='package_results.log'})
# self-contained private archive; logs included, output QA and checksum record embedded
manifest={n:meta(p) for n,p in files.items()}
archive=T/'ES-M02-A06_PRIVATE_stock_flow_profiles_v0.1.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,p in sorted(files.items()):z.write(p,n)
 z.writestr('SHA256_MANIFEST.json',json.dumps(manifest,ensure_ascii=False,indent=2))
with zipfile.ZipFile(archive) as z:
 assert not z.testzip()
 for n,m in manifest.items():assert hashlib.sha256(z.read(n)).hexdigest()==m['sha256']
shutil.copy2(private_html,T/private_html.name)
v=json.loads((O/'VALIDATION_PRIVATE.json').read_text())
assert len(v['checks'])==204 and all(x['pass'] for x in v['checks'])
run={'stage':'ES-M02-A06','version':'0.1','date_JST':'2026-12-22','base_commit':'76bbbacaf94eb4b79b44139dba7309a08cf89cf2','input_manifest':'INPUT_MANIFEST.json','config':'config.json','results':{k:v[k] for k in ('profile_groups','profile_rows','crosswalk_rows','review_candidates')},'validation':{'arithmetic_checks':204,'passed':204,'scientific_acceptance':'pending'},'private_artifacts':{p.name:meta(p) for p in T.iterdir()},'workflow_files':{n:meta(D/n) for n in ('compare_profiles.py','make_report.py','package_results.py','config.json','INPUT_MANIFEST.json','compare_profiles.log','make_report.log','browser_check.log')},'public_reports':{p.name:meta(p) for p in P.iterdir() if p.is_file() and p.name!='RUN_MANIFEST.json'},'report_QA':qa,'decisions':['existing A05 only; no upstream rerun','internal stock/flow/pressure; no external balance or score','GH50 and GH75 retained as alternatives; no new threshold','no missing-value extrapolation; no coefficient or unit approval','private numerical figures and report retained in Library archive; public workflow figure only'],'reusable_operations':['indicator-specific full-area diagnostic normalization without extrapolating missing','weighted-mean and sum conservation across series','exact-cell-ID categorical cross-tab','parallel classification sensitivity','existing review samples with blank reference truth']}
(P/'RUN_MANIFEST.json').write_text(json.dumps(run,ensure_ascii=False,indent=2))
assert inspect(P/'TECHNICAL_REPORT_JA.md',P/'TECHNICAL_REPORT_JA.html',P,1)==qa['public']
print('ZIP CRC and all',len(manifest),'members SHA256 PASS; all embedded figures and public links PASS')
print(json.dumps(run['private_artifacts'],indent=2))
