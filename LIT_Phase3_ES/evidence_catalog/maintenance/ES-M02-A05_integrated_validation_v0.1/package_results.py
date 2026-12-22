from pathlib import Path
import hashlib,json,zipfile,re,base64,gzip,sqlite3
from html.parser import HTMLParser
out=Path('private_a05_v01'); code=Path('ES-M02-A05_integrated_validation_v0.1'); d=Path('private_delivery_a05_v01');d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
class Check(HTMLParser):
 def __init__(self):super().__init__();self.images=[]
 def handle_starttag(self,tag,attrs):
  if tag=='img':self.images.append(dict(attrs)['src'])
r=Check();r.feed((out/'ES-M02-A05_PRIVATE_validation_report_v0.1.html').read_text())
assert len(r.images)==3
originals={p.read_bytes() for p in (out/'figures').iterdir()}
assert all(base64.b64decode(s.split(',',1)[1]) in originals for s in r.images)
view=out/'ES-M02-A05_PRIVATE_evaluation_viewer_v0.1.html'
m=re.search('<script id="data"[^>]*>(.*?)</script>',view.read_text(),re.S)
assert gzip.decompress(base64.b64decode(m[1]))==(out/'viewer_payload_PRIVATE.json').read_bytes()
with sqlite3.connect(out/'evaluation_PRIVATE.sqlite') as conn: assert conn.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
for p in [view,out/'ES-M02-A05_PRIVATE_validation_report_v0.1.html']:
 (d/p.name).write_bytes(p.read_bytes());assert sha(d/p.name)==sha(p)
files={str(p.relative_to(out)):p for p in out.rglob('*') if p.is_file()}
files.update({'workflow/'+str(p.relative_to(code)):p for p in code.rglob('*') if p.is_file() and p.name not in ('package_results.log','RUN_MANIFEST.json')})
manifest={n:{'sha256':sha(p),'bytes':p.stat().st_size} for n,p in files.items()}
z=d/'ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip'
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as f:
 for n,p in files.items():f.write(p,n)
 f.writestr('ARCHIVE_MANIFEST.json',json.dumps(manifest,ensure_ascii=False,indent=2))
with zipfile.ZipFile(z) as f:
 assert f.testzip() is None
 for n,h in manifest.items():assert hashlib.sha256(f.read(n)).hexdigest()==h['sha256']
print(json.dumps({'status':'PASS','verified_members':len(files),'private_figures_embedded':3,'viewer_gzip_exact':True,'sqlite_integrity':'ok','archive':{'name':z.name,'bytes':z.stat().st_size,'sha256':sha(z)}},ensure_ascii=False))
