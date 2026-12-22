from pathlib import Path
import csv,hashlib,json,zipfile,collections,re,base64
from html.parser import HTMLParser
D=Path(__file__).parent; O=D/'private'; S=O/'sources'; P=D/'public'
cfg=json.loads((D/'config.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read_csv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return [r for r in csv.DictReader(f) if any(r.values())]
def write_csv(p,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
lib=collections.defaultdict(list)
for r in json.loads((S/'library_metadata.json').read_text()):lib[r['name']].append(r)
artifacts=[]
class Inspect(HTMLParser):
 def __init__(self):super().__init__();self.images=[];self.anchors=[]
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='img':self.images.append(a.get('src',''))
  if t=='a':self.anchors.append(a.get('href',''))
for stage,dirname,folder in cfg['stages']:
 j=json.loads((S/(dirname+'.json')).read_text())
 if stage=='A01': expected={r['name']:r['sha256'] for r in j['private_artifacts']}
 elif stage=='A01-DM01':expected={r['artifact']:r['sha256'] for r in j['files']}
 elif stage=='A02':expected={r['name']:r['sha256'] for r in j['artifact_receipts']}
 elif stage=='A03':expected={p.name:j['library_receipt']['archive' if p.suffix=='.zip' else 'html']['sha256'] for p in Path('private_delivery_'+folder).iterdir() if p.is_file()}
 elif stage=='A03-correction':expected=j['private_artifacts']
 elif stage=='A04':expected={k:v['sha256'] for k,v in j['private_archives'].items()}
 elif stage=='A05':expected={r['name']:r['sha256'] for r in j['private_results']}
 else:expected={k:v['sha256'] for k,v in j['private_artifacts'].items()}
 for name,h in expected.items():
  p=Path('private_delivery_'+folder)/name; q=Path('private_readback_'+folder)/name
  x=lib[name]; assert len(x)==1,(name,len(x)); loc=x[0]
  assert p.is_file() and q.is_file(),name
  assert p.stat().st_size==q.stat().st_size==loc['size_bytes'],name
  assert sha(p)==sha(q)==h,(name,'hash')
  n=0;fig=0;md=0;py=0;log=0;emb=0
  if p.suffix=='.zip':
   with zipfile.ZipFile(p) as z:
    assert z.testzip() is None,name
    names=z.namelist();n=len(names);fig=sum(a.endswith(('.png','.svg','.jpg','.jpeg','.webp')) for a in names)
    md=sum(a.endswith('.md') for a in names);py=sum(a.endswith(('.py','.js','.cjs','.sh','.R')) for a in names);log=sum(a.endswith('.log') for a in names)
  else:
   parser=Inspect();parser.feed(p.read_text());emb=sum(a.startswith('data:') for a in parser.images)
   for a in parser.images:
    if a.startswith('data:') and ';base64,' in a: assert base64.b64decode(a.split(',',1)[1],validate=True)
  artifacts.append(dict(stage=stage,archive_name=name,bytes=p.stat().st_size,registered_SHA256=h,local_delivery_and_prior_readback_sha_match='PASS',library_metadata_size_match='PASS',library_fresh_byte_readback='NOT_PERFORMED',zip_crc='PASS' if n else 'NA',zip_members=n,figure_members=fig,markdown_members=md,script_members=py,log_members=log,embedded_html_images=emb,library_file_id=loc['library_file_id'],previous_readback_dir=str(q.parent),manifest=dirname))
write_csv(O/'ARTIFACT_INVENTORY_PRIVATE.csv',artifacts)
# Select the already registered stage records, count entries, not distinct executable binaries or successful calculations.
files={'asset':'ASSET_REGISTER.csv','dataset':'DATASET_REGISTER.csv','script':'SCRIPT_REGISTER.csv','run':'RUN_REGISTER.csv','workflow':'WORKFLOW_REGISTER.csv','computation':'COMPUTATIONAL_ASSET_REGISTER.csv','issue':'OPEN_ISSUES.csv'}
stage_counts=[]
for stage in ('A01','A02','A03','A04','A05','A06'):
 row={'stage':stage}
 for kind,file in files.items():
  rr=read_csv(S/file)
  if kind in ('script','run','workflow'): ss=[r for r in rr if r['stage_id']==f'ES-M02-{stage}' or r['stage_id'].startswith(f'ES-M02-{stage}-')]
  elif kind=='computation':ss=[r for r in rr if r['computation_id'].startswith('ES-M02-'+stage+'-')]
  elif kind=='issue':ss=[r for r in rr if r['issue_id'].startswith('ES-M02-'+stage+'-')]
  elif kind=='asset':ss=[r for r in rr if r['asset_id']==f'LIT-ES-M02-{stage}-001']
  else:ss=[r for r in rr if r['parent_asset_id']==f'LIT-ES-M02-{stage}-001']
  row[kind+'_register_rows']=len(ss)
 stage_counts.append(row)
write_csv(P/'STAGE_REGISTER_COUNTS.csv',stage_counts)
# Copy authoritative public register pointers only. Do not publicize private Library IDs.
public_artifacts=[{k:v for k,v in r.items() if k not in ('library_file_id','previous_readback_dir')} for r in artifacts]
write_csv(P/'ARCHIVE_INDEX.csv',public_artifacts)
# Copy original private figures from checked ZIPs, without editing/re-rendering GIS.
figures={
 'A01_surface.png':('surface_v080','GIS_and_report/surface_comparison_PRIVATE.png'),
 'A02_landscape.png':('eval_base_v01','GIS_and_report/figures/landscape_candidates_PRIVATE.png'),
 'A03_PR03_correction.png':('PR03_correction_v011','correction/PR03_area_correction_PRIVATE.png'),
 'A04_environment.png':('en_v01','GIS_and_report/figures/energy_coverage_PRIVATE.png'),
 'A05_review_sites.png':('a05_v01','figures/review_sites_PRIVATE.png'),
 'A06_profiles.png':('a06_v01','figures/class_stock_flow_PRIVATE.png')}
(O/'figures').mkdir(exist_ok=True)
figure_index={}
for name,(folder,member) in figures.items():
 p=next(Path('private_delivery_'+folder).glob('*.zip'))
 with zipfile.ZipFile(p) as z:b=z.read(member)
 f=O/'figures'/name;f.write_bytes(b);assert hashlib.sha256(b).hexdigest()==sha(f)
 figure_index[name]={'source_archive':p.name,'member':member,'sha256':sha(f)}
# Reference only existing A05/A06 records, not recalculations.
p=Path('private_delivery_a05_v01/ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip')
with zipfile.ZipFile(p) as z:
 b=z.read('parallel_totals_PRIVATE.csv')
 (O/'A05_parallel_totals_REUSED_PRIVATE.csv').write_bytes(b)
result={'scope':cfg['scope'],'base_commit':cfg['base_commit'],'artifact_count':len(artifacts),'zip_count':sum(r['zip_crc']=='PASS' for r in artifacts),'html_count':sum(r['archive_name'].endswith('.html') for r in artifacts),'bytes':sum(r['bytes'] for r in artifacts),'zip_members':sum(r['zip_members'] for r in artifacts),'stage_counts':stage_counts,'selected_figure_originals':figure_index,'input_sources_sha256':{p.name:sha(p) for p in S.iterdir()},'recalculation_count':0,'note':'Library current metadata and historical materialized bytes checked against GitHub manifest; no fresh Library byte transfer; no Mac/Drive inspection; zip CRC and report embedded data decoding only, not browser rendering'}
(O/'INVENTORY_RESULT_PRIVATE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in result.items() if k not in ('input_sources_sha256','selected_figure_originals')},ensure_ascii=False,indent=2))
