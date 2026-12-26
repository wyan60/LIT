#!/usr/bin/env python3
"""Design_07: non-destructive, read-only, versioned identity-reference verifier.

Creates an independent SQLite with source-ID identity references ONLY. Does not
claim scientific approval, formula equivalence, or an A05 evaluation run lineage.
Uses standard library. Outputs must be in a NEW directory, away from originals.
"""
import argparse, hashlib, json, pathlib, sqlite3, sys, datetime, os, re
from urllib.parse import quote

EXPECTED = {
 'phase2': '6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd',
 'phase3': 'a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85'
}
TABLE_KEYS = {
 'phase2': {'class_dictionary': ('level','class_id'), 'indicator_dictionary': ('metric_id',),
            'source_document': ('filename',), 'query_rule': ('rule_id',)},
 'phase3': {'evaluation_items': ('item_id',), 'coefficient_definitions': ('coefficient_id',),
            'coefficient_values': ('value_id',), 'calculation_rules': ('rule_id',),
            'applicability_rules': ('applicability_id',), 'source_observations': ('observation_id',),
            'source_artifacts': ('artifact_id',), 'data_sources': ('source_id',),
            'coefficient_sets': ('set_id',), 'update_runs': ('run_id',)}
}
# Certain database revisions may name the PK columns differently. In that case
# the script DOES NOT guess; it marks that table HOLD and records its actual schema.
SCHEMA = '''PRAGMA foreign_keys=ON;
CREATE TABLE source_snapshot(origin_id TEXT PRIMARY KEY, namespace TEXT NOT NULL,sha256 TEXT NOT NULL,
  table_count INTEGER NOT NULL, verified_at TEXT NOT NULL, check_status TEXT NOT NULL);
CREATE TABLE source_identity(origin_id TEXT NOT NULL REFERENCES source_snapshot(origin_id),
  source_table TEXT NOT NULL, source_key_json TEXT NOT NULL, canonical_ref TEXT NOT NULL,
  membership_verified INTEGER NOT NULL CHECK(membership_verified IN (0,1)),
  semantic_status TEXT NOT NULL CHECK(semantic_status IN ('IDENTITY_ONLY','HOLD')),
  PRIMARY KEY(origin_id, source_table, source_key_json), UNIQUE(canonical_ref));
CREATE TABLE audit_issue(issue_id INTEGER PRIMARY KEY AUTOINCREMENT, origin_id TEXT NOT NULL,
  issue TEXT NOT NULL, details TEXT NOT NULL);
'''

