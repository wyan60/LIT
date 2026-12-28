#!/usr/bin/env python3
"""Issue65 independent local C9 receipt audit. No DB writes, no CLI SHA bypass.
Public receipt has aggregate evidence only; private example IDs stay outside HTTP root.
"""
import argparse, datetime, hashlib, json, os, pathlib, sqlite3, sys
EXPECTED={
 'phase2':('LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite','6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd'),
 'phase3':('LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite','a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85')}
P3_FIELDS={'evaluation_items':('item_id',),'coefficient_definitions':('coefficient_id','item_id'),'coefficient_values':('value_id','coefficient_id','rule_id','value'),'calculation_rules':('rule_id','coefficient_id','formula'),'coefficient_lineage':('lineage_id','value_id','observation_id'),'source_observations':('observation_id','artifact_id'),'source_artifacts':('artifact_id','source_id'),'data_sources':('source_id',)}

def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hashlib.sha256(f.read()).hexdigest()
def sidecars(p):return {s:pathlib.Path(str(p)+s).exists() for s in ('-wal','-shm')}
def audit(p,expected,phase):
 r={'status':'ACCESS_HOLD','sha256_expected':expected};private={}
 if not p.is_file():r['reason']='ORIGINAL_NOT_ACCESSIBLE';return r,private
 p=p.resolve();r['bytes']=p.stat().st_size;r['sidecars_before']=sidecars(p);r['sha256_before']=sha(p)
 if any(r['sidecars_before'].values()):r.update(status='WAL_SHM_HOLD',reason='sidecar present');return r,private
 if r['sha256_before']!=expected:r.update(status='REVISION_HOLD',reason='unexpected SHA');return r,private
 try:
  with sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True) as cx:
   cx.row_factory=sqlite3.Row;cx.execute('PRAGMA query_only=ON')
   r['quick_check']=[x[0] for x in cx.execute('PRAGMA quick_check')];r['foreign_key_errors']=len(cx.execute('PRAGMA foreign_key_check').fetchall())
   tables={x[0] for x in cx.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")};r['table_count']=len(tables)
   if phase=='phase3':
    missing={t:list(cols) if t not in tables else [c for c in cols if c not in {x[1] for x in cx.execute(f'PRAGMA table_info("{t}")')}] for t,cols in P3_FIELDS.items()}
    r['missing_fields']={t:cs for t,cs in missing.items() if cs};r['row_counts']={t:cx.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0] for t in P3_FIELDS if t in tables}
    if not r['missing_fields']:
     # Rule association must be stored on the actual Value, never inferred from same coefficient alone.
     base=''' FROM coefficient_values v JOIN calculation_rules r ON v.rule_id=r.rule_id AND v.coefficient_id=r.coefficient_id JOIN coefficient_definitions d ON v.coefficient_id=d.coefficient_id JOIN evaluation_items i ON d.item_id=i.item_id'''
     obs=''' JOIN coefficient_lineage l ON v.value_id=l.value_id JOIN source_observations o ON l.observation_id=o.observation_id JOIN source_artifacts a ON o.artifact_id=a.artifact_id JOIN data_sources s ON a.source_id=s.source_id'''
     r['exact_value_rule_count']=cx.execute('SELECT COUNT(DISTINCT v.value_id)'+base+' WHERE v.value IS NOT NULL').fetchone()[0]
     r['complete_value_rule_observation_source_count']=cx.execute('SELECT COUNT(DISTINCT v.value_id)'+base+obs+' WHERE v.value IS NOT NULL').fetchone()[0]
     private['examples']=[dict(x) for x in cx.execute('SELECT DISTINCT i.item_id,d.coefficient_id,v.value_id,v.value,r.rule_id,l.lineage_id,o.observation_id,a.artifact_id,s.source_id'+base+obs+' WHERE v.value IS NOT NULL ORDER BY v.value_id,o.observation_id LIMIT 3')]
 finally:
  # Connection context manager is transactional; explicitly close read-only handle before rehash.
  if 'cx' in locals():cx.close()
  r['sha256_after']=sha(p);r['sidecars_after']=sidecars(p)
 r['integrity_pass']=r['quick_check']==['ok'] and r['foreign_key_errors']==0 and r['sha256_before']==r['sha256_after']==expected and not any(r['sidecars_after'].values())
 r['status']='PHYSICAL_READONLY_PASS' if r['integrity_pass'] else 'INTEGRITY_HOLD'
 if phase=='phase3':r['exact_chain_status']='PASS_INTERNAL_REGISTRY_ONLY' if r['integrity_pass'] and r.get('complete_value_rule_observation_source_count',0)>0 else 'HOLD_NO_VERIFIED_COMPLETE_CHAIN'
 return r,private

