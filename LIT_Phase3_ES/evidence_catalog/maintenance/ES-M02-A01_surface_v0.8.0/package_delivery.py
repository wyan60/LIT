from pathlib import Path
from html.parser import HTMLParser
import hashlib,json,sys,zipfile,base64,platform,shutil
from PIL import Image
from osgeo import gdal
import numpy,scipy,matplotlib
p=Path(__file__).parent;c=json.loads(Path(sys.argv[1]).read_text());o=Path(c['output']);render=Path('private_surface_v080_render')
def h(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def meta(f):f=Path(f);return {'sha256':h(f),'bytes':f.stat().st_size}
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.img=[];self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='img':self.img.append(a['src'])
  if tag=='a' and 'href' in a:self.links.append(a['href'])
# Record actual failed browser invocation. Final report figures were individually viewed.
note='図版3点は原本と埋込画像のバイト一致を確認し、図版を目視確認した。HTMLはローカルChromiumの実行ファイル欠落でブラウザ描画未検証。Markdownの図版相対リンクとHTMLの画像埋込・構造を静的検証。'
md=o/'TECHNICAL_REPORT_JA.md';ht=o/'TECHNICAL_REPORT_JA.html'
if note not in md.read_text():md.write_text(md.read_text()+'\n## 表示確認\n'+note+'\n')
if note not in ht.read_text():ht.write_text(ht.read_text().replace('</body>','<h2>表示確認</h2><p>'+note+'</p></body>'))
v=Parser();v.feed(ht.read_text());images=['surface_comparison_PRIVATE.png','parcel_comparison_PRIVATE.png','parcel_local_detail_PRIVATE.png']
assert len(v.img)==3 and len(v.links)==0
for link,filename in zip(v.img,images):
 assert link.startswith('data:image/png;base64,') and base64.b64decode(link.split(',',1)[1])==(o/filename).read_bytes()
 with Image.open(o/filename) as im:im.verify()
 assert '('+filename+')' in md.read_text()
vv=json.loads((o/'validation.json').read_text());vv.update({'browser_render':'HOLD_missing_Chromium_executable','html_static_img_bytes_equal':3,'markdown_relative_links_verified':3,'html_external_links':0,'report_figures_viewed':3,'browser_failure_log':'chromium.log','report_initial_failure':'Z03=3 no valid AE cells; assertion expecting 32 replaced by coverage check; surface unchanged','report_revisions':'r1 corrected coverage; r2 cropped parcel figure; r3 renders actual vector polygon'})
(o/'validation.json').write_text(json.dumps(vv,indent=2));shutil.copy2(render/'chromium.log',p/'chromium.log')
inputs={k:meta(v) for k,v in c.items() if isinstance(v,str) and Path(v).is_file()}
for suf in ('.shx','.dbf'):inputs['parcel_polygon'+suf]=meta(Path(c['parcel_polygon']).with_suffix(suf))
inputs['source_preflight_audit_script']=meta('ES-M02-A01_surface_v0.8-preflight/parcel_audit.py')
manifest={'version':'0.8.0-diagnostic','date_jst':'2026-12-22','environment':{'python':platform.python_version(),'gdal':gdal.VersionInfo(),'numpy':numpy.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__},'inputs':inputs,'input_paths':c,'decisions':{'REUSE':['official R8 13882 features; 115833 10m grid values and distances and IDs','v0.7.2 553 road proposals and labels','v0.7.3 relative alignment','v0.8-preflight original parcel archive/CRS diagnostic','N03 and existing Z03 / Fine15'],'UPDATE':['municipal nearest valued road raster for non-Fujisawa only','integrated priced segment GPKG/Shapefile'],'NEW':['nearest line to whole Chigasaki parcel including second distinct price','rasterized unique parcel assignment and comparison','Z03 × Fine15 diagnostics with missing zone explicit','private report with three figures'],'HOLD':['18 low-quality proposals','unit approval','absolute location & parcel datum / frontage / licence','distance threshold','IDW alternative','Viewer integration','final 16-class and homogeneous polygon aggregation']},'runs':[{'script':'build_surface.py','exit':0,'log':'surface_run.log','validation':'exact geometric distance 150 sample; official grid and output readback'},{'script':'build_parcels.py','exit':0,'log':'parcel_run.log','validation':'101 brute force parcel checks; 8 geometry repairs selected'},{'script':'build_report.py','exit':1,'log':'report_run.log','reason':'incorrect expectation of 32 valid zones; Z03=3 has 0 valid cells'},{'script':'build_report_r1.py','exit':0,'log':'report_run_r1.log','validation':'31 valid zones + Z03 coverage CSV'},{'script':'build_report_r2.py','exit':0,'log':'report_run_r2.log','validation':'plot crop and local scale'},{'script':'build_report_r3.py','exit':0,'log':'report_run_r3.log','validation':'vector parcel fill and original figure verification'},{'script':'package_delivery.py','exit':0,'validation':'HTML static and output checks; browser executable missing'}],'code_log_hashes':{q.name:meta(q) for q in p.iterdir() if q.is_file() and q.name!='RUN_MANIFEST.json'},'output_hashes':{q.name:meta(q) for q in o.iterdir() if q.is_file()}}
(p/'RUN_MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False))
out=Path('private_delivery_surface_v080');out.mkdir(exist_ok=True)
report=out/'ES-M02-A01_PRIVATE_landprice_surface_report_v0.8.0.html';shutil.copy2(ht,report)
pack=out/'ES-M02-A01_PRIVATE_landprice_surface_v0.8.0.zip'
with zipfile.ZipFile(pack,'w',zipfile.ZIP_DEFLATED) as z:
 for q in sorted(p.iterdir()):
  if q.is_file():z.write(q,'workflow/'+q.name)
 for q in sorted(o.iterdir()):
  if q.is_file():z.write(q,'GIS_and_report/'+q.name)
with zipfile.ZipFile(pack) as z:
 assert z.testzip() is None
 # Each archive member equals the original.
 for name in z.namelist():
  folder,file=name.split('/',1);assert z.read(name)==((p if folder=='workflow' else o)/file).read_bytes()
receipt={q.name:meta(q) for q in [pack,report]};print(json.dumps(receipt,indent=2))
