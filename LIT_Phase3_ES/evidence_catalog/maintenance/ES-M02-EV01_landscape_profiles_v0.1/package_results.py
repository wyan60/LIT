from pathlib import Path
import zipfile,json,hashlib,shutil
D=Path(__file__).resolve().parent; P=D/'private'; U=D/'public'; O=D/'delivery'
f=O/'ES-M02-EV01_PRIVATE_landscape_profiles_v0.1.zip'; h=O/'ES-M02-EV01_PRIVATE_report_v0.1.html'
assert not f.exists() and not h.exists()
shutil.copyfile(P/'TECHNICAL_REPORT_JA.html',h)
files={str(p.relative_to(P)):p for p in P.rglob('*') if p.is_file()}
files.update({'public/'+str(p.relative_to(U)):p for p in U.rglob('*') if p.is_file()})
for n in ['profile_eval.py','profile_eval_PRIVATE.log','profile_eval_public.log','make_report.py','make_report.log','make_report_v0.1.1.py','make_report_v0.1.1.log','config.json','package_results.py']:
 files['workflow/'+n]=D/n
files.update({'attempt_01/'+str(p.relative_to(D/'attempt_01')):p for p in (D/'attempt_01').rglob('*') if p.is_file()})
manifest={n:dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size) for n,p in files.items()}
with zipfile.ZipFile(f,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,p in files.items():z.write(p,n)
 z.writestr('SHA256_MANIFEST.json',json.dumps(manifest,ensure_ascii=False,indent=2))
with zipfile.ZipFile(f) as z:
 assert z.testzip() is None
 for n,r in manifest.items():assert hashlib.sha256(z.read(n)).hexdigest()==r['sha256']
 assert z.read('TECHNICAL_REPORT_JA.html')==h.read_bytes()
 print('PASS',len(z.namelist()),'ZIP members SHA/CRC + standalone HTML equality')
for p in [f,h]:print(p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
