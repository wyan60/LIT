from pathlib import Path
import shutil,zipfile,hashlib,json
D=Path(__file__).resolve().parent
out=D/'delivery';html=out/'ES-M02-EV03_PRIVATE_report_v0.1.html';archive=out/'ES-M02-EV03_PRIVATE_tradeoffs_v0.1.zip'
assert not html.exists() and not archive.exists()
shutil.copyfile(D/'private/TECHNICAL_REPORT_JA.html',html)
files=sorted(set([x for sub in ['private','public','attempt_01','attempt_02'] for x in (D/sub).rglob('*') if x.is_file()]+[D/x for x in ['config.json','analyze.py','make_report.py','make_report_v0.1.1.py','make_report_v0.1.2.py','package_results.py','analyze_PRIVATE.log','make_report.log','make_report_v0.1.1.log','make_report_v0.1.2.log']]))
sha=lambda b:hashlib.sha256(b).hexdigest()
m={str(p.relative_to(D)):sha(p.read_bytes()) for p in files}
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files:z.write(p,p.relative_to(D))
 z.writestr('SHA256SUMS.txt',''.join(f'{v}  {k}\n' for k,v in m.items()))
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None and set(z.namelist())==set(m)|{'SHA256SUMS.txt'}
 for k,v in m.items():assert sha(z.read(k))==v
 assert z.read('private/TECHNICAL_REPORT_JA.html')==html.read_bytes()
print(json.dumps({'members_verified':len(m),'archive':{'file':archive.name,'bytes':archive.stat().st_size,'sha256':sha(archive.read_bytes())},'html':{'file':html.name,'bytes':html.stat().st_size,'sha256':sha(html.read_bytes())}},indent=2))
