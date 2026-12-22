from pathlib import Path
import hashlib,json,zipfile,shutil
D=Path(__file__).resolve().parent;out=D/'delivery';html=out/'ES-M02-EV03A_PRIVATE_report_v0.1.html';zpath=out/'ES-M02-EV03A_PRIVATE_agriculture_v0.1.zip';assert not html.exists() and not zpath.exists()
shutil.copyfile(D/'private/TECHNICAL_REPORT_JA.html',html)
files=sorted([p for s in ['private','public'] for p in (D/s).rglob('*') if p.is_file()]+[D/f for f in ['config.json','analyze_agriculture.py','make_report.py','package_results.py','analyze_PRIVATE.log','make_report.log']])
sha=lambda b:hashlib.sha256(b).hexdigest();m={str(p.relative_to(D)):sha(p.read_bytes()) for p in files}
with zipfile.ZipFile(zpath,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files:z.write(p,p.relative_to(D))
 z.writestr('SHA256SUMS.txt',''.join(f'{h}  {p}\n' for p,h in m.items()))
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None and set(z.namelist())==set(m)|{'SHA256SUMS.txt'}
 for p,h in m.items():assert sha(z.read(p))==h
 assert z.read('private/TECHNICAL_REPORT_JA.html')==html.read_bytes()
print(json.dumps({'members_verified':len(m),'archive':{'file':zpath.name,'bytes':zpath.stat().st_size,'sha256':sha(zpath.read_bytes())},'html':{'file':html.name,'bytes':html.stat().st_size,'sha256':sha(html.read_bytes())}},indent=2))
