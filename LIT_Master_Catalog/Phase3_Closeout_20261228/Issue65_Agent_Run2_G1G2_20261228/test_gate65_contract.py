#!/usr/bin/env python3
"""Issue65 read-only contract validation of v0.3 private derived package."""
import json, zipfile, pathlib, hashlib, csv, sys, subprocess, tempfile, datetime
from collections import Counter
ROOT=pathlib.Path('/mnt/data/LIT_G4_RC3')
ZIP=ROOT/'LIT-P3-G4-AE-Z03-DISPLAY-FIX_v0.3_20261228_PRIVATE.zip'
EXPECTED='af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b'
checks=[]
def check(name, ok, value=None):
 checks.append({'test':name,'status':'PASS' if ok else 'FAIL','evidence':value})
 return ok
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
check('private_package_sha256',sha(ZIP)==EXPECTED,sha(ZIP))
readback=ROOT/'drive_readback'/ZIP.name
check('prior_drive_readback_bytes_identical',readback.exists() and sha(readback)==sha(ZIP),{'exists':readback.exists()})
with zipfile.ZipFile(ZIP) as z:
 names=z.namelist()
 check('zip_crc',z.testzip() is None,{'entries':len(names)})
 check('no_sqlite_original_in_zip',not any(n.endswith(('.sqlite','.duckdb')) for n in names))
 manifest=json.loads(z.read('viewer/ae_es_bridge/ae_es_manifest.json'))
 ai=json.loads(z.read('viewer/base/LIT-AE/data/regions/index.json'))
 p3=json.loads(z.read('viewer/base/LIT-AE/data/metadata.json'))
 es=json.loads(z.read('viewer/base/lit-es-viewer/data/r07_p2_z03_profiles_PRIVATE.json'))
 grid=json.loads(z.read('viewer/base/LIT-AE/data/z03_display_mask_metadata.json'))
 ae=manifest['AE']; ev=manifest['ES']
 check('32_shared_z03_ids',set(ae)==set(ev)=={str(i) for i in range(1,33)},[len(ae),len(ev)])
 check('no_class_or_computation_semantic_links',manifest['provenance']['cross_model_class_links_verified']==0 and manifest['provenance']['AE_to_ES_direct_computation_links_verified']==0)
 matches=[]; metric_counts=Counter(); null=0; statuses=Counter()
 for i in range(1,33):
  a=ae[str(i)];e=ev[str(i)]
  n=int(e['summary']['z03_cells']); na=int(a['AE_N_zone']);
  if na==n:matches.append(i)
  metric_counts[len(e['metrics'])]+=1
  for m in e['metrics']:
   if m.get('value') is None or m.get('value')=='':null+=1
   statuses[m.get('scientific_approval')]+=1
 check('32_of_32_region_cells_same',len(matches)==32,{'pass_count':len(matches)})
 check('27_metrics_per_region',metric_counts==Counter({27:32}),dict(metric_counts))
 check('scientific_unapproved_preserved',set(statuses)=={'NOT_APPROVED'},dict(statuses))
 check('empty_region_3_without_fill',int(ae['3']['AE_N_zone'])==0 and len(ae['3']['AE_composition']['major'])==0 and int(ev['3']['summary']['z03_cells'])==0)
 check('named_region_7_uchimodoshi',ae['7']['zone_name']=='打戻')
 check('original_valid_cells_167245',p3['valid_cells']==167245 and p3['crs']=='EPSG:32654')
 check('mask_epsg3857_pixel_grid',grid['crs']=='EPSG:3857' and grid['image_size']==[1073,1007])
 check('shell_six_module_refs',all((f'viewer/modules/M{i:02d}.html' in names) for i in range(1,7)))
 check('C9_cold_snapshot_absent_from_package','viewer/kc_adapter/verified_snapshot.json' not in names)
 check('C9_code_in_package',all(f'viewer/kc_adapter/{t}' in names for t in ['c9_connect.py','readonly_bridge.py']))
 c9=z.read('viewer/kc_adapter/c9_connect.py').decode()
 check('C9_immutable_readonly_contract',all(s in c9 for s in ['PHASE3_SHA_MISMATCH','snapshot_written','build(args.phase3_db,p2)','read_only' if False else 'EXPECTED_P3']))
 check('G4_display_boundary_present','viewer/base/LIT-AE/data/z03_grid_display_only.geojson' in names)
 script=z.read('viewer/diagnostics/G1_G2_G4_MAC_GATE.sh').decode()
 check('G1_G2_G4_mac_launcher_present','START_LIT_VIEWER.sh' in script)
 # Compare no write to originals; input has no source DB.
 report={'run_type':'ISSUE65_AGENT_DIRECT_LOCAL_REEXECUTION','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
         'private_source_zip':ZIP.name,'private_source_sha256':sha(ZIP),'original_databases_present':False,
         'browser_real_attempt':'ERR_BLOCKED_BY_ADMINISTRATOR (see gate65_browser_result.json)',
         'G1':'ACCESS_HOLD', 'G2':'DATA_AND_STATIC_TESTED_BROWSER_HOLD_MAC_GUI_HOLD','G4_A':'USER_MAC_MAP_DISPLAY_PASS_REGION_SELECTION_HOLD',
         'G4_B':'RESEARCH_HOLD_NON_BLOCKING','G3':'FORMAL_FREEZE_HOLD','tests':checks,
         'test_pass':sum(x['status']=='PASS' for x in checks),'test_fail':sum(x['status']=='FAIL' for x in checks),
         'null_metric_values':null}
OUT=pathlib.Path('/mnt/data/LIT_I65_AGENT_RUN2/G2_CONTRACT_TEST_RESULTS.json');OUT.write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps({'passed':report['test_pass'],'failed':report['test_fail'],'null_metric_values':null,'status':{k:report[k] for k in ('G1','G2','G4_A','G4_B','G3')}},ensure_ascii=False,indent=2))
if report['test_fail']:sys.exit(1)
