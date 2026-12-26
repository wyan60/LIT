#!/usr/bin/env python3
"""Design_10 diagnostic-only lineage runner. Synthetic use only. Never touches existing LIT DB.
The caller must supply explicit evidence for every dependency; no guessing legacy A05 IDs.
"""
from __future__ import annotations
import hashlib, json, sqlite3, pathlib
from decimal import Decimal

SCHEMA = '''
PRAGMA foreign_keys=ON;
CREATE TABLE evaluation_run(
 run_id TEXT PRIMARY KEY, run_kind TEXT NOT NULL CHECK(run_kind='DIAGNOSTIC'),
 code_sha TEXT NOT NULL, config_sha TEXT NOT NULL, input_manifest_sha TEXT NOT NULL,
 state TEXT NOT NULL CHECK(state IN('COMPLETE_DIAGNOSTIC','HOLD')),
 approval_state TEXT NOT NULL CHECK(approval_state='NOT_APPROVED'),
 created_at TEXT NOT NULL
);
CREATE TABLE evaluation_result(
 result_id TEXT PRIMARY KEY, run_id TEXT NOT NULL REFERENCES evaluation_run(run_id),
 series TEXT NOT NULL, unit_id TEXT NOT NULL, metric_key TEXT NOT NULL,
 value_decimal TEXT, unit TEXT NOT NULL, status TEXT NOT NULL CHECK(status IN('DIAGNOSTIC','HOLD_MISSING')),
 UNIQUE(run_id,series,unit_id,metric_key)
);
CREATE TABLE lineage_evidence(
 evidence_id TEXT PRIMARY KEY, evidence_sha TEXT NOT NULL,
 evidence_kind TEXT NOT NULL CHECK(evidence_kind IN('RUN_INPUT','ROW_EXECUTION')),
 source_locator TEXT NOT NULL
);
CREATE TABLE result_dependency(
 result_id TEXT NOT NULL REFERENCES evaluation_result(result_id),
 evidence_id TEXT NOT NULL REFERENCES lineage_evidence(evidence_id),
 relation_type TEXT NOT NULL CHECK(relation_type IN('USES_INPUT','USES_COEFFICIENT','USES_RULE','USES_SET','PRODUCED_BY')),
 target_namespace TEXT NOT NULL, target_key TEXT NOT NULL, source_sha TEXT NOT NULL,
 verification_state TEXT NOT NULL CHECK(verification_state IN('ROW_VERIFIED','DOCUMENTED','HOLD')),
 PRIMARY KEY(result_id,evidence_id,relation_type,target_namespace,target_key)
);
CREATE INDEX idx_result_dependencies ON result_dependency(target_namespace,target_key);
'''
def digest(blob: bytes) -> str:
    return hashlib.sha256(blob).hexdigest()
def canonical(obj) -> bytes:
    return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def _sha(s):
    return isinstance(s,str) and len(s)==64 and all(c in '0123456789abcdef' for c in s)
class ContractError(ValueError): pass

def create_new(path):
    p=pathlib.Path(path)
    if p.exists(): raise FileExistsError('Refusing to overwrite '+str(p))
    p.parent.mkdir(parents=True,exist_ok=True)
    c=sqlite3.connect(str(p));c.executescript(SCHEMA);return c

def apply_run(con, config):
    """Writes only to a new standalone sqlite DB; all-or-nothing transaction.
    No formal approval or publication path exists in this schema.
    """
    required=('run_id','code_sha','config_sha','input_manifest_sha','created_at','results')
    if any(k not in config for k in required): raise ContractError('missing_run_metadata')
    if not all(_sha(config[k]) for k in ('code_sha','config_sha','input_manifest_sha')): raise ContractError('bad_run_sha')
    if not config['results']: raise ContractError('no_results')
    seen=set()
    for r in config['results']:
        for k in ('series','unit_id','metric_key','unit','dependencies'):
            if not r.get(k): raise ContractError('missing_result_'+k)
        key=(r['series'],r['unit_id'],r['metric_key'])
        if key in seen: raise ContractError('duplicate_result_key')
        seen.add(key)
        if r.get('value') is not None:
            try: value=str(Decimal(str(r['value'])))
            except Exception as ex: raise ContractError('bad_numeric') from ex
            if not Decimal(value).is_finite():raise ContractError('nonfinite_value')
        for d in r['dependencies']:
            if any(not d.get(k) for k in ('evidence_id','evidence_sha','source_locator','evidence_kind','relation_type','target_namespace','target_key','source_sha')):raise ContractError('missing_dependency_evidence')
            if not _sha(d['evidence_sha']) or not _sha(d['source_sha']):raise ContractError('bad_dependency_sha')
            if d['evidence_kind']!='ROW_EXECUTION' or d.get('verification_state')!='ROW_VERIFIED': raise ContractError('unverified_dependency')
        if not any(d['relation_type']=='PRODUCED_BY' for d in r['dependencies']):raise ContractError('no_producer')
        if not any(d['relation_type']=='USES_INPUT' for d in r['dependencies']):raise ContractError('no_input')
    with con:
        con.execute('INSERT INTO evaluation_run VALUES (?,?,?,?,?,?,?,?)',(
            config['run_id'],'DIAGNOSTIC',config['code_sha'],config['config_sha'],config['input_manifest_sha'],'COMPLETE_DIAGNOSTIC','NOT_APPROVED',config['created_at']))
        for r in config['results']:
            rid='res-'+digest(canonical([config['run_id'],r['series'],r['unit_id'],r['metric_key']]))[:24]
            val=None if r.get('value') is None else str(Decimal(str(r['value'])))
            con.execute('INSERT INTO evaluation_result VALUES (?,?,?,?,?,?,?,?)', (rid,config['run_id'],r['series'],r['unit_id'],r['metric_key'],val,r['unit'],'HOLD_MISSING' if val is None else 'DIAGNOSTIC'))
            for d in r['dependencies']:
                con.execute('INSERT OR IGNORE INTO lineage_evidence VALUES (?,?,?,?)',(d['evidence_id'],d['evidence_sha'],d['evidence_kind'],d['source_locator']))
                con.execute('INSERT INTO result_dependency VALUES(?,?,?,?,?,?,?)',(rid,d['evidence_id'],d['relation_type'],d['target_namespace'],d['target_key'],d['source_sha'],d['verification_state']))
    return {'run_id':config['run_id'],'result_count':len(config['results']),'status':'COMPLETE_DIAGNOSTIC','approval':'NOT_APPROVED'}