def snapshot_check(root,phase3,private):
 r={'status':'HOLD'}
 try:
  d=json.loads((root/'kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json').read_text());p=root/'kc_adapter/verified_snapshot.json';r['c9_receipt_status']=d.get('physical_sqlite');r['snapshot_exists']=p.is_file()
  if phase3.get('status')!='PHYSICAL_READONLY_PASS' or not p.is_file() or d.get('physical_sqlite')!='PASS_PHYSICAL_READONLY':return r
  snap=json.loads(p.read_text());r['snapshot_sha256']=sha(p)
  if r['snapshot_sha256']!=d.get('snapshot_sha256') or snap.get('phase3_sha256')!=phase3['sha256_expected'] or snap.get('verified_original_sha') is not True or snap.get('historical_a05_run_binding')!='HOLD' or snap.get('scientific_acceptance')!='NOT_ATTESTED':return r
  nodes={n['id']:n for n in snap['nodes']}; edges={(e['from'],e['to'],e['relation']) for e in snap['edges'] if e.get('evidence_status')=='DB_JOIN_VERIFIED'}
  expected_fields={'evaluation_items':'item_id','coefficient_definitions':'coefficient_id','coefficient_values':'value_id','calculation_rules':'rule_id','coefficient_lineage':'lineage_id','source_observations':'observation_id','source_artifacts':'artifact_id','data_sources':'source_id'}
  examples=private.get('examples',[]);r['examples_checked']=len(examples);r['examples_node_ids_matching']=sum(all(f'{t}:{ex[k]}' in nodes for t,k in expected_fields.items()) for ex in examples)
  def sample_ok(ex):
   if not all(f'{t}:{ex[k]}' in nodes for t,k in expected_fields.items()):return False
   def key(t):return f'{t}:{ex[expected_fields[t]]}'
   v=nodes[key('coefficient_values')]['attributes']
   needed=[('evaluation_items','coefficient_definitions','defines'),('coefficient_definitions','coefficient_values','has_versioned_value'),('coefficient_definitions','calculation_rules','has_rule'),('coefficient_values','coefficient_lineage','has_lineage'),('coefficient_lineage','source_observations','supported_by_observation'),('source_observations','source_artifacts','from_artifact'),('source_artifacts','data_sources','published_by')]
   return v.get('value')==ex['value'] and v.get('rule_id')==ex['rule_id'] and all((key(a),key(b),rel) in edges for a,b,rel in needed)
  r['examples_value_rule_and_edges_matching']=sum(sample_ok(ex) for ex in examples)
  r['counts']=snap['counts'];r['status']='SNAPSHOT_SHA_AND_SAMPLE_IDS_PASS' if examples and r['examples_value_rule_and_edges_matching']==len(examples) else 'HOLD_EXACT_CHAIN_NOT_VERIFIED' 
 except Exception as e:r['reason']=type(e).__name__
 return r

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--viewer-root',required=True,type=pathlib.Path);args=ap.parse_args();root=args.viewer_root.resolve();pub={'schema':'ISSUE65_G1_MAC_GATE_V1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scientific_adoption':'HOLD','historical_A05_runs':'HOLD','phase2_phase3_semantic_link':'HOLD'};private={}
 for phase,(rel,h) in EXPECTED.items():
  try:pub[phase],private[phase]=audit(pathlib.Path.home()/rel,h,phase)
  except Exception as e:pub[phase]={'status':'AUDIT_ERROR_HOLD','error_type':type(e).__name__}
 pub['c9_snapshot']=snapshot_check(root,pub['phase3'],private.get('phase3',{}));pub['G1']='PHYSICAL_AND_EXACT_CHAIN_EVIDENCE_READY_GUI_HOLD' if all(pub[k].get('status')=='PHYSICAL_READONLY_PASS' for k in EXPECTED) and pub['c9_snapshot']['status']=='SNAPSHOT_SHA_AND_SAMPLE_IDS_PASS' else 'G1_HOLD'
 dest=pathlib.Path.home()/'.local/share/LIT/Issue65'/datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ');dest.mkdir(parents=True,mode=0o700);os.chmod(dest,0o700)
 for name,obj in [('PUBLIC_G1_RECEIPT.json',pub),('PRIVATE_G1_SAMPLE_IDS.json',private)]:
  f=dest/name;fd=os.open(f,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
  with os.fdopen(fd,'w',encoding='utf-8') as out:json.dump(obj,out,ensure_ascii=False,indent=2)
 print(json.dumps(pub,ensure_ascii=False,indent=2));print('PUBLIC receipt (only this file may be shared):',dest/'PUBLIC_G1_RECEIPT.json')
if __name__=='__main__':main()
