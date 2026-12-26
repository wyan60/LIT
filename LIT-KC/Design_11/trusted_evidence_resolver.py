#!/usr/bin/env python3
"""LIT KC Design_11 research-only Trusted Evidence Resolver.

Fail-closed identity + byte evidence verification. No trust promotion or master writes.
Design_07 bridge is a SECONDARY evidence snapshot, not original Phase3 source DB.
"""
from __future__ import annotations
import hashlib, json, pathlib, sqlite3, stat

HEX = set('0123456789abcdef')
ALLOWED_TABLES = {
    'phase2': {'class_dictionary','indicator_dictionary','source_document','query_rule'},
    'phase3': {'evaluation_items','coefficient_definitions','coefficient_values','calculation_rules','applicability_rules','source_observations','source_artifacts','data_sources','coefficient_sets','update_runs'},
}
class EvidenceHold(Exception):
    def __init__(self,reason):
        self.reason=reason; super().__init__(reason)

def _sha_hex(value):return isinstance(value,str) and len(value)==64 and set(value)<=HEX

def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def canonical(o):return json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode('utf-8')

def sha_file(p,limit=1024*1024*128):
    h=hashlib.sha256();n=0
    with open(p,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            n+=len(chunk)
            if n>limit:raise EvidenceHold('FILE_TOO_LARGE')
            h.update(chunk)
    return h.hexdigest()

class TrustedEvidenceResolver:
    """Read-only, never mutates evidence or bridge. Cap at DOCUMENTED; no authority trust store."""
    def __init__(self,bridge_path,expected_bridge_sha,evidence_root):
        self.path=pathlib.Path(bridge_path)
        if not self.path.is_file() or self.path.is_symlink():raise EvidenceHold('BRIDGE_NOT_REGULAR')
        self.root=pathlib.Path(evidence_root).resolve(strict=True)
        if not self.root.is_dir():raise EvidenceHold('ROOT_NOT_DIRECTORY')
        if not _sha_hex(expected_bridge_sha) or sha_file(self.path)!=expected_bridge_sha:
            raise EvidenceHold('BRIDGE_SHA_MISMATCH')
        for suff in ('-wal','-shm'):
            if pathlib.Path(str(self.path)+suff).exists():raise EvidenceHold('BRIDGE_SIDECAR')
        self.con=sqlite3.connect(self.path.resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
        self.con.execute('PRAGMA query_only=ON')
        self.con.execute('PRAGMA foreign_keys=ON')
        if self.con.execute('PRAGMA quick_check').fetchone()[0]!='ok':raise EvidenceHold('BRIDGE_INTEGRITY')
        if self.con.execute('PRAGMA foreign_key_check').fetchall():raise EvidenceHold('BRIDGE_FOREIGN_KEY')
        if self.con.execute('SELECT COUNT(*) FROM audit_issue').fetchone()[0]:raise EvidenceHold('BRIDGE_AUDIT_ISSUE')
        self.initial_bridge_sha=expected_bridge_sha
    def close(self):
        self.con.close()
        if sha_file(self.path)!=self.initial_bridge_sha:raise EvidenceHold('BRIDGE_CHANGED_DURING_READ')
    def _material(self,relative,expected_sha):
        if not _sha_hex(expected_sha):raise EvidenceHold('INVALID_MATERIAL_SHA')
        q=pathlib.Path(relative)
        if q.is_absolute() or not q.parts or any(x in ('.','..') for x in q.parts):raise EvidenceHold('INVALID_MATERIAL_PATH')
        target=self.root.joinpath(q)
        # deny symlinks within root; do not expose arbitrary local files
        at=self.root
        for part in q.parts:
            at=at/part
            if at.is_symlink():raise EvidenceHold('MATERIAL_SYMLINK')
        try:p=target.resolve(strict=True)
        except FileNotFoundError:raise EvidenceHold('MATERIAL_MISSING')
        if self.root not in p.parents or not p.is_file():raise EvidenceHold('MATERIAL_OUTSIDE_ROOT')
        if sha_file(p)!=expected_sha:raise EvidenceHold('MATERIAL_SHA_MISMATCH')
        return p.read_bytes()
    def resolve_identity(self,namespace,source_table,source_key,origin_sha):
        if namespace not in ALLOWED_TABLES or source_table not in ALLOWED_TABLES[namespace]:raise EvidenceHold('TABLE_NOT_ALLOWLISTED')
        if not _sha_hex(origin_sha):raise EvidenceHold('ORIGIN_SHA_INVALID')
        origin_id=f'{namespace}@{origin_sha}'
        origin=self.con.execute('SELECT check_status FROM source_snapshot WHERE origin_id=? AND namespace=? AND sha256=?',(origin_id,namespace,origin_sha)).fetchone()
        if origin is None or origin[0]!='READ_ONLY_VERIFIED':raise EvidenceHold('ORIGIN_NOT_VERIFIED_IN_BRIDGE')
        key=json.dumps(source_key,ensure_ascii=False,separators=(',',':'))
        rows=self.con.execute('SELECT canonical_ref,membership_verified,semantic_status FROM source_identity WHERE origin_id=? AND source_table=? AND source_key_json=?',(origin_id,source_table,key)).fetchall()
        if len(rows)!=1:raise EvidenceHold('IDENTITY_MISSING_OR_AMBIGUOUS')
        ref,member,semantic=rows[0]
        if member!=1 or semantic!='IDENTITY_ONLY':raise EvidenceHold('IDENTITY_NOT_VERIFIED')
        return {'canonical_ref':ref,'membership':'VERIFIED_IN_BRIDGE','semantic':'IDENTITY_ONLY','source_snapshot_sha':origin_sha}
    def resolve(self,req):
        """Checks actual evidence bytes, exact JSON binding, and Design_07 membership.
        Returns DOCUMENTED only. Does NOT prove scientific/model selection or row execution.
        """
        keys={'run_id','result_id','metric_key','relation_type','target_namespace','source_table','source_key','origin_sha','evidence_path','evidence_sha'}
        if not keys<=req.keys():raise EvidenceHold('REQUEST_FIELDS_MISSING')
        if req['relation_type'] not in {'USES_COEFFICIENT','USES_RULE','USES_SET','USES_INPUT'}:raise EvidenceHold('RELATION_NOT_ALLOWLISTED')
        b=self._material(req['evidence_path'],req['evidence_sha'])
        try:data=json.loads(b)
        except (ValueError,UnicodeDecodeError):raise EvidenceHold('EVIDENCE_JSON_INVALID')
        if not isinstance(data,dict) or data.get('kind')!='ROW_EXECUTION_CLAIM':raise EvidenceHold('EVIDENCE_KIND_INVALID')
        signed_fields=('run_id','result_id','metric_key','relation_type','target_namespace','source_table','source_key','origin_sha')
        if any(data.get(k)!=req.get(k) for k in signed_fields):raise EvidenceHold('EVIDENCE_SUBJECT_MISMATCH')
        v=self.resolve_identity(req['target_namespace'],req['source_table'],req['source_key'],req['origin_sha'])
        return {'gate':'DOCUMENTED_ONLY','evidence_byte_sha_verified':True,'bridge_identity':v['membership'],
            'semantic_status':'IDENTITY_ONLY','row_execution':'CLAIM_UNTRUSTED','authority':'NOT_VERIFIED',
            'scientific_approval':'NOT_APPROVED','may_mark_row_verified':False,'may_publish':False}

def resolve_safely(resolver,request):
    try:return resolver.resolve(request)
    except EvidenceHold as ex:return {'gate':'HOLD','reason':ex.reason,'may_mark_row_verified':False,'may_publish':False}