from pathlib import Path
import zipfile,hashlib,json,shutil
D=Path(__file__).resolve().parent
P=D/'private'; U=D/'public'; O=D/'delivery'
out=O/'ES-M02_DM01_PRIVATE_result_catalog_v2.0.zip'
report=O/'ES-M02_DM01_PRIVATE_result_catalog_report_v2.0.html'
shutil.copyfile(P/'TECHNICAL_REPORT_JA.html',report)
assert not out.exists()
files={}
for f in P.rglob('*'):
 if f.is_file():files[str(f.relative_to(P))]=f
for f in U.rglob('*'):
 if f.is_file():files['public/'+str(f.relative_to(U))]=f
for name in ['config.json','build_catalog.py','build_catalog.log','register_counts.py','register_counts.log','package_catalog.py']:
 files['workflow/'+name]=D/name
with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,p in sorted(files.items()):z.write(p,n)
 manifest={n:{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for n,p in files.items()}
 z.writestr('SHA256_MANIFEST.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 for n,m in manifest.items():assert hashlib.sha256(z.read(n)).hexdigest()==m['sha256']
 assert z.read('TECHNICAL_REPORT_JA.html')==report.read_bytes()
 print('ZIP members',len(z.namelist()),'all member SHA and CRC PASS; standalone HTML byte equal')
for f in [out,report]:print(f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest())
