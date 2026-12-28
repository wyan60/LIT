#!/usr/bin/env python3
"""LIT P3 read-only minimum integrated artifact acceptance; no modification of AE/ES/SQLite originals."""
import json,hashlib,pathlib,re,sys
root=pathlib.Path(__file__).parent/'viewer'
bridge=json.loads((root/'ae_es_bridge/ae_es_manifest.json').read_text())
idx=json.loads((root/'base/LIT-AE/data/regions/index.json').read_text())
es=json.loads((root/'base/lit-es-viewer/data/r07_p2_z03_profiles_PRIVATE.json').read_text())
assert bridge['schema']=='LIT-P3-AE-ES-READONLY-1'
assert bridge['provenance']['cross_model_class_links_verified']==0
assert bridge['provenance']['AE_to_ES_direct_computation_links_verified']==0
assert len(bridge['AE'])==len(bridge['ES'])==32
assert len(es['metrics'])==864 and len(es['composition'])==1024
checks=[]
for r in idx['regions']:
 if r['zone_id']=='ALL':continue
 p=root/'base/LIT-AE/data/regions'/r['file']
 b=p.read_bytes();h=hashlib.sha256(b).hexdigest();assert h==r['sha256']
 assert bridge['AE'][r['zone_id']]['AE_sha256']==h
 assert json.loads(b)['identity']['zone_id']==r['zone_id']
 checks.append(r['zone_id'])
assert len(set(checks))==32
assert len(bridge['AE']['3']['AE_composition']['major'])==0
assert len(bridge['AE']['7']['AE_composition']['major'])>0
assert len(bridge['ES']['7']['metrics'])==27
assert all(bridge['AE'][z]['AE_N_zone']==int(bridge['ES'][z]['summary']['z03_cells']) for z in bridge['AE'])
assert all(abs(float(bridge['AE'][z]['AE_area_ha'])-float(bridge['ES'][z]['summary']['z03_area_m2'])/10000)<1e-8 for z in bridge['AE'])
assert 'ae_es_bridge/entry.js' in (root/'index.html').read_text()
assert 'START_LIT_VIEWER.sh' in '\n'.join(p.name for p in root.iterdir())
for i in range(1,7):assert (root/f'modules/M{i:02d}.html').is_file()
assert (root/'kc_adapter/c9_connect.py').is_file()
assert (root/'kc_adapter/dynamic_graph.js').is_file()
assert (root/'base/LIT-AE/index.html').is_file()
assert (root/'base/lit-es-viewer/index.html').is_file()
print(json.dumps({'status':'PASS_STATIC_AND_SOURCE_SHA','AE_regions_verified':len(checks),'ES_metric_rows':len(es['metrics']),'ES_composition_rows':len(es['composition']),'AE_Z03_3':'EMPTY_RETAINED','Z03_32_of_32':'AE_ES_CELL_COUNTS_AND_AREA_EQUAL','all_six_modules':'PRESENT','mac_physical_DB':'NOT_TESTED','browser_in_environment':'BLOCKED_BY_ADMINISTRATOR'},ensure_ascii=False,indent=2))
