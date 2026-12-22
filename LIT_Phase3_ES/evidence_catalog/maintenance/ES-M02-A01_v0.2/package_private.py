from pathlib import Path
import zipfile,hashlib,json
root=Path('private_v02'); d=Path('private_delivery_v02')
z=d/'ES-M02-A01_PRIVATE_diagnostic_v0.2.1.zip'
groups=['crs_boundary','image_reconcile/output_v021','image_reconcile/remosaic_v021','modern_grid','modern_sensitivity','ocr','report_figures','sensitivity','viewer','viewer_v021']
f=[]
for group in groups:
 for p in (root/group).rglob('*'):
  if not p.is_file() or p.name.endswith('_source.png') or p.suffix=='.pyc':continue
  f.append(p)
print('Private entries:',len(f))
checks=[]
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as out:
 for p in sorted(set(f)):
  rel=str(p.relative_to(root))
  out.write(p,rel)
  checks.append((hashlib.sha256(p.read_bytes()).hexdigest(),rel))
 out.writestr('SHA256SUMS.txt',''.join(h+'  '+s+'\n' for h,s in checks))
 out.writestr('README_PRIVATE.txt','ES-M02-A01 v0.2.1 PRIVATE diagnostics. Do not publish. Formal price cells: 0.\nOriginal capture ZIPs, source road shapefile and previous baseline inputs are retained in existing Library; not duplicated. Reproduction code in GitHub ES-M02-A01_v0.2, see RUN_MANIFEST. Viewer preview standalone in viewer_v021; browser not tested. All locations and raw attributes remain private.\n')
with zipfile.ZipFile(z) as f:
 assert f.testzip() is None
 for h,n in checks:assert hashlib.sha256(f.read(n)).hexdigest()==h
print('Verified',len(checks),'entries, archive bytes',z.stat().st_size,hashlib.sha256(z.read_bytes()).hexdigest())
