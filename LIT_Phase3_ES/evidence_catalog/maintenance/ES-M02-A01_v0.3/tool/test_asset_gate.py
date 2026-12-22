import tempfile,pathlib,json,copy
from asset_gate import artifact,verify,fingerprint,disposition
with tempfile.TemporaryDirectory() as t:
 r=pathlib.Path(t)
 for n in ('code.py','config.json','input.dat','output.dat','run.log','validation.json'):(r/n).write_text(n)
 def a(n):return artifact(r,n,n)
 m={'schema':'DM01-agent-handoff/0.1','stage':'synthetic','run_id':'SYNTHETIC','method_version':'1','environment':{'python':'test'},'policy_stamp':'diagnostic_only','scripts':[a('code.py')],'configs':[a('config.json')],'inputs':[a('input.dat')],'outputs':[a('output.dat')],'logs':[a('run.log')],'validation':[a('validation.json')],'execution_status':'DIAGNOSTIC_PASS','exit_status':0,'scientific_adoption':'diagnostic_only','decision':'synthetic','known_limitations':['synthetic']}
 m['fingerprint']=fingerprint(m);cases={}
 cases['valid']=verify(r,m)
 cases['new']=disposition(r,m,[])=='NEW'
 cases['reuse']=disposition(r,m,[m])=='REUSE'
 mod=copy.deepcopy(m);mod['method_version']='2';cases['update_version']=disposition(r,mod,[m])=='UPDATE'
 mod=copy.deepcopy(m);mod['blocked']=True;cases['hold']=disposition(r,mod,[m])=='HOLD'
 mod=copy.deepcopy(m);mod['policy_stamp']='new_review';cases['update_policy']=disposition(r,mod,[m])=='UPDATE'
 (r/'output.dat').write_text('corrupt');cases['corrupt_output_hold']=disposition(r,m,[m])=='HOLD'
 (r/'output.dat').write_text('output.dat')
 mod=copy.deepcopy(m);mod['execution_status']='FAILED';mod['exit_status']=1;cases['failed_hold']=disposition(r,m,[mod])=='HOLD'
 mod=copy.deepcopy(m);mod['scientific_adoption']='production_approved'
 try:verify(r,mod);cases['no_auto_approval']=False
 except ValueError:cases['no_auto_approval']=True
 mod=copy.deepcopy(m);mod['inputs']=[]
 try:verify(r,mod);cases['missing_evidence_rejected']=False
 except ValueError:cases['missing_evidence_rejected']=True
 assert all(cases.values()),cases
 print(json.dumps({'tests':cases,'pass':len(cases)},indent=2))
