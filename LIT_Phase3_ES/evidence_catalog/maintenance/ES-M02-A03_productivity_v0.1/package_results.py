import sys,json,hashlib,zipfile
from pathlib import Path
root=Path(sys.argv[1]);o=Path('private_pr_v01');dest=Path('private_delivery_pr_v01');dest.mkdir(exist_ok=False)
def info(path):return {'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
files={}
for p in o.rglob('*'):
 if p.is_file():files['GIS_and_report/'+str(p.relative_to(o))]=p
for p in root.glob('*'):
 if p.is_file() and p.name!='package_results.log':files['workflow/'+p.name]=p
for p in (root/'inputs').glob('*'):files['workflow/inputs/'+p.name]=p
for p in (root/'public').glob('*'):files['public_report/'+p.name]=p
m={'stage':'ES-M02-A03','version':'0.1','input_manifest':json.loads((root/'INPUT_MANIFEST.json').read_text()),'member_hashes':{k:info(p) for k,p in files.items()},'runs':[{'script':name+'.py','exit':0,'log':name+'.log'} for name in ['prepare_manifest','evaluate_productivity','make_report']]+[{'script':'package_results.py','exit':'recorded_externally_after_completion','log':'package_results.log'}],'validation':json.loads((o/'validation.json').read_text()),'decision':'All PR scenarios diagnostic; no auto-use of GH K19 HOLD; no approved prices; A01/A02 unaffected. Existing baseline current GitHub snapshot SHA matched. Figures visually inspected all four.'}
z=dest/'ES-M02-A03_PRIVATE_productivity_v0.1.zip'
with zipfile.ZipFile(z,'x',zipfile.ZIP_DEFLATED) as a:
 for k,p in files.items():a.write(p,k)
 a.writestr('RUN_MANIFEST.json',json.dumps(m,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(z) as a:
 assert a.testzip() is None
 for k,p in files.items():assert a.read(k)==p.read_bytes(),k
h=dest/'ES-M02-A03_PRIVATE_productivity_report_v0.1.html';h.write_bytes((o/'TECHNICAL_REPORT_JA.html').read_bytes())
print(json.dumps({'archive':info(z),'html':info(h),'members':len(files)+1,'crc_member_bytes_match':True,'note':'package log separately saved'},ensure_ascii=False))
