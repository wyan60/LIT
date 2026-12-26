#!/usr/bin/env python3
import copy, json, sqlite3, tempfile, pathlib, hashlib
from diagnostic_runner import create_new,apply_run,ContractError,canonical,digest
H=lambda s:hashlib.sha256(s.encode()).hexdigest()
def deps(i):
    return [dict(evidence_id=f'e-input-{i}',evidence_sha=H('input-evidence'+str(i)),source_locator='synthetic:input',evidence_kind='ROW_EXECUTION',relation_type='USES_INPUT',target_namespace='SYNTH_INPUT',target_key=f'input-{i}',source_sha=H('source-input'+str(i)),verification_state='ROW_VERIFIED'),dict(evidence_id=f'e-code-{i}',evidence_sha=H('execution-evidence'+str(i)),source_locator='synthetic:execution',evidence_kind='ROW_EXECUTION',relation_type='PRODUCED_BY',target_namespace='SYNTH_CODE',target_key='runner-v1',source_sha=H('runner'),verification_state='ROW_VERIFIED')]
res=[dict(series='SYNTH',unit_id=f'u{i}',metric_key=f'M{i:02d}',unit='synthetic-unit',value=None if i==0 else i,dependencies=deps(i)) for i in range(27)]
conf=dict(run_id='SYNTH-RUN-001',code_sha=H('code'),config_sha=H('config'),input_manifest_sha=H('input'),created_at='2026-12-26T00:00:00Z',results=res)
tests={}
with tempfile.TemporaryDirectory() as td:
 p=pathlib.Path(td)/'new.sqlite';c=create_new(p)
 tests['fresh_standalone_db']=p.exists()
 try:create_new(p);tests['no_overwrite']=False
 except FileExistsError:tests['no_overwrite']=True
 tests['only_four_contract_tables']=len(c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall())==4
 output=apply_run(c,conf)
 tests['27_synthetic_variants']=output['result_count']==27 and c.execute('SELECT COUNT(*) FROM evaluation_result').fetchone()[0]==27
 tests['row_keys_unique']=c.execute('SELECT COUNT(*) FROM (SELECT run_id,series,unit_id,metric_key,COUNT(*) n FROM evaluation_result GROUP BY 1,2,3,4 HAVING n>1)').fetchone()[0]==0
 tests['dependencies_emitted']=c.execute('SELECT COUNT(*) FROM result_dependency').fetchone()[0]==54
 tests['null_not_zero']=c.execute("SELECT value_decimal,status FROM evaluation_result WHERE metric_key='M00'").fetchone()==(None,'HOLD_MISSING')
 tests['all_diagnostic_unapproved']=c.execute("SELECT COUNT(*) FROM evaluation_run WHERE run_kind='DIAGNOSTIC' AND approval_state='NOT_APPROVED'").fetchone()[0]==1
 tests['no_production_tables']=c.execute("SELECT COUNT(*) FROM sqlite_master WHERE name IN ('coefficient_values','values_long','update_runs')").fetchone()[0]==0
 tests['integrity_ok']=c.execute('PRAGMA integrity_check').fetchone()[0]=='ok' and not c.execute('PRAGMA foreign_key_check').fetchall()
 try:apply_run(c,conf);tests['repeated_run_id_rejected']=False
 except sqlite3.IntegrityError:tests['repeated_run_id_rejected']=True
 def reject(name,change):
    x=copy.deepcopy(conf);x['run_id']='SYNTH-'+name;change(x)
    try:apply_run(c,x);tests[name]=False
    except (ContractError,sqlite3.IntegrityError):tests[name]=True
 reject('reject_duplicate_result',lambda x:x['results'].append(copy.deepcopy(x['results'][0])))
 reject('reject_undocumented_dependency',lambda x:x['results'][0]['dependencies'][0].update(verification_state='DOCUMENTED'))
 reject('reject_nonrow_evidence',lambda x:x['results'][0]['dependencies'][0].update(evidence_kind='RUN_INPUT'))
 reject('reject_missing_input',lambda x:x['results'][0].update(dependencies=x['results'][0]['dependencies'][1:]))
 reject('reject_missing_producer',lambda x:x['results'][0].update(dependencies=x['results'][0]['dependencies'][:1]))
 reject('reject_bad_sha',lambda x:x.update(input_manifest_sha='invalid'))
 tests['failed_runs_do_not_leak']=c.execute('SELECT COUNT(*) FROM evaluation_run').fetchone()[0]==1
 before=digest(p.read_bytes());c.close();after=digest(p.read_bytes());tests['readback_unmodified']=before==after
print(json.dumps({'scope':'synthetic_only; 27 fictional variants, NOT legacy A05 rows','tests':tests,'all_pass':all(tests.values()),'count':len(tests)},indent=2))
assert all(tests.values())
pathlib.Path(__file__).with_name('SYNTHETIC_RESULTS.json').write_text(json.dumps({'scope':'synthetic_only','tests':tests,'all_pass':True,'count':len(tests)},indent=2))