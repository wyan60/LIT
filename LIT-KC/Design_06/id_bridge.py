#!/usr/bin/env python3
"""Standalone proof-of-contract for a versioned LIT Knowledge Core ID bridge.
Never opens/writes any production DB. Creation of bridge DB only at explicit new output path.
"""
import hashlib, json, sqlite3, pathlib, re, argparse
SCHEMA='''
PRAGMA foreign_keys=ON;
CREATE TABLE origin_snapshot(
 origin_id TEXT PRIMARY KEY, namespace TEXT NOT NULL, sha256 TEXT NOT NULL,
 version_label TEXT NOT NULL, verification_state TEXT NOT NULL CHECK(verification_state IN ('DOCUMENTED','BYTES_VERIFIED')),
 UNIQUE(namespace,sha256), CHECK(length(sha256)=64)
);
CREATE TABLE id_bridge(
 bridge_id TEXT PRIMARY KEY, origin_id TEXT NOT NULL REFERENCES origin_snapshot(origin_id),
 source_table TEXT NOT NULL, source_key TEXT NOT NULL, target_namespace TEXT NOT NULL,
 target_key TEXT NOT NULL, relation TEXT NOT NULL CHECK(relation IN ('IDENTIFIES','MAPS_TO','DERIVED_FROM')),
 evidence_ref TEXT NOT NULL, verification_state TEXT NOT NULL CHECK(verification_state IN ('DOCUMENTED','LIVE_VERIFIED','HOLD')),
 UNIQUE(origin_id,source_table,source_key,target_namespace,target_key,relation)
);
CREATE TABLE bridge_audit(
 audit_id TEXT PRIMARY KEY, bridge_id TEXT NOT NULL REFERENCES id_bridge(bridge_id),
 finding TEXT NOT NULL, evidence_sha256 TEXT NOT NULL, recorded_at TEXT NOT NULL,
 CHECK(length(evidence_sha256)=64)
);
CREATE INDEX idx_bridge_lookup ON id_bridge(origin_id,source_table,source_key);
'''
HEX=re.compile(r'^[0-9a-f]{64}$')

class BridgeError(Exception):pass

def create(path):
    p=pathlib.Path(path)
    if p.exists():raise FileExistsError('Refusing to overwrite '+str(p))
    p.parent.mkdir(parents=True,exist_ok=True)
    with sqlite3.connect(p) as con:con.executescript(SCHEMA)

def select(con, *, origin_id, source_table, source_key, target_namespace):
    origin=con.execute('SELECT verification_state FROM origin_snapshot WHERE origin_id=?',(origin_id,)).fetchone()
    if origin is None or origin[0]!='BYTES_VERIFIED':return {'state':'HOLD','reason':'origin_bytes_not_verified'}
    rows=con.execute('''SELECT target_key,verification_state FROM id_bridge WHERE origin_id=? AND source_table=? AND source_key=? AND target_namespace=? AND relation='IDENTIFIES' ''', (origin_id,source_table,source_key,target_namespace)).fetchall()
    if not rows:return {'state':'HOLD','reason':'bridge_missing'}
    if len(rows)!=1:return {'state':'HOLD','reason':'ambiguous_mapping','candidate_count':len(rows)}
    if rows[0][1]!='LIVE_VERIFIED':return {'state':'HOLD','reason':'bridge_not_live_verified'}
    return {'state':'RESOLVED','target_key':rows[0][0]}

def validate_snapshot_record(sha):
    if not HEX.fullmatch(sha):raise BridgeError('Invalid SHA256 digest')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--new-output',required=True)
    a=ap.parse_args();create(a.new_output);print(json.dumps({'state':'CREATED_EMPTY','new_file':a.new_output,'production_modified':False}))