def digest(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()

def qi(n): return '"'+n.replace('"','""')+'"'

def audit_original(path, namespace, expected):
 p=pathlib.Path(path).expanduser().resolve(strict=True)
 if not p.is_file(): raise ValueError('Original not a regular file')
 for ext in ('-wal','-shm'):
  side=pathlib.Path(str(p)+ext)
  if side.exists(): raise RuntimeError('HOLD: SQLite sidecar exists: '+str(side))
 before=digest(p)
 if before!=expected: raise RuntimeError(f'HOLD SHA mismatch {namespace}: actual {before}, expected {expected}')
 con=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
 try:
  con.execute('PRAGMA query_only=ON')
  check=con.execute('PRAGMA quick_check').fetchone()[0]
  fk=len(con.execute('PRAGMA foreign_key_check').fetchall())
  names={r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")}
  if check!='ok' or fk: raise RuntimeError('HOLD SQLite integrity/fk error')
  identities=[]; issues=[];counts={}
  for table, cols in TABLE_KEYS[namespace].items():
   if table not in names:
    issues.append((table,'table_missing'));continue
   actual={r[1] for r in con.execute(f'PRAGMA table_info({qi(table)})')}
   if not set(cols)<=actual:
    issues.append((table,'key_columns_not_found: '+','.join(cols)+' actual='+','.join(sorted(actual))));continue
   where=' AND '.join(f'{qi(c)} IS NOT NULL' for c in cols)
   rows=con.execute(f'SELECT {", ".join(map(qi,cols))} FROM {qi(table)} WHERE {where}').fetchall()
   all_n=con.execute(f'SELECT COUNT(*) FROM {qi(table)}').fetchone()[0]
   keys=[json.dumps(list(r),ensure_ascii=False,separators=(',',':')) for r in rows]
   if len(keys)!=len(set(keys)):
    issues.append((table,'duplicate_ID_or_composite_key'));continue
   if len(keys)!=all_n:
    issues.append((table,'NULL_ID_present'));continue
   counts[table]=len(keys)
   identities.extend((table,key) for key in keys)
 finally: con.close()
 after=digest(p)
 if after!=before:raise RuntimeError('HOLD original changed during read')
 return {'origin_id':namespace+'@'+before,'namespace':namespace,'sha256':before,
   'table_count':len(names),'quick_check':check,'foreign_key_errors':fk,
   'identities':identities,'issues':issues,'counts':counts,'sha_unchanged':True}

def run(p2,p3,out,expected=EXPECTED):
 # New output directory only, and never inside either source DB folder.
 output=pathlib.Path(out).expanduser().absolute()
 src=[pathlib.Path(p).expanduser().resolve(strict=True) for p in (p2,p3)]
 if output.exists():raise FileExistsError('Refusing to reuse existing output: '+str(output))
 if any(output==s.parent or s.parent in output.parents for s in src):
  raise ValueError('Output cannot be beneath source database parent directory')
 # Audit all originals BEFORE creating any result files.
 audits=[audit_original(src[0],'phase2',expected['phase2']),audit_original(src[1],'phase3',expected['phase3'])]
 output.mkdir(parents=True)
 db=output/'identity_bridge.sqlite'
 with sqlite3.connect(db) as con:
  con.executescript(SCHEMA)
  for a in audits:
   con.execute('INSERT INTO source_snapshot VALUES (?,?,?,?,?,?)',
      (a['origin_id'],a['namespace'],a['sha256'],a['table_count'],datetime.datetime.now(datetime.timezone.utc).isoformat(),'READ_ONLY_VERIFIED'))
   for table,key in a['identities']:
    uri=f"kc-origin://{a['namespace']}/{a['sha256']}/{quote(table,safe='')}/{quote(key,safe='')}"
    con.execute('INSERT INTO source_identity VALUES (?,?,?,?,1,?)',(a['origin_id'],table,key,uri,'IDENTITY_ONLY'))
   for t,issue in a['issues']:
    con.execute('INSERT INTO audit_issue(origin_id,issue,details) VALUES (?,?,?)',(a['origin_id'],'HOLD',t+':'+issue))
  integrity=con.execute('PRAGMA integrity_check').fetchone()[0]
  fk=con.execute('PRAGMA foreign_key_check').fetchall()
  if integrity!='ok' or fk:raise RuntimeError('HOLD independent bridge integrity failed')
 status={'gate':'HOLD_RESEARCH_DIRECTOR','actual_originals_read_only_verified':True,
  'a05_row_lineage':'NOT_CHECKED','scientific_approval':'NOT_INFERRED',
  'identity_links_not_semantic_bridges':True,'originals':[{'origin_id':x['origin_id'],'sha256':x['sha256'],
   'table_count':x['table_count'],'row_counts':x['counts'],'hold_issues':x['issues']} for x in audits],
  'identity_record_count':con.execute('SELECT COUNT(*) FROM source_identity').fetchone()[0],
  'bridge_integrity_check':integrity}
 (output/'AUDIT_RESULT.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 (output/'SHA256SUMS.txt').write_text(''.join(f'{digest(output/n)}  {n}\n' for n in ['identity_bridge.sqlite','AUDIT_RESULT.json']),encoding='utf-8')
 return status

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--phase2',required=True);ap.add_argument('--phase3',required=True);ap.add_argument('--new-output',required=True)
 a=ap.parse_args()
 try: print(json.dumps(run(a.phase2,a.phase3,a.new_output),ensure_ascii=False,indent=2))
 except Exception as e: print(json.dumps({'state':'HOLD','error':str(e)},ensure_ascii=False),file=sys.stderr);sys.exit(2)