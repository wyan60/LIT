"""DM01 closeout read-only asset audit. Never reruns geoprocessing or changes frozen GIS."""
from pathlib import Path
import csv,json,hashlib,zipfile,collections,re,sys
ROOT=Path('.');OUT=Path('private_DM01_closeout');OUT.mkdir(exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def fsha(p):return sha(p.read_bytes())
def write_csv(p,rows):
 if not rows:return
 with p.open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
groups=[
('0.5.1','private_delivery_surface_v051','private_readback_surface_v051',['ES-M02-A01_surface_v0.5','ES-M02-A01_surface_v0.5.1'],'scripts/'),
('0.6.2','private_delivery_extract_v062','private_readback_extract_v062',['ES-M02-A01_extract_v0.6','ES-M02-A01_extract_v0.6.1','ES-M02-A01_extract_v0.6.2'],'scripts/'),
('0.7','private_delivery_extract_v07','private_readback_extract_v07',['ES-M02-A01_extract_v0.7'],'scripts/'),
('0.7.1','private_delivery_extract_v071','private_readback_extract_v071',['ES-M02-A01_extract_v0.7.1'],'code_and_report/'),
('0.7.2','private_delivery_extract_v072','private_readback_extract_v072',['ES-M02-A01_extract_v0.7.2'],'code_and_report/'),
('0.7.3','private_delivery_extract_v073','private_readback_extract_v073',['ES-M02-A01_extract_v0.7.3'],'code_and_report/'),
('0.8-preflight','private_delivery_surface_v08_preflight','private_readback_surface_v08_preflight',['ES-M02-A01_surface_v0.8-preflight'],''),
('0.8.0','private_delivery_surface_v080','private_readback_surface_v080',['ES-M02-A01_surface_v0.8.0'],'workflow/')]
members=[];archives=[];scripts=[];logs=[];stored=collections.defaultdict(list);scoped=[]
for ver,delivery,rb,dirs,prefix in groups:
 zz=list(Path(delivery).glob('*.zip'));hh=list(Path(delivery).glob('*.html'));assert len(zz)==len(hh)==1
 z,h=zz[0],hh[0]
 for p,kind in [(z,'zip'),(h,'html')]:
  readback=Path(rb)/p.name;assert readback.is_file() and p.read_bytes()==readback.read_bytes(),p
  archives.append({'version':ver,'artifact':p.name,'kind':kind,'bytes':p.stat().st_size,'sha256':fsha(p),'readback_byte_equal':True,'member_count':0})
 with zipfile.ZipFile(z) as a:
  assert a.testzip() is None
  allnames=a.namelist();archives[-2]['member_count']=len(allnames)
  for it in a.infolist():
   if it.is_dir():continue
   data=a.read(it);s=sha(data);members.append({'version':ver,'archive':z.name,'member':it.filename,'bytes':len(data),'sha256':s});stored[s].append((z.name,it.filename))
  # Compare each actual local Python/code/config/log to the archived byte string.
  for directory in dirs:
   scoped.append(Path(directory));vv=directory.split('_v')[-1]
   for p in sorted(Path(directory).glob('*')):
    if not p.is_file() or p.suffix not in ('.py','.log','.json'):continue
    if p.suffix=='.json' and p.name not in ('config.json','inputs.json','RUN_MANIFEST.json'):continue
    candidates=[prefix+directory+'/'+p.name,prefix+p.name]
    found=[n for n in candidates if n in allnames]
    if len(found)>1:raise AssertionError((p,found))
    match=found[0] if found else ''
    exact=bool(match and sha(a.read(match))==fsha(p))
    if p.suffix=='.py':
     # Match log by name; preflight audit has generic run.log;
     # v0.5.1 build_surface failed using attempt1 log (actual file archived).
     lname=p.stem+'.log'
     if vv=='0.8-preflight' and p.name=='parcel_audit.py':lname='run.log'
     if vv=='0.5.1' and p.name=='build_surface.py':lname='build_surface_attempt1.log'
     if vv=='0.8.0':
      lname={'build_surface.py':'surface_run.log','build_parcels.py':'parcel_run.log','build_report.py':'report_run.log','build_report_r1.py':'report_run_r1.log','build_report_r2.py':'report_run_r2.log','build_report_r3.py':'report_run_r3.log'}.get(p.name,lname)
     lp=Path(directory)/lname;log=''
     fail=False
     if lp.is_file():
      for q in (prefix+directory+'/'+lname,prefix+lname):
       if q in allnames and sha(a.read(q))==fsha(lp):log=q;break
      fail='Traceback (most recent call last)' in lp.read_text(errors='replace')
     state='archived_code_with_failure_log' if fail and log else 'archived_code_with_log' if log else 'archived_code_no_matching_log'
     if not exact:state='unarchived_or_differs'
     scripts.append({'version':vv,'script':p.name,'code_locator':str(p),'archive':z.name,'member':match,'bytes':p.stat().st_size,'sha256':fsha(p),'byte_equal_local':exact,'log_member':log,'log_sha256':fsha(lp) if log else '', 'run_evidence':state,'exit_status':'not_recorded_in_log','review':'pending'})
    elif p.suffix=='.log':logs.append({'version':vv,'log':p.name,'archive':z.name,'member':match,'bytes':p.stat().st_size,'sha256':fsha(p),'byte_equal_local':exact,'failure_traceback':('Traceback (most recent call last)' in p.read_text(errors='replace'))})
  # HTML exact match within ZIP (independent saved file) or report included as different name.
  hs=fsha(h);archives[-1]['embedded_zip_copy_byte_equal']=any(sha(a.read(n))==hs for n in allnames if n.lower().endswith('.html'))
  archives[-2]['embedded_zip_copy_byte_equal']=''
# Additional preserved existing assets in scope (intermediate state). Compare by byte content, not name.
scoped += [Path(x) for x in ['private_surface_v05','private_surface_v051','private_extract_v06','private_extract_v061','private_extract_v062','private_extract_v07','private_extract_v071','private_extract_v072','private_extract_v072_pre_template','private_extract_v073','private_surface_v080']]
missing=[];present=0;scopefiles=[]
# receipt and auxiliary validation records can be preserved; only original data inputs excluded as already separate assets.
for d in sorted(set(scoped)):
 for f in sorted(d.rglob('*')):
  if not f.is_file():continue
  s=fsha(f);matches=stored.get(s,[])
  scopefiles.append({'path':str(f),'bytes':f.stat().st_size,'sha256':s,'archive_hits':len(matches),'archive_locator':';'.join(x+'::'+y for x,y in matches[:3])})
  if matches:present+=1
  else:missing.append({'path':str(f),'bytes':f.stat().st_size,'sha256':s,'decision':'preserve_in_supplement_byte_exact'})
for r in archives:r.setdefault('embedded_zip_copy_byte_equal','')
write_csv(OUT/'archive_register_PRIVATE.csv',archives)
write_csv(OUT/'archive_member_register_PRIVATE.csv',members)
write_csv(OUT/'script_register_PRIVATE.csv',scripts)
write_csv(OUT/'log_register_PRIVATE.csv',logs)
write_csv(OUT/'scoped_file_register_PRIVATE.csv',scopefiles)
write_csv(OUT/'unarchived_file_register_PRIVATE.csv',missing)
summary={'archives':len(archives)//2,'html_reports':len(archives)//2,'zip_members':len(members),'local_scoped_files':len(scopefiles),'local_already_archived':present,'local_unarchived':len(missing),'unarchived_bytes':sum(x['bytes'] for x in missing),'script_instances':len(scripts),'distinct_script_sha256':len({x['sha256'] for x in scripts}),'script_byte_equal_archive':sum(x['byte_equal_local'] for x in scripts),'log_files':len(logs),'log_byte_equal_archive':sum(x['byte_equal_local'] for x in logs),'logs_with_failure_traceback':sum(x['failure_traceback'] for x in logs),'scripts_with_matching_log':sum(bool(x['log_member']) for x in scripts),'archive_checks':'all ZIP/HTML delivery and existing Library readback bytes equal; all ZIP members read & CRC verified; no GIS processing','missing_summary':dict(collections.Counter(Path(x['path']).parts[0] for x in missing)),'scope':'v0.5–v0.8.0 local code and derived assets; earlier v0.1–v0.4.1 catalog referenced, not re-run or fully reaudited. Original sources and earlier raw captures not recopied.'}
(OUT/'inventory_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False));print(json.dumps(summary,indent=2))
print('unarchived assets (largest):')
for r in sorted(missing,key=lambda x:x['bytes'],reverse=True)[:15]:print(r['path'],r['bytes'])
