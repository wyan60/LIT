from pathlib import Path
import json,hashlib,shutil,zipfile,xml.etree.ElementTree as ET
D=Path(__file__).parent; O=D/'private'; P=D/'public'; T=D/'delivery'; T.mkdir(exist_ok=False)
def file_meta(p):return {'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
ET.parse(P/'development_checkpoint.svg')
assert (O/'figures'/'development_checkpoint.svg').read_bytes()==(P/'development_checkpoint.svg').read_bytes()
v=json.loads((O/'INVENTORY_RESULT_PRIVATE.json').read_text())
for k,m in v['selected_figure_originals'].items():assert file_meta(O/'figures'/k)['sha256']==m['sha256']
F={str(p.relative_to(O)):p for p in O.rglob('*') if p.is_file()}
F.update({'workflow/'+name:D/name for name in ['config.json','inventory.py','inventory.log','build_inventory_report.py','build_inventory_report.log','package_checkpoint.py']})
F.update({'public/'+p.name:p for p in P.iterdir() if p.is_file()})
zpath=T/'ES-M02_DM01_PRIVATE_checkpoint_v1.0.zip'
M={n:file_meta(p) for n,p in F.items()}
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,p in sorted(F.items()):z.write(p,n)
 z.writestr('SHA256_MANIFEST.json',json.dumps(M,ensure_ascii=False,indent=2))
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None
 assert set(z.namelist())==set(M)|{'SHA256_MANIFEST.json'}
 for n,m in M.items():assert hashlib.sha256(z.read(n)).hexdigest()==m['sha256']
rpath=T/'ES-M02_DM01_PRIVATE_checkpoint_report_v1.0.html';shutil.copy2(O/rpath.name,rpath)
result={'checkpoint':'ES-M02-DM01-CHECKPOINT-001','version':'1.0','date_JST':'2026-12-22','base_commit':v['base_commit'],'scope':v['scope'],'existing_artifact_inventory':{k:v[k] for k in ('artifact_count','zip_count','html_count','bytes','zip_members','stage_counts','recalculation_count')},'source_snapshots_sha256':{k:h for k,h in v['input_sources_sha256'].items() if k!='library_metadata.json'},'workflow':{n:file_meta(D/n) for n in ['config.json','inventory.py','inventory.log','build_inventory_report.py','build_inventory_report.log','package_checkpoint.py']},'private_artifacts':{p.name:file_meta(p) for p in (zpath,rpath)},'results':{'prior_local_readback_and_delivery_SHA_match':17,'current_library_metadata_name_and_size_match':17,'prior_zip_CRC_pass':8,'checkpoint_zip_CRC_and_member_hashes':len(M),'private_embedded_figures_exact':7,'public_embedded_figures_exact':1,'browser':'HOLD, previously missing executable; not rerun','mac_drive_direct':'not inspected this round','fresh_existing_library_byte_transfer':'not performed','scientific_approval':'not implied'},'decisions':['no upstream GIS or indicator calculation','no deletion overwrite or move','new report references previously verified existing archives, no full GIS data duplicated','existing issue IDs authoritative; consolidated inventory not a second issues register','Nexus and generic toolization deferred to their stages'],'next':'independent review of 20 diagnostic candidates then stratified truth sample design, indicator validity and user approval; update only needed dependencies'}
(P/'RUN_MANIFEST.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
for f in ['ARCHIVE_INDEX.csv','STAGE_REGISTER_COUNTS.csv','RUN_MANIFEST.json']:
 assert (P/f).is_file()
print(json.dumps(result['results'],ensure_ascii=False,indent=2));print(json.dumps(result['private_artifacts'],indent=2))
