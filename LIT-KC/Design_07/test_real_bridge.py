import tempfile, sqlite3, pathlib, hashlib, json
from verify_real_bridge import run, digest, EXPECTED
checks={}
with tempfile.TemporaryDirectory() as td:
 root=pathlib.Path(td);(root/'sources').mkdir();a=root/'sources/p2.sqlite';b=root/'sources/p3.sqlite'
 with sqlite3.connect(a) as c:
  c.executescript("CREATE TABLE indicator_dictionary(metric_id TEXT PRIMARY KEY); INSERT INTO indicator_dictionary VALUES ('M1'); CREATE TABLE class_dictionary(level TEXT,class_id INTEGER,PRIMARY KEY(level,class_id)); INSERT INTO class_dictionary VALUES('fine',1);")
 with sqlite3.connect(b) as c:
  c.executescript("CREATE TABLE coefficient_values(value_id TEXT PRIMARY KEY); INSERT INTO coefficient_values VALUES('V1'); CREATE TABLE calculation_rules(rule_id TEXT PRIMARY KEY); INSERT INTO calculation_rules VALUES('R1');")
 expected={'phase2':digest(a),'phase3':digest(b)}
 before=[digest(a),digest(b)]
 report=run(a,b,root/'new',expected)
 checks['source_byte_hash_unchanged']=[digest(a),digest(b)]==before
 checks['independent_sqlite_created']=(root/'new/identity_bridge.sqlite').is_file()
 checks['read_only_sources_verified']=report['actual_originals_read_only_verified']
 checks['identity_count_exact']=report['identity_record_count']==4
 checks['a05_hold']=report['a05_row_lineage']=='NOT_CHECKED'
 checks['semantic_hold']=report['identity_links_not_semantic_bridges']
 with sqlite3.connect(root/'new/identity_bridge.sqlite') as c:
  checks['all_identity_only']=c.execute("SELECT COUNT(*) FROM source_identity WHERE semantic_status!='IDENTITY_ONLY'").fetchone()[0]==0
  checks['unrecognized_schema_recorded_hold']=c.execute('SELECT COUNT(*) FROM audit_issue').fetchone()[0]>0
 try:run(a,b,root/'new',expected);checks['no_output_overwrite']=False
 except FileExistsError:checks['no_output_overwrite']=True
 try:run(a,b,root/'wrong',{'phase2':'0'*64,'phase3':expected['phase3']});checks['sha_mismatch_fails_closed']=False
 except RuntimeError:checks['sha_mismatch_fails_closed']=not (root/'wrong').exists()
 (root/'sources/p3.sqlite-wal').write_bytes(b'WAL')
 try:run(a,b,root/'wal',expected);checks['wal_presence_fails_closed']=False
 except RuntimeError:checks['wal_presence_fails_closed']=not (root/'wal').exists()
print(json.dumps({'test_scope':'synthetic only','tests':checks,'passed':sum(checks.values()),'total':len(checks),'all_pass':all(checks.values())},indent=2))
assert all(checks.values())