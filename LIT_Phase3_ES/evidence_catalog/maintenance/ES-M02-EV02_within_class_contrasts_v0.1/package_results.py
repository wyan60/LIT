from pathlib import Path
import shutil, zipfile, hashlib, json
root=Path(__file__).resolve().parent
dst=root/'delivery'; dst.mkdir(exist_ok=True)
html=dst/'ES-M02-EV02_PRIVATE_report_v0.1.html'
archive=dst/'ES-M02-EV02_PRIVATE_within_class_contrasts_v0.1.zip'
assert not html.exists() and not archive.exists()
shutil.copyfile(root/'private/TECHNICAL_REPORT_JA.html',html)
files=sorted([p for d in ['private','public'] for p in (root/d).rglob('*') if p.is_file()]+[root/x for x in ['config.json','select_cases.py','render_cases.py','make_report.py','package_results.py','select_cases_PRIVATE.log','render_cases.log','make_report.log']])
sha=lambda b:hashlib.sha256(b).hexdigest()
manifest={str(p.relative_to(root)):sha(p.read_bytes()) for p in files}
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files: z.write(p,p.relative_to(root))
 z.writestr('SHA256SUMS.txt',''.join(f'{v}  {k}\n' for k,v in manifest.items()))
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 assert set(z.namelist())==set(manifest)|{'SHA256SUMS.txt'}
 for k,v in manifest.items():assert sha(z.read(k))==v,k
 assert z.read('private/TECHNICAL_REPORT_JA.html')==html.read_bytes()
print(json.dumps({'members_verified':len(manifest),'archive':{'file':archive.name,'bytes':archive.stat().st_size,'sha256':sha(archive.read_bytes())},'html':{'file':html.name,'bytes':html.stat().st_size,'sha256':sha(html.read_bytes())}},indent=2))
