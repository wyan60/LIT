from pathlib import Path
import hashlib,json,zipfile,shutil
D=Path(__file__).resolve().parent;out=D/'delivery'
h=out/'ES-M02-EV_DM01_PRIVATE_validation_closeout_report_v1.0.html'
zpath=out/'ES-M02-EV_DM01_PRIVATE_validation_closeout_v1.0.zip'
assert not h.exists() and not zpath.exists()
shutil.copyfile(D/'private/TECHNICAL_REPORT_JA.html',h)
files=sorted([p for s in ['private','public'] for p in (D/s).rglob('*') if p.is_file()]+[D/f for f in ['config.json','collect_sources.py','make_report.py','package_results.py','collect_sources.log','make_report.log']])
sha=lambda b:hashlib.sha256(b).hexdigest()
m={str(p.relative_to(D)):sha(p.read_bytes()) for p in files}
with zipfile.ZipFile(zpath,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files:z.write(p,p.relative_to(D))
 z.writestr('SHA256SUMS.txt',''.join(f'{v}  {k}\n' for k,v in m.items()))
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None and set(z.namelist())==set(m)|{'SHA256SUMS.txt'}
 for f,s in m.items():assert sha(z.read(f))==s
 assert z.read('private/TECHNICAL_REPORT_JA.html')==h.read_bytes()
print(json.dumps({'members_verified':len(m),'archive':{'file':zpath.name,'bytes':zpath.stat().st_size,'sha256':sha(zpath.read_bytes())},'html':{'file':h.name,'bytes':h.stat().st_size,'sha256':sha(h.read_bytes())}},indent=2))
