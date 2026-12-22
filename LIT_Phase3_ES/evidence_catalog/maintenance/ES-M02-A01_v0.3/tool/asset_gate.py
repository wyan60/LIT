"""DM01 Agent handoff gate. Local verification only; it does not execute commands or publish input bytes.
A valid diagnostic run can be reused only for exactly the same fingerprint and verified outputs.
Acceptance of a diagnostic run never equals approval of a production price."""
import argparse,hashlib,json,pathlib
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for data in iter(lambda:f.read(1024*1024),b''):h.update(data)
 return h.hexdigest()
def resolve(root,name):
 p=(root/name).resolve()
 if not p.is_relative_to(root) or not p.is_file():raise ValueError('missing or unsafe path: '+name)
 return p
def artifact(root,name,role,classification='private'):
 p=resolve(root,name)
 return {'role':role,'path':name,'sha256':sha(p),'bytes':p.stat().st_size,'classification':classification}
def check(root,a):
 p=resolve(root,a['path'])
 if p.stat().st_size!=a['bytes'] or sha(p)!=a['sha256']:raise ValueError('SHA/size mismatch: '+a['path'])
def fingerprint(m):
 # role and hash, not machine-specific paths. Environment and approval state included.
 parts=[m['stage'],m['method_version'],m['environment'],m['policy_stamp']]
 for group in ('scripts','configs','inputs'):
  parts.append(sorted((a['role'],a['sha256'],a['bytes']) for a in m[group]))
 return hashlib.sha256(json.dumps(parts,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def verify(root,m):
 assert m['schema']=='DM01-agent-handoff/0.1'
 assert m['stage'] and m['run_id'] and m['method_version'] and m['environment'] and m['policy_stamp']
 for g in ('scripts','configs','inputs','outputs','logs','validation'):
  if not m.get(g):raise ValueError('required evidence missing: '+g)
  for a in m[g]:check(root,a)
 if m['fingerprint']!=fingerprint(m):raise ValueError('fingerprint mismatch')
 if m['execution_status'] not in ('DIAGNOSTIC_PASS','FAILED','HOLD'):raise ValueError('invalid execution status')
 if m['execution_status']=='DIAGNOSTIC_PASS' and m['exit_status']!=0:raise ValueError('pass with nonzero exit')
 if m['scientific_adoption'] not in ('diagnostic_only','not_adopted','hold'):raise ValueError('production approval not permitted through agent gate')
 assert m['decision'] and m['known_limitations']
 return True
def disposition(root,request,prior):
 if request.get('blocked'):return 'HOLD'
 for g in ('scripts','configs','inputs'):
  for a in request[g]:check(root,a)
 key=fingerprint(request)
 same_stage=[p for p in prior if p['stage']==request['stage']]
 if not same_stage:return 'NEW'
 for p in same_stage:
  if p['fingerprint']==key:
   try:verify(root,p)
   except (ValueError,OSError,AssertionError):return 'HOLD'
   if p['execution_status']=='DIAGNOSTIC_PASS':return 'REUSE'
   return 'HOLD' # a failed run is not silently repeated, needs a versioned change/decision
 return 'UPDATE'
def cli():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['verify','plan']);p.add_argument('--root',required=True);p.add_argument('--manifest',required=True);p.add_argument('--prior',nargs='*',default=[])
 args=p.parse_args();root=pathlib.Path(args.root).resolve();m=json.loads(pathlib.Path(args.manifest).read_text());pri=[json.loads(pathlib.Path(n).read_text()) for n in args.prior]
 if args.mode=='verify':verify(root,m);print(json.dumps({'result':'PASS','run_id':m['run_id'],'fingerprint':m['fingerprint'],'scientific_adoption':m['scientific_adoption']}))
 else:print(json.dumps({'disposition':disposition(root,m,pri),'fingerprint':fingerprint(m)}))
if __name__=='__main__':cli()
