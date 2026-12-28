import sqlite3, tempfile, pathlib, hashlib, importlib.util, json, shutil
spec=importlib.util.spec_from_file_location('adapter',str(pathlib.Path(__file__).parent/'readonly_bridge.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
with tempfile.TemporaryDirectory() as td:
 p=pathlib.Path(td)/'p3.sqlite'
 cx=sqlite3.connect(p)
 cx.executescript('''
 PRAGMA foreign_keys=ON;
 CREATE TABLE evaluation_items(item_id TEXT PRIMARY KEY,axis TEXT,name_ja TEXT);
 CREATE TABLE coefficient_definitions(coefficient_id TEXT PRIMARY KEY,item_id TEXT REFERENCES evaluation_items(item_id),name_ja TEXT,unit TEXT,status TEXT);
 CREATE TABLE calculation_rules(rule_id TEXT PRIMARY KEY,coefficient_id TEXT REFERENCES coefficient_definitions(coefficient_id),formula TEXT,status TEXT);
 CREATE TABLE coefficient_values(value_id TEXT PRIMARY KEY,coefficient_id TEXT REFERENCES coefficient_definitions(coefficient_id),rule_id TEXT REFERENCES calculation_rules(rule_id),value REAL,status TEXT);
 CREATE TABLE applicability_rules(applicability_id TEXT PRIMARY KEY,coefficient_id TEXT REFERENCES coefficient_definitions(coefficient_id),class_code TEXT);
 CREATE TABLE data_sources(source_id TEXT PRIMARY KEY,title TEXT);
 CREATE TABLE source_artifacts(artifact_id TEXT PRIMARY KEY,source_id TEXT REFERENCES data_sources(source_id),source_url TEXT);
 CREATE TABLE source_observations(observation_id TEXT PRIMARY KEY,artifact_id TEXT REFERENCES source_artifacts(artifact_id),value REAL);
 CREATE TABLE coefficient_lineage(lineage_id TEXT PRIMARY KEY,value_id TEXT REFERENCES coefficient_values(value_id),observation_id TEXT REFERENCES source_observations(observation_id),input_role TEXT);
 INSERT INTO evaluation_items VALUES('EC-01','EC','地価');
 INSERT INTO coefficient_definitions VALUES('C1','EC-01','単価','JPY/m2','NOT_APPROVED');
 INSERT INTO calculation_rules VALUES('R1','C1','area weighted mean','DRAFT');
 INSERT INTO coefficient_values VALUES('V1','C1','R1',3.5,'NOT_APPROVED');
 INSERT INTO coefficient_values VALUES('V2','C1','R1',4.5,'NOT_APPROVED');
 INSERT INTO applicability_rules VALUES('A1','C1','16');
 INSERT INTO data_sources VALUES('S1','出典');
 INSERT INTO source_artifacts VALUES('F1','S1','https://example.org/');
 INSERT INTO source_observations VALUES('O1','F1',3.5);
 INSERT INTO coefficient_lineage VALUES('L1','V1','O1','observation');
 INSERT INTO coefficient_lineage VALUES('L2','V2','O1','observation');
 ''');cx.commit();cx.close()
 original=m.sha256(p)
 assert original!=m.EXPECTED_P3
 try:m.build(p);raise AssertionError('should reject unknown SHA')
 except ValueError as ex:assert 'SHA mismatch' in str(ex)
 data=m.build(p,unsafe=True)
 assert data['counts']['evaluation_items']==1
 assert data['counts']['values']==2
 assert data['counts']['nodes']==11
 assert all(x['evidence_status']=='TEST_ONLY' for x in data['edges'])
 assert len([x for x in data['edges'] if x['relation']=='has_versioned_value'])==2
 assert data['scientific_acceptance']=='NOT_ATTESTED'
 assert len([x for x in data['nodes'] if x['attributes'].get('value')==3.5])>=1
 assert m.sha256(p)==original
 # An active WAL must fail closed.
 pathlib.Path(str(p)+'-wal').write_bytes(b'nonempty')
 try:m.build(p,unsafe=True);raise AssertionError('WAL accepted')
 except ValueError as ex:assert 'WAL' in str(ex)
 pathlib.Path(str(p)+'-wal').unlink()
 # Verify no unauthorized inferred relation to historic A05 results.
 assert all('A05' not in x['relation'] for x in data['edges'])
 print(json.dumps({'result':'PASS','checks':10,'nodes':len(data['nodes']),'edges':len(data['edges']),'source_unchanged':True},ensure_ascii=False))
