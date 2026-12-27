#!/usr/bin/env python3
"""New nonproduction PR01 scoped diagnostic execution on original saved rasters.
No historical A03/A05 result is used as a computational input. Input files provided as
original ZIP paths, byte hashes included. Produces sealed pre-run request and per-row receipts.
"""
import csv,io,json,hashlib,os,sys,zipfile,platform,datetime
from pathlib import Path
import rasterio,numpy as np

def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def write(path,b):Path(path).write_bytes(b)
def now():return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds')
def main(a02,a03,d):
 d=Path(d);d.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(a02) as z2,zipfile.ZipFile(a03) as z3:
  assert z2.testzip() is None and z3.testzip() is None
  inputs=[('A02_GH50_ID_RASTER','GIS_and_report/candidate_polygon_ids_GH50_GH75_PRIVATE.tif',z2),('A03_PR01_ELIGIBLE_RASTER','GIS_and_report/PR_denominator_and_proxy_PRIVATE.tif',z3),('A02_BASELINE_SNAPSHOT','workflow/inputs/baseline_snapshot.csv',z2)]
  recs=[]; blobs={}
  for key,name,z in inputs:
   b=z.read(name);blobs[key]=b;recs.append({'asset_id':key,'version':'archived_v0.1','sha256':sha(b),'size_bytes':len(b),'source_zip_sha256':sha(Path(a02 if z is z2 else a03).read_bytes()),'source_zip_member':name})
  source=csv.DictReader(io.StringIO(blobs['A02_BASELINE_SNAPSHOT'].decode('utf-8-sig')))
  vid='VAL-11808141b5e4b03e3991803205efee8cf9da0b230a29bcdd652c4a4107ad1843'
  candidates=[x for x in source if x['value_id']==vid];assert len(candidates)==1
  v=candidates[0];coef=float(v['value']);assert v['rule_id']=='RULE-PR-TIMBER-KANAGAWA-V01'
  with rasterio.MemoryFile(blobs['A02_GH50_ID_RASTER']) as mm, mm.open() as d2, rasterio.MemoryFile(blobs['A03_PR01_ELIGIBLE_RASTER']) as nn,nn.open() as d3:
   assert (d2.width,d2.height,d2.crs,d2.transform)==(d3.width,d3.height,d3.crs,d3.transform)
   ids=d2.read(1);area=d3.read(1);nodata=d3.nodata
   k=16;mask=ids==k;assert int(mask.sum())==34
   cfg={'scope':{'series':'GH50_polygon','polygon_id':k,'raster_cells':int(mask.sum()),'crs':str(d3.crs),'cell_resolution_m':10},'indicator_id':'PR-01','metric_key':'PR01_Forest2024','evaluation_year':2024,'landuse_reference_year':2015,'coefficient_reference_year':2024,'value_id':vid,'value_version':'A02_snapshot_v0.1','rule_id':v['rule_id'],'rule_version':'1','coefficient':coef,'unit':'JPY/year','denominator':'m2','approval':'candidate','method':'eligible_area_m2 * coefficient, 10m-cell'}
   cbytes=canon(cfg);write(d/'CONFIG.json',cbytes)
   eid={'python':platform.python_version(),'rasterio':rasterio.__version__,'numpy':np.__version__,'platform':platform.platform()};write(d/'ENVIRONMENT.json',canon(eid))
   run='RUN-NEW-PR01-GH50-16-20261227-01'
   req={'schema_version':'lit-run-request/0.1','run_id':run,'stage':'NEW','mode':'DIAGNOSTIC_NONPRODUCTION','actor_ref':'local:ChatGPT-executor','created_at':now(),'code_sha256':sha(Path(__file__).read_bytes()),'config_sha256':sha(cbytes),'environment_sha256':sha(canon(eid)),'inputs':recs,'input_fingerprint':sha(canon(recs)),'scope':cfg['scope'],'selection':{x:cfg[x] for x in ['value_id','value_version','rule_id','rule_version','approval','evaluation_year','landuse_reference_year','coefficient_reference_year','unit','denominator']}}
   write(d/'RUN_REQUEST_BEFORE.json',canon(req))
   # PRE-RUN SEAL: readback exact bytes from disk before executing arithmetic
   seal=sha((d/'RUN_REQUEST_BEFORE.json').read_bytes());write(d/'PRE_RUN_SEAL.sha256',(seal+'  RUN_REQUEST_BEFORE.json\n').encode())
   rows=[];receipts=[]
   for y,x in zip(*np.where(mask)):
    ar=float(area[y,x]);valid=(ar!=nodata and np.isfinite(ar) and ar>0)
    value=ar*coef if valid else None
    rkey=f'GH50:16:cell:{y}:{x}';reason=None if valid else ('NOT_APPLICABLE_ZERO_ELIGIBLE_AREA' if ar==0 else 'NODATA')
    row={'row_key':rkey,'cell_row':int(y),'cell_col':int(x),'status':'NUMERIC' if valid else 'NULL','eligible_m2':ar if ar!=nodata else None,'value_JPY_year':value,'null_reason':reason}
    rows.append(row)
    receipts.append({'row_key':rkey,'run_id':run,'value_id':vid,'value_version':'A02_snapshot_v0.1','rule_id':v['rule_id'],'rule_version':'1','output_asset_id':'PR01_GH50_16_CELL_OUTPUT','status':row['status'],'value':value,'null_reason':reason,'unit':'JPY/year','denominator':'m2','input_refs':[x['asset_id'] for x in recs],'input_cell':{'row':int(y),'col':int(x),'eligible_m2':row['eligible_m2']},'approval':'candidate'})
   cols=['row_key','cell_row','cell_col','status','eligible_m2','value_JPY_year','null_reason']
   b=io.StringIO(newline='');w=csv.DictWriter(b,fieldnames=cols,lineterminator='\n');w.writeheader();w.writerows(rows)
   data=b.getvalue().encode();write(d/'PR01_GH50_16_CELLS_PRIVATE.csv',data)
   write(d/'ROW_RECEIPTS_PRIVATE.jsonl',b''.join(canon(t)+b'\n' for t in receipts))
   summary={'polygon_id':k,'total_cells':len(rows),'numeric_cells':sum(x['status']=='NUMERIC' for x in rows),'null_cells':sum(x['status']=='NULL' for x in rows),'covered_m2':sum(x['eligible_m2'] for x in rows if x['status']=='NUMERIC'),'value_JPY_year':sum(x['value_JPY_year'] for x in rows if x['status']=='NUMERIC')}
   write(d/'NEW_DIAGNOSTIC_SUMMARY.json',canon(summary))
   out={'asset_id':'PR01_GH50_16_CELL_OUTPUT','sha256':sha(data),'size_bytes':len(data)}
   receipt={'schema_version':'lit-run-receipt/0.1','run_id':run,'stage':'NEW','status':'DIAGNOSTIC','actor_ref':req['actor_ref'],'created_at':now(),'request_seal_sha256':seal,'code_sha256':req['code_sha256'],'config_sha256':req['config_sha256'],'environment_sha256':req['environment_sha256'],'input_fingerprint':req['input_fingerprint'],'inputs':recs,'outputs':[out],'row_receipts_sha256':sha((d/'ROW_RECEIPTS_PRIVATE.jsonl').read_bytes()),'summary_sha256':sha((d/'NEW_DIAGNOSTIC_SUMMARY.json').read_bytes()),'row_count':len(rows),'scope':cfg['scope'],'approval':'candidate'}
   write(d/'RUN_RECEIPT.json',canon(receipt))
   print(json.dumps({'run':run,'summary':summary,'request_seal':seal,'output_sha':out['sha256']},ensure_ascii=False,indent=2))
if __name__=='__main__':main(*sys.argv[1:4])
