#!/usr/bin/env python3
"""Independent post-run verification of actual output bytes and all row receipts.
Checks original archived raster bytes without executing the producer code.
"""
import sys,json,csv,hashlib,io,zipfile,copy,math
from pathlib import Path
import rasterio,numpy as np

def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def load(p):return json.loads(Path(p).read_bytes())
def inspect(folder,z2,z3,mutator=None):
 folder=Path(folder);q=load(folder/'RUN_REQUEST_BEFORE.json');r=load(folder/'RUN_RECEIPT.json');cfg=load(folder/'CONFIG.json');summary=load(folder/'NEW_DIAGNOSTIC_SUMMARY.json');rows=list(csv.DictReader(io.StringIO((folder/'PR01_GH50_16_CELLS_PRIVATE.csv').read_text())));receipts=[json.loads(x) for x in (folder/'ROW_RECEIPTS_PRIVATE.jsonl').read_text().splitlines()];errors=[]
 if mutator:mutator(q,r,cfg,summary,rows,receipts)
 def check(cond,label):
  if not cond:errors.append(label)
 check(r['run_id']==q['run_id'] and r['stage']=='NEW' and q['stage']=='NEW' and r['actor_ref']==q['actor_ref'],'run_identity')
 check(q['mode']=='DIAGNOSTIC_NONPRODUCTION' and r['status']=='DIAGNOSTIC' and cfg['approval']=='candidate' and r['approval']=='candidate','no_promotion')
 check(sha(canon(q))==r['request_seal_sha256'],'pre_run_seal')
 check(q['input_fingerprint']==sha(canon(q['inputs']))==r['input_fingerprint'],'fingerprint')
 check(q['config_sha256']==sha(canon(cfg))==r['config_sha256'],'config_sha')
 check(q['environment_sha256']==sha((folder/'ENVIRONMENT.json').read_bytes())==r['environment_sha256'],'env_sha')
 check(q['code_sha256']==sha((folder/'engine_pr01.py').read_bytes())==r['code_sha256'],'code_sha')
 check(r['outputs'][0]['sha256']==sha((folder/'PR01_GH50_16_CELLS_PRIVATE.csv').read_bytes()),'output_sha')
 check(r['row_receipts_sha256']==sha((folder/'ROW_RECEIPTS_PRIVATE.jsonl').read_bytes()),'receipts_sha')
 check(r['summary_sha256']==sha((folder/'NEW_DIAGNOSTIC_SUMMARY.json').read_bytes()),'summary_sha')
 check(len(rows)==len(receipts)==r['row_count']==34,'row_count')
 check(len({x['row_key'] for x in rows})==len(rows),'duplicate_key')
 inp={(x['asset_id'],x['source_zip_member']):x for x in q['inputs']}
 with zipfile.ZipFile(z2) as a,zipfile.ZipFile(z3) as b:
  check(a.testzip() is None and b.testzip() is None,'source_zip_crc')
  bas=a.read('workflow/inputs/baseline_snapshot.csv');idb=a.read('GIS_and_report/candidate_polygon_ids_GH50_GH75_PRIVATE.tif');ard=b.read('GIS_and_report/PR_denominator_and_proxy_PRIVATE.tif')
  for key,path,blob in [('A02_BASELINE_SNAPSHOT','workflow/inputs/baseline_snapshot.csv',bas),('A02_GH50_ID_RASTER','GIS_and_report/candidate_polygon_ids_GH50_GH75_PRIVATE.tif',idb),('A03_PR01_ELIGIBLE_RASTER','GIS_and_report/PR_denominator_and_proxy_PRIVATE.tif',ard)]:
   p=inp.get((key,path));check(p is not None and p['sha256']==sha(blob) and p['size_bytes']==len(blob),'source_identity:'+key)
  vv=list(csv.DictReader(io.StringIO(bas.decode('utf-8-sig'))));v=[x for x in vv if x['value_id']==cfg['value_id']];check(len(v)==1,'value_unique')
  if len(v)==1:check(math.isclose(float(v[0]['value']),cfg['coefficient'],abs_tol=1e-14) and v[0]['rule_id']==cfg['rule_id'],'value_rule_ref')
  with rasterio.MemoryFile(idb) as md,md.open() as d2,rasterio.MemoryFile(ard) as ma,ma.open() as d3:
   check((d2.crs,d2.transform,d2.shape)==(d3.crs,d3.transform,d3.shape),'spatial_alignment')
   check(str(d3.crs)==cfg['scope']['crs'] and cfg['scope']['cell_resolution_m']==10,'crs_resolution')
   check(cfg['landuse_reference_year']==2015 and cfg['coefficient_reference_year']==2024 and cfg['evaluation_year']==2024,'temporal_versions')
   check(cfg['denominator']=='m2' and cfg['unit']=='JPY/year','units_denominator')
   ids=d2.read(1);areas=d3.read(1);xy=np.argwhere(ids==16);expected={f'GH50:16:cell:{y}:{x}':(int(y),int(x),float(areas[y,x])) for y,x in xy}
   check(set(x['row_key'] for x in rows)==set(expected),'bidirectional_complete')
   pair={x['row_key']:x for x in receipts};check(len(pair)==len(receipts),'receipt_key_unique')
   check(set(pair)==set(expected),'receipt_full_coverage')
   check(cfg['scope']['polygon_id']==16 and cfg['scope']['raster_cells']==len(expected),'scope')
   numeric=0;null=0;area_sum=0;money=0
   for row in rows:
    key=row['row_key'];record=expected.get(key);receipt=pair.get(key)
    if record is None or receipt is None:continue
    y,x,ar=record;active=ar>0 and ar!=d3.nodata and np.isfinite(ar)
    want_reason=None if active else ('NOT_APPLICABLE_ZERO_ELIGIBLE_AREA' if ar==0 else 'NODATA');val=ar*cfg['coefficient'] if active else None
    try:observed=float(row['value_JPY_year']) if row['value_JPY_year']!='' else None
    except ValueError:observed=float('nan')
    check(row['status']==('NUMERIC' if active else 'NULL') and row['null_reason']==(want_reason or ''),'row_status:'+key)
    check((observed is None and val is None) or (observed is not None and val is not None and math.isclose(observed,val,rel_tol=1e-12,abs_tol=1e-10)),'row_value:'+key)
    check(int(row['cell_row'])==y and int(row['cell_col'])==x,'row_geometry:'+key)
    check(receipt['run_id']==r['run_id'] and receipt['output_asset_id']==r['outputs'][0]['asset_id'],'receipt_link:'+key)
    check(receipt['value_id']==cfg['value_id'] and receipt['rule_id']==cfg['rule_id'] and receipt['rule_version']==cfg['rule_version'],'receipt_value_rule:'+key)
    check(receipt['status']==row['status'] and receipt['null_reason']==want_reason and receipt['value']==val,'receipt_content:'+key)
    check(receipt['unit']==cfg['unit'] and receipt['denominator']==cfg['denominator'] and receipt['approval']=='candidate','receipt_units_approval:'+key)
    check(set(receipt['input_refs'])==set(x['asset_id'] for x in q['inputs']),'receipt_inputs:'+key)
    if active:numeric+=1;area_sum+=ar;money+=val
    else:null+=1
   check(numeric==summary['numeric_cells'] and null==summary['null_cells'] and math.isclose(area_sum,summary['covered_m2'],abs_tol=1e-9) and math.isclose(money,summary['value_JPY_year'],abs_tol=1e-9),'summary_aggregate')
 return errors
if __name__=='__main__':
 a=inspect(*sys.argv[1:4]);print('VERIFY_PASS' if not a else 'VERIFY_FAIL',a);sys.exit(bool(a))
