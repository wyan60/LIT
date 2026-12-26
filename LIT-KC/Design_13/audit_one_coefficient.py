#!/usr/bin/env python3
"""Design13: read-only evidence export for ONE explicitly named coefficient.
No automatic selection, calculation, A05 modification, approval, or ID backfill.
Standard library only; separate new output directory; fail closed.
"""
import argparse, hashlib, json, pathlib, sqlite3, datetime
EXPECTED='a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85'
TABLES=('coefficient_definitions','coefficient_values','calculation_rules','applicability_rules','coefficient_lineage','source_observations','source_artifacts','data_sources','coefficient_set_members','coefficient_sets','sealed_sets')
class Hold(Exception): pass

def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def ro(p):
 return sqlite3.connect(p.resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
def quote(s):return '"'+s.replace('"','""')+'"'
def main(db_path,out_dir,coefficient_id,metric_key):
 p=pathlib.Path(db_path).expanduser().resolve(strict=True)
 out=pathlib.Path(out_dir).expanduser().absolute()
 if not p.is_file() or p.is_symlink():raise Hold('ORIGINAL_NOT_REGULAR')
 if out.exists() or out==p.parent or p.parent in out.parents:raise Hold('OUTPUT_NOT_NEW_OR_UNSAFE')
 if any(pathlib.Path(str(p)+s).exists() for s in ('-wal','-shm')):raise Hold('ORIGINAL_SIDECAR_PRESENT')
 before=sha(p)
 if before!=EXPECTED:raise Hold('ORIGINAL_SHA_MISMATCH:'+before)
 con=ro(p);con.row_factory=sqlite3.Row
 try:
  con.execute('PRAGMA query_only=ON')
  if con.execute('PRAGMA quick_check').fetchone()[0]!='ok' or con.execute('PRAGMA foreign_key_check').fetchall():raise Hold('ORIGINAL_DB_INTEGRITY')
  found={row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
  schema={}
  for table in TABLES:
   if table in found:schema[table]=[dict(x) for x in con.execute(f'PRAGMA table_info({quote(table)})')]
  if not all(t in schema for t in ('coefficient_definitions','coefficient_values','calculation_rules')):raise Hold('MISSING_REQUIRED_TABLE')
  def cols(t):return {x['name'] for x in schema.get(t,[])}
  if not {'coefficient_id','value_id','rule_id'}<=cols('coefficient_values'):raise Hold('VALUE_KEY_SCHEMA_DIFFERENT')
  if 'coefficient_id' not in cols('coefficient_definitions'):raise Hold('DEFINITION_KEY_MISSING')
  if 'rule_id' not in cols('calculation_rules'):raise Hold('RULE_KEY_MISSING')
  matches=[dict(r) for r in con.execute('SELECT * FROM coefficient_values WHERE coefficient_id=?',(coefficient_id,))]
  definitions=[dict(r) for r in con.execute('SELECT * FROM coefficient_definitions WHERE coefficient_id=?',(coefficient_id,))]
  rule_ids=sorted({str(r['rule_id']) for r in matches if r.get('rule_id') is not None})
  rules=[dict(r) for r in con.execute('SELECT * FROM calculation_rules WHERE rule_id IN ('+','.join('?'*len(rule_ids))+')',rule_ids)] if rule_ids else []
  if len(definitions)!=1 or not matches or len(rules)!=len(rule_ids):raise Hold('DEFINITION_VALUE_OR_RULE_NOT_UNIQUE')
  # No link inferred solely by metric name or historical same code.
  # Conditions/sets/lineage only report schema; relationship must be manually vetted.
  view={'metric_key_requested':metric_key,'coefficient_id_explicit':coefficient_id,
    'origin_sha256':before,'definitions':definitions,'values':matches,'rules':rules,
    'related_table_schemas':schema,
    'constraints':{'actual_value_selection':'HOLD','year_and_unit_applicability':'HOLD',
      'formula_execution':'HOLD','evaluation_run':'HOLD','A05_row_lineage':'HOLD',
      'scientific_approval':'NOT_APPROVED'},
    'narrative':'Exact same coefficient_id and rule_id references confirmed; no claim that this value was used in A05.'}
 finally:con.close()
 after=sha(p)
 if after!=before:raise Hold('ORIGINAL_CHANGED_DURING_AUDIT')
 out.mkdir(parents=True,exist_ok=False)
 (out/'PRIVATE_ONE_COEFFICIENT.json').write_text(json.dumps(view,ensure_ascii=False,indent=2,default=str)+'\n')
 public={'source_sha256':before,'metric_key_requested':metric_key,'coefficient_value_candidates':len(matches),
 'rule_count':len(rules),'definition_count':len(definitions),'origin_unchanged':True,
 'registered_value_selected':False,'actual_calculation_executed':False,'A05_lineage_verified':False,
 'scientific_approval':'NOT_APPROVED','gate':'HOLD_RESEARCH_DIRECTOR'}
 (out/'PUBLIC_SUMMARY.json').write_text(json.dumps(public,ensure_ascii=False,indent=2)+'\n')
 (out/'SHA256SUMS.txt').write_text(''.join(f'{sha(out/n)}  {n}\n' for n in ['PRIVATE_ONE_COEFFICIENT.json','PUBLIC_SUMMARY.json']))
 return public
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--db',required=True);a.add_argument('--new-output',required=True);a.add_argument('--coefficient-id',required=True);a.add_argument('--metric-key',required=True)
 x=a.parse_args()
 try:print(json.dumps(main(x.db,x.new_output,x.coefficient_id,x.metric_key),ensure_ascii=False,indent=2))
 except Exception as e:print(json.dumps({'gate':'HOLD','reason':str(e)},ensure_ascii=False));raise SystemExit(2)