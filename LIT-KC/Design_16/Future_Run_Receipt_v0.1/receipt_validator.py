#!/usr/bin/env python3
"""Strict validator for NEW LIT diagnostic run receipts. Never infers legacy run ids.
This module only validates synthetic/in-memory records; it executes no GIS evaluation.
"""
import hashlib, json, re
from datetime import datetime
SHA = re.compile(r'^[a-f0-9]{64}$')

def digest(data: bytes): return hashlib.sha256(data).hexdigest()
def canonical(obj): return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode('utf-8')
def check_sha(s): return isinstance(s,str) and bool(SHA.fullmatch(s))

def validate_receipt(receipt, rows):
    errors=[]
    require=['schema_version','run_id','stage','created_at','actor_ref','environment_sha256','code_sha256','config_sha256','input_fingerprint','inputs','outputs','status']
    errors += [f'missing_receipt:{k}' for k in require if k not in receipt]
    if errors: return False,errors
    if receipt['schema_version']!='lit-run-receipt/0.1': errors.append('schema_version')
    if receipt['stage']!='NEW': errors.append('non_new_run')
    if receipt['status']!='DIAGNOSTIC': errors.append('non_diagnostic')
    if not isinstance(receipt['run_id'],str) or not receipt['run_id'].startswith('RUN-NEW-'): errors.append('run_id')
    try: datetime.fromisoformat(receipt['created_at'].replace('Z','+00:00'))
    except Exception: errors.append('created_at')
    for k in ('environment_sha256','code_sha256','config_sha256','input_fingerprint'):
        if not check_sha(receipt[k]): errors.append('invalid_sha:'+k)
    if not receipt['actor_ref']: errors.append('actor_missing')
    inputs=receipt['inputs']
    if not isinstance(inputs,list) or not inputs: errors.append('inputs_missing')
    else:
        for x in inputs:
            if not all(k in x for k in ('asset_id','version','sha256')) or not check_sha(x.get('sha256')): errors.append('input_invalid')
        if check_sha(receipt['input_fingerprint']) and digest(canonical(inputs))!=receipt['input_fingerprint']: errors.append('input_fingerprint_mismatch')
    outputs=receipt['outputs']
    if not isinstance(outputs,list) or not outputs: errors.append('outputs_missing')
    else:
        for x in outputs:
            if not all(k in x for k in ('asset_id','sha256')) or not check_sha(x.get('sha256')): errors.append('output_invalid')
    seen=set()
    if not isinstance(rows,list) or not rows: errors.append('rows_missing')
    else:
        for i,r in enumerate(rows):
            fields=('row_key','run_id','value_id','value_version','rule_id','rule_version','output_asset_id','status','value','unit','denominator','input_refs')
            missing=[k for k in fields if k not in r]
            if missing:errors.append(f'row{i}_missing:{"/".join(missing)}');continue
            if r['run_id']!=receipt['run_id']: errors.append(f'row{i}_run_mismatch')
            if r['row_key'] in seen: errors.append(f'row{i}_duplicate_key')
            seen.add(r['row_key'])
            if r['output_asset_id'] not in [x.get('asset_id') for x in outputs]: errors.append(f'row{i}_output_missing')
            if not r['value_id'] or not r['rule_id'] or not r['value_version'] or not r['rule_version']:errors.append(f'row{i}_value_rule_missing')
            if r['status']=='NULL' and r['value'] is not None:errors.append(f'row{i}_null_not_null')
            if r['status']=='NUMERIC' and (not isinstance(r['value'],(int,float)) or isinstance(r['value'],bool)):errors.append(f'row{i}_invalid_numeric')
            if r['status'] not in ('NUMERIC','NULL'):errors.append(f'row{i}_status')
            if not r['unit'] or not r['denominator']:errors.append(f'row{i}_unit_denominator')
            if not isinstance(r['input_refs'],list) or not r['input_refs']:errors.append(f'row{i}_input_refs')
    return not errors,errors
