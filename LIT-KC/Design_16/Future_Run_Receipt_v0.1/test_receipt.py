from receipt_validator import validate_receipt,digest,canonical
from copy import deepcopy
inp=[{'asset_id':'SYN-A','version':'1','sha256':'a'*64}]
r={'schema_version':'lit-run-receipt/0.1','run_id':'RUN-NEW-SYNTH-0001','stage':'NEW','created_at':'2026-12-27T14:00:00+09:00','actor_ref':'synthetic:test','environment_sha256':'b'*64,'code_sha256':'c'*64,'config_sha256':'d'*64,'input_fingerprint':digest(canonical(inp)),'inputs':inp,'outputs':[{'asset_id':'SYN-OUT','sha256':'e'*64}],'status':'DIAGNOSTIC'}
row={'row_key':'SYN-Z03-1','run_id':r['run_id'],'value_id':'SYN-V1','value_version':'1','rule_id':'SYN-R1','rule_version':'1','output_asset_id':'SYN-OUT','status':'NUMERIC','value':1.0,'unit':'JPY/year','denominator':'m2','input_refs':['SYN-A']}
checks=[]
def check(label, rec, rows, expected):
    ok,errors=validate_receipt(rec,rows)
    assert ok is expected,(label,errors)
    checks.append((label,'PASS'))
check('valid_synthetic',r,[row],True)
for key in ('run_id','actor_ref','environment_sha256','code_sha256','config_sha256','input_fingerprint'):
    q=deepcopy(r);q.pop(key);check('missing_'+key,q,[row],False)
q=deepcopy(r);q['input_fingerprint']='f'*64;check('input_tamper',q,[row],False)
q=deepcopy(r);q['stage']='LEGACY';check('legacy_mislabel',q,[row],False)
for key in ('value_id','rule_id','run_id','unit','denominator'):
    x=deepcopy(row);x.pop(key);check('row_missing_'+key,r,[x],False)
x=deepcopy(row);x['run_id']='RUN-NEW-OTHER';check('wrong_run',r,[x],False)
x=deepcopy(row);x['status']='NULL';x['value']=0;check('null_zero',r,[x],False)
check('duplicate_key',r,[row,deepcopy(row)],False)
x=deepcopy(row);x['output_asset_id']='BAD';check('missing_output',r,[x],False)
print('\n'.join(f'{a},{b}' for a,b in checks));print('TESTS',len(checks),'PASS')
