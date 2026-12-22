from pathlib import Path
import zipfile,hashlib
r=Path('private_v04');p=Path('private_delivery_v04/ES-M02-A01_PRIVATE_diagnostic_v0.4.0.zip');records=[]
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(r.rglob('*')):
  if not f.is_file():continue
  n=str(f.relative_to(r));z.write(f,n);records.append((hashlib.sha256(f.read_bytes()).hexdigest(),n))
 z.writestr('SHA256SUMS.txt',''.join(h+'  '+n+'\n' for h,n in records))
 z.writestr('README_PRIVATE.txt','ES-M02-A01 v0.4.0 NEW derived outputs ONLY. Raw inputs, previous mosaic and OCR results retained in v0.2.1 and earlier private originals; not duplicated. Local displacement and candidate review not approved corrections or prices. Agent handoffs are private, restore each path according to manifest (workspace root). Code and configs in GitHub ES-M02-A01_v0.4. Do not republish.\n')
with zipfile.ZipFile(p) as z:
 assert z.testzip() is None
 for h,n in records:assert hashlib.sha256(z.read(n)).hexdigest()==h
print('PASS',len(records),'private entries',p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
