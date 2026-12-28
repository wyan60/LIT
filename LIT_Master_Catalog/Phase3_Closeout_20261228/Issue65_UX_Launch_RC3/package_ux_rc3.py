from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from hashlib import sha256
import json,datetime,csv,io
R=Path('/mnt/data/LIT_I65_UX_NEXT'); V=R/'viewer'; OLD=Path('/mnt/data/LIT_I65_FINAL_RC2/LIT-P3-ISSUE65-FINAL-INTEGRATION_v1.0-rc2_20261228_PRIVATE.zip'); BASE=ZipFile(OLD)
version='v1.0-rc3'; stamp='20261228'; filename=f'LIT-P3-ISSUE65-UX-LAUNCH-{version}_{stamp}_PRIVATE.zip'
S=lambda p:sha256(Path(p).read_bytes()).hexdigest()
old={n:sha256(BASE.read(n)).hexdigest() for n in BASE.namelist() if n.startswith('viewer/') and not n.endswith('/')}
assert len(old)>=295
changes=[];added=[];removed=[]
for name,h in old.items():
 p=R/name
 if not p.exists(): removed.append(name)
 elif S(p)!=h: changes.append({'file':name,'before_sha256':h,'after_sha256':S(p)})
for p in V.rglob('*'):
 if p.is_file() and 'viewer/'+str(p.relative_to(V)) not in old:added.append('viewer/'+str(p.relative_to(V)))
assert len(changes)==4 and not removed and 'viewer/launch/index.html' in added,(len(changes),removed,added)
readme='''# LIT Phase3 RC3 — UI improvements & optional integrated launcher\n\nParent: v1.0-rc2 (full private Viewer). The existing `viewer/index.html` remains the default ES Viewer.\n\nTo open the optional integrated launch screen, start the existing local HTTP server and replace `/index.html` with `/launch/index.html`. AE and ES remain separate Viewer products. This launcher is an independent optional preview; choosing it as the new default requires a Mac UX acceptance and research director decision.\n\nDisplay-only: M02 inherits official Z03 names; M05 shows ES16 name next to codes; coefficient explorer presents 36 Japanese names while preserving IDs; M06 has an expandable FAQ with six examples using existing rule-based answers. Classification, values, NULL, statuses and official databases were not edited.\n\nMac check once: (1) M02 select Z03-7 打戻, (2) M05 confirm ES16 labels, (3) U01 select two series verify human names and changing diagram, (4) M06 click FAQ and see the current region's grounded reply, (5) launcher AE/ES hyperlinks.\n\nG1/G2 USER_REPORTED_PASS from previous version, detailed Mac C9 receipt not independently inspected; RC3 added UI still requires Mac regression. G3 formal freeze HOLD.\n'''
(V/'UX_RC3_README.md').write_text(readme,encoding='utf8')
(V/'UX_TEST_RESULTS.json').write_bytes((R/'UX_TEST_RESULTS.json').read_bytes())
added=['viewer/'+str(p.relative_to(V)) for p in V.rglob('*') if p.is_file() and 'viewer/'+str(p.relative_to(V)) not in old]
assert len(added)>=3
manifest={'schema':'LIT-P3-ISSUE65-UX-RC3-MANIFEST-v1','created_jst':'2026-12-28','parent_zip_sha256':S(OLD),'parent_member_count':len(old),'changed_parent_files':changes,'added_files':added,'removed_files':removed,'source_files':{}}
for p in sorted(V.rglob('*')):
 if p.is_file() and p.name!='PACKAGE_MANIFEST_UX_RC3.json':manifest['source_files']['viewer/'+str(p.relative_to(V))]={'sha256':S(p),'size':p.stat().st_size}
(V/'PACKAGE_MANIFEST_UX_RC3.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
OUT=R/filename
with ZipFile(OUT,'w',ZIP_DEFLATED,compresslevel=8) as zip:
 for n in BASE.namelist():
  p=R/n
  if n.startswith('viewer/') and p.is_file(): zip.write(p,n)
  else: zip.writestr(n,BASE.read(n))
 for n in sorted(added+['viewer/PACKAGE_MANIFEST_UX_RC3.json']): zip.write(R/n,n)
with ZipFile(OUT) as z:
 bad=z.testzip(); assert not bad,bad
 for name,obj in manifest['source_files'].items():assert sha256(z.read(name)).hexdigest()==obj['sha256']
 print('zip',OUT,OUT.stat().st_size,'sha',S(OUT),'entries',len(z.namelist()),'manifest',len(manifest['source_files']))
report={'parent_zip':OLD.name,'parent_sha256':S(OLD),'output_zip':filename,'output_sha256':S(OUT),'output_bytes':OUT.stat().st_size,'parent_file_count':len(old),'unchanged_parent':len(old)-len(changes),'changed':changes,'added':added,'removed':removed,'zip_members':len(ZipFile(OUT).namelist()),'manifest_checked':len(manifest['source_files']),'test_result':json.loads((R/'UX_TEST_RESULTS.json').read_text()),'http_test':'ENV_CONNECTION_REFUSED','mac_gui':'HOLD_UI_RC3','G1_G2_prior':'USER_REPORTED_PASS_RC2','G3':'FORMAL_FREEZE_HOLD','launcher':'OPTIONAL_PREVIEW_NOT_DEFAULT'}
(R/'BUILD_RESULT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
(R/'SHA256SUMS.txt').write_text(S(OUT)+'  '+filename+'\n')
