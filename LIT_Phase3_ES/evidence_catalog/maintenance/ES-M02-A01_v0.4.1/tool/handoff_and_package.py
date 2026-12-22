from pathlib import Path
import sys,json,hashlib,zipfile,base64,io
from lxml import html
from PIL import Image
from osgeo import gdal
import scipy,numpy
sys.path.insert(0,'ES-M02-A01_v0.3/tool')
from asset_gate import artifact,verify,disposition,fingerprint
r=Path.cwd();p=Path('ES-M02-A01_v0.4.1');q=Path('private_v041');c=json.loads((p/'tile_review_config.json').read_text())
def a(path,role):
 return artifact(r,str(path),role,'private' if str(path).startswith('private') else 'public')
s=a(p/'tile_review.py','script');conf=a(p/'tile_review_config.json','config');assert s['sha256'] in (p/'pre_run_sha256.txt').read_text() and conf['sha256'] in (p/'pre_run_sha256.txt').read_text()
inputs=[a(c[k],k) for k in ('mosaic','official','boundary','blue','red','tiles','local_results','fixed_transfer')]+[a(Path(c['review_dir'],f'tile_{i:02d}_PRIVATE.npz'),f'tile_{i}') for i in c['tile_ids']]
outputs=[a(f,f.name) for f in sorted(q.glob('*')) if f.is_file()]
m={'schema':'DM01-agent-handoff/0.1','stage':'ES-M02-A01-T05C','run_id':'ES-M02-A01-R69','method_version':'0.4.1','environment':{'python':sys.version.split()[0],'gdal':gdal.VersionInfo(),'numpy':numpy.__version__,'scipy':scipy.__version__},'policy_stamp':'diagnostic_only_no_price_no_threshold_approval','scripts':[s],'configs':[conf],'inputs':inputs,'outputs':outputs,'logs':[a(p/'tile_review_run.log','run_log'),a(p/'pre_run_sha256.txt','pre_run_hashes')],'validation':[a(p/'tile_review_summary.json','summary')],'execution_status':'DIAGNOSTIC_PASS','exit_status':0,'scientific_adoption':'diagnostic_only','decision':'municipal-conditioned fixed overlay; preserve false local peak; no adoption','known_limitations':[c['note'],'3m diagnostic distance, not independently validated accuracy; distant reference distances limited by tile margin']}
m['fingerprint']=fingerprint(m);verify(r,m);assert disposition(r,m,[m])=='REUSE'
(q/'HANDOFF_PRIVATE.json').write_text(json.dumps(m,indent=2)+'\n')
f=Path('private_delivery_v041/ES-M02-A01_PRIVATE_TECHNICAL_REPORT_JA_v0.4.1.html');doc=html.fromstring(f.read_bytes());images=doc.xpath('//img');assert len(images)==3;private_count=0
for im in images:
 typ,b64=im.get('src').split(',',1);buf=base64.b64decode(b64,validate=True)
 if 'svg+xml' in typ:assert buf==(p/'figures/01_municipal_conditioned.svg').read_bytes()
 else:
  name=im.getparent().xpath('./figcaption')[0].text_content().split('原本: ')[1];assert buf==(q/name).read_bytes();Image.open(io.BytesIO(buf)).load();private_count+=1
assert private_count==2
# Failed partial output retained by hash equivalence rather than duplicate file.
assert (Path('private_v041_failed/tile_05_fixed_comparison_PRIVATE.png').read_bytes()==(q/'tile_05_fixed_comparison_PRIVATE.png').read_bytes())
zpath=Path('private_delivery_v041/ES-M02-A01_PRIVATE_diagnostic_v0.4.1.zip');hashes={}
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(q.glob('*')):
  if f.is_file():z.write(f,f.name);hashes[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
 z.writestr('SHA256SUMS.txt',''.join(v+'  '+k+'\n' for k,v in hashes.items()))
 z.writestr('README_PRIVATE.txt','Private diagnostic evidence only, no approved price or absolute correction. Failed partial tile05 figure byte-identical to final; not duplicated. Code/manifest in ES-M02-A01_v0.4.1 on GitHub.')
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None
 for k,v in hashes.items():assert hashlib.sha256(z.read(k)).hexdigest()==v
summary={'run_id':m['run_id'],'fingerprint':m['fingerprint'],'verified_input_count':len(inputs),'verified_output_count':len(outputs),'disposition':'REUSE','private_html_images_byte_equal':private_count,'archive_files_verified':len(hashes),'failed_partial_figure_duplicate_verified':True,'browser_test':False,'scientific_adoption':'diagnostic_only'}
(p/'tool/handoff_validation.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
