from pathlib import Path
import hashlib,json,zipfile,datetime,subprocess,os
D=Path('/mnt/data/k1k2_v02')
files=[p for p in sorted(D.iterdir()) if p.is_file() and p.suffix in ('.csv','.json','.svg','.md','.html','.pdf','.py') and p.name not in ('PACKAGE_MANIFEST.json',)]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
manifest={'asset_id':'LIT-KC-K1K2-CONSOLIDATION-002','version':'v0.2','date_jst':'2026-12-27','scope':'K1/K2 evidence-only review candidate, no original modification','source_archives':json.loads((D/'INPUT_ARCHIVE_SHA256.json').read_text()),'outputs':[{'path':p.name,'sha256':sha(p),'size_bytes':p.stat().st_size} for p in files], 'status':{'structural_validation':'18/18 PASS','research_director':'HOLD','science':'HOLD','database_viewer':'UNCHANGED','K3_K4':'NOT_STARTED','shadow':'NO_GO'}}
(D/'PACKAGE_MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
files.append(D/'PACKAGE_MANIFEST.json')
(D/'SHA256SUMS.txt').write_text(''.join(f'{sha(p)}  {p.name}\n' for p in files),encoding='utf-8')
files.append(D/'SHA256SUMS.txt')
Z=Path('/mnt/data/LIT-KC-K1K2-CONSOLIDATION-002_v0.2_20261227_PRIVATE.zip')
with zipfile.ZipFile(Z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
 for p in files:z.write(p,p.name)
with zipfile.ZipFile(Z) as z:
 assert z.testzip() is None
 for l in (D/'SHA256SUMS.txt').read_text().splitlines():
  h,n=l.split('  ',1)
  assert hashlib.sha256(z.read(n)).hexdigest()==h,(n,'sha mismatch')
print('ZIP',Z,Z.stat().st_size,sha(Z),'members',len(files),'internal manifest',len(manifest['outputs']))
