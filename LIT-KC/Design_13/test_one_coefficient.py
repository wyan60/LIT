import pathlib,tempfile,sqlite3,hashlib,json
import audit_one_coefficient as m
r={}
with tempfile.TemporaryDirectory() as td:
 t=pathlib.Path(td); (t/'input').mkdir(); (t/'audit').mkdir(); db=t/'input'/'fixture.sqlite'
 with sqlite3.connect(db) as c:
  c.executescript('CREATE TABLE coefficient_definitions(coefficient_id TEXT PRIMARY KEY,name TEXT);CREATE TABLE coefficient_values(value_id TEXT PRIMARY KEY,coefficient_id TEXT,rule_id TEXT,numeric_value TEXT);CREATE TABLE calculation_rules(rule_id TEXT PRIMARY KEY,formula TEXT);CREATE TABLE applicability_rules(applicability_id TEXT);')
  c.execute("INSERT INTO coefficient_definitions VALUES('C1','test')");c.execute("INSERT INTO coefficient_values VALUES('V1','C1','R1','2.3')");c.execute("INSERT INTO calculation_rules VALUES('R1','x*y')")
  c.commit()
 original=m.EXPECTED;m.EXPECTED=m.sha(db)
 try:
  out=t/'audit'/'out';s=m.main(db,out,'C1','PR01_Forest2024')
  r['real_bytes_sha_verified_in_fixture']=s['source_sha256']==m.sha(db)
  r['definition_join']=s['definition_count']==1
  r['value_candidate_count']=s['coefficient_value_candidates']==1
  r['rule_join']=s['rule_count']==1
  r['source_not_changed']=s['origin_unchanged']
  r['no_scientific_promotion']=s['scientific_approval']=='NOT_APPROVED'
  r['no_A05_promotion']=not s['A05_lineage_verified']
  r['private_public_split']=(out/'PRIVATE_ONE_COEFFICIENT.json').exists() and 'numeric_value' not in (out/'PUBLIC_SUMMARY.json').read_text()
  try:m.main(db,out,'C1','PR01_Forest2024');r['no_overwrite']=False
  except m.Hold:r['no_overwrite']=True
  try:m.main(db,t/'audit'/'out2','BAD','PR01_Forest2024');r['unknown_coefficient_rejected']=False
  except m.Hold:r['unknown_coefficient_rejected']=True
  m.EXPECTED='0'*64
  try:m.main(db,t/'audit'/'out3','C1','PR01_Forest2024');r['wrong_sha_rejected']=False
  except m.Hold:r['wrong_sha_rejected']=True
  m.EXPECTED=original
  r['source_sqlite_integrity']=sqlite3.connect(db).execute('PRAGMA integrity_check').fetchone()[0]=='ok'
 finally:m.EXPECTED=original
print(json.dumps({'count':len(r),'all_pass':all(r.values()),'tests':r},indent=2));assert all(r.values())
pathlib.Path(__file__).with_name('SYNTHETIC_TESTS.json').write_text(json.dumps({'count':len(r),'all_pass':all(r.values()),'tests':r},indent=2)+'\n')