#!/usr/bin/env python3
"""Design_12 experimental computation-and-replay contract.
Uses read-only Design_07 original-ID bridge + synthetic numeric inputs.
Not a certified calculation engine; never upgrades A05 or science approval.
"""
from __future__ import annotations
import hashlib, json, sqlite3, pathlib
from decimal import Decimal, InvalidOperation

BRIDGE_SHA='564be27d3fcaa898d21db74943821f63bf613b4dd6eb85c0de01aece224bf3dc'

def canonical(o): return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def file_sha(p): return sha(pathlib.Path(p).read_bytes())
class Hold(ValueError): pass

def exact_decimal(s):
    if isinstance(s,bool) or not isinstance(s,str): raise Hold('DECIMAL_STRING_REQUIRED')
    try: d=Decimal(s)
    except InvalidOperation: raise Hold('INVALID_DECIMAL')
    if not d.is_finite(): raise Hold('NONFINITE_DECIMAL')
    return d

def check_bridge(bridge_path, expected_sha=BRIDGE_SHA):
    p=pathlib.Path(bridge_path)
    if not p.is_file() or p.is_symlink():raise Hold('BRIDGE_FILE_INVALID')
    for suffix in ('-wal','-shm'):
        if pathlib.Path(str(p)+suffix).exists(): raise Hold('BRIDGE_SIDECAR')
    if file_sha(p)!=expected_sha:raise Hold('BRIDGE_SHA_MISMATCH')
    db=sqlite3.connect(p.resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
    db.execute('PRAGMA query_only=ON')
    if db.execute('PRAGMA quick_check').fetchone()[0]!='ok' or db.execute('PRAGMA foreign_key_check').fetchall() or db.execute('SELECT count(*) FROM audit_issue').fetchone()[0]:
        db.close();raise Hold('BRIDGE_INTEGRITY')
    return db

def select_identity(db, *, table, namespace='phase3'):
    permitted={'coefficient_values','calculation_rules'}
    if table not in permitted:raise Hold('TABLE_NOT_ALLOWLISTED')
    rows=db.execute('''SELECT s.source_key_json,s.canonical_ref,s.origin_id FROM source_identity s
       JOIN source_snapshot t ON t.origin_id=s.origin_id WHERE t.namespace=? AND s.source_table=?
       AND s.membership_verified=1 AND s.semantic_status='IDENTITY_ONLY'
       AND t.check_status='READ_ONLY_VERIFIED' ORDER BY s.source_key_json''',(namespace,table)).fetchall()
    if not rows:raise Hold('NO_VERIFIED_IDENTITIES')
    key,ref,origin=rows[0]
    return {'table':table,'source_key':json.loads(key),'canonical_ref':ref,'origin_id':origin}

def assert_identity(db, ident):
    if ident.get('table') not in {'coefficient_values','calculation_rules'} or not isinstance(ident.get('source_key'),list):raise Hold('IDENTITY_INVALID')
    r=db.execute('''SELECT membership_verified,semantic_status FROM source_identity
       WHERE origin_id=? AND source_table=? AND source_key_json=?''',(ident.get('origin_id'),ident['table'],json.dumps(ident['source_key'],ensure_ascii=False,separators=(',',':')))).fetchall()
    if len(r)!=1 or r[0]!=(1,'IDENTITY_ONLY'):raise Hold('IDENTITY_NOT_IN_BRIDGE')
    ns,_,origin=ident['origin_id'].partition('@')
    if ns!='phase3' or len(origin)!=64:raise Hold('WRONG_ORIGIN')
    return True

def compute_new_receipt(bridge_path, inputs, output_path):
    """Inputs are deliberately synthetic; record the *actual executed operation*.
    A result is REPLAY_VERIFIED_DIAGNOSTIC, never scientific ROW_VERIFIED.
    """
    out=pathlib.Path(output_path)
    if out.exists():raise FileExistsError('NO_OVERWRITE')
    db=check_bridge(bridge_path)
    try:
        coefficient=inputs['coefficient_identity'];rule=inputs['rule_identity']
        if coefficient['table']!='coefficient_values' or rule['table']!='calculation_rules':raise Hold('WRONG_IDENTITY_ROLE')
        for identity in (coefficient,rule):assert_identity(db,identity)
        if coefficient['origin_id']!=rule['origin_id']:raise Hold('SNAPSHOT_MISMATCH')
        q=exact_decimal(inputs['quantity']);c=exact_decimal(inputs['synthetic_coefficient'])
        if inputs.get('operation')!='synthetic_multiply_v1':raise Hold('FORMULA_UNTRUSTED')
        if inputs.get('input_unit')!='m2' or inputs.get('coefficient_unit')!='synthetic_unit_per_m2':raise Hold('UNIT_MISMATCH')
        result=q*c
        if not result.is_finite():raise Hold('RESULT_NONFINITE')
        # The coefficient numeric literal is a synthetic test value, NOT loaded from Phase3.
        bindings={'input':inputs,'computed_result':str(result),'output_unit':'synthetic_unit',
                  'source_bridge_sha256':BRIDGE_SHA,'execution_contract':'Design12/synthetic_multiply_v1',
                  'identity_status':'IDENTITY_ONLY','coefficient_value_provenance':'SYNTHETIC_LITERAL',
                  'formula_authority':'SYNTHETIC_EXECUTION_ONLY','scientific_approval':'NOT_APPROVED',
                  'row_lineage_status':'DIAGNOSTIC_REPLAY_ONLY'}
        receipt={'payload':bindings,'payload_sha256':sha(canonical(bindings))}
        out.parent.mkdir(parents=True,exist_ok=True)
        with out.open('xb') as f:f.write(canonical(receipt)+b'\n')
        return receipt
    finally:db.close()

def replay_receipt(bridge_path, receipt_path):
    try:
        p=pathlib.Path(receipt_path)
        if not p.is_file() or p.is_symlink():raise Hold('RECEIPT_FILE_INVALID')
        receipt=json.loads(p.read_bytes())
        payload=receipt['payload']
        if sha(canonical(payload))!=receipt['payload_sha256']:raise Hold('RECEIPT_SHA_MISMATCH')
        if payload['source_bridge_sha256']!=BRIDGE_SHA:raise Hold('SNAPSHOT_CHANGED')
        if payload['execution_contract']!='Design12/synthetic_multiply_v1':raise Hold('UNTRUSTED_EXECUTION_CONTRACT')
        if any(payload[k]!=v for k,v in [('identity_status','IDENTITY_ONLY'),('coefficient_value_provenance','SYNTHETIC_LITERAL'),('scientific_approval','NOT_APPROVED'),('row_lineage_status','DIAGNOSTIC_REPLAY_ONLY')]):raise Hold('CLAIMED_UNSUPPORTED_TRUST')
        d=payload['input']
        db=check_bridge(bridge_path)
        try:
            for identity in (d['coefficient_identity'],d['rule_identity']):assert_identity(db,identity)
            if d['coefficient_identity']['origin_id']!=d['rule_identity']['origin_id']:raise Hold('SNAPSHOT_MISMATCH')
        finally:db.close()
        if d['operation']!='synthetic_multiply_v1' or d['input_unit']!='m2' or d['coefficient_unit']!='synthetic_unit_per_m2':raise Hold('OP_OR_UNIT_INVALID')
        expected=str(exact_decimal(d['quantity'])*exact_decimal(d['synthetic_coefficient']))
        if expected!=payload['computed_result']:raise Hold('RESULT_REPLAY_MISMATCH')
        return {'gate':'REPLAY_VERIFIED_DIAGNOSTIC','receipt_sha256':file_sha(p),'calculated_result':expected,
                'scientific_approval':'NOT_APPROVED','may_mark_A05_row_verified':False,'may_promote_coefficients':False}
    except (KeyError,TypeError,ValueError,OverflowError,json.JSONDecodeError) as e:
        if isinstance(e,Hold):return {'gate':'HOLD','reason':str(e),'may_mark_A05_row_verified':False}
        return {'gate':'HOLD','reason':'MALFORMED_RECEIPT','may_mark_A05_row_verified':False}