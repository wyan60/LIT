#!/usr/bin/env python3
"""Fixture tests only; no official database or bypass used."""
import tempfile,pathlib,sqlite3,sys,json,importlib.util,unittest,hashlib
import verify_mac_c9 as v
class Cases(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.p=pathlib.Path(self.tmp.name)/'fixture.sqlite';self.cx=sqlite3.connect(self.p)
  self.cx.executescript('''CREATE TABLE evaluation_items(item_id TEXT PRIMARY KEY);CREATE TABLE coefficient_definitions(coefficient_id TEXT PRIMARY KEY,item_id TEXT);CREATE TABLE coefficient_values(value_id TEXT PRIMARY KEY,coefficient_id TEXT,rule_id TEXT,value REAL);CREATE TABLE calculation_rules(rule_id TEXT PRIMARY KEY,coefficient_id TEXT,formula TEXT);CREATE TABLE coefficient_lineage(lineage_id TEXT PRIMARY KEY,value_id TEXT,observation_id TEXT);CREATE TABLE source_observations(observation_id TEXT PRIMARY KEY,artifact_id TEXT);CREATE TABLE source_artifacts(artifact_id TEXT PRIMARY KEY,source_id TEXT);CREATE TABLE data_sources(source_id TEXT PRIMARY KEY);
  INSERT INTO evaluation_items VALUES('TEST_ITEM');INSERT INTO coefficient_definitions VALUES('TEST_C','TEST_ITEM');INSERT INTO coefficient_values VALUES('TEST_V','TEST_C','TEST_R',1.25);INSERT INTO calculation_rules VALUES('TEST_R','TEST_C','x');INSERT INTO coefficient_lineage VALUES('TEST_L','TEST_V','TEST_O');INSERT INTO source_observations VALUES('TEST_O','TEST_A');INSERT INTO source_artifacts VALUES('TEST_A','TEST_S');INSERT INTO data_sources VALUES('TEST_S');''');self.cx.commit();self.cx.close();self.h=v.sha(self.p)
 def tearDown(self):self.tmp.cleanup()
 def test_exact_chain_readonly(self):
  r,p=v.audit(self.p,self.h,'phase3');self.assertEqual(r['status'],'PHYSICAL_READONLY_PASS');self.assertEqual(r['complete_value_rule_observation_source_count'],1);self.assertEqual(p['examples'][0]['value_id'],'TEST_V');self.assertEqual(v.sha(self.p),self.h);self.assertFalse(any(v.sidecars(self.p).values()))
 def test_missing(self):self.assertEqual(v.audit(self.p.with_name('absent.sqlite'),self.h,'phase3')[0]['status'],'ACCESS_HOLD')
 def test_sha_mismatch(self):self.assertEqual(v.audit(self.p,'0'*64,'phase3')[0]['status'],'REVISION_HOLD')
 def test_sidecar_even_empty(self):
  pathlib.Path(str(self.p)+'-wal').touch();self.assertEqual(v.audit(self.p,self.h,'phase3')[0]['status'],'WAL_SHM_HOLD')
 def test_rule_same_coefficient_not_exact(self):
  with sqlite3.connect(self.p) as c:c.execute("UPDATE coefficient_values SET rule_id='NO_SUCH_RULE'")
  r,_=v.audit(self.p,v.sha(self.p),'phase3');self.assertEqual(r['complete_value_rule_observation_source_count'],0);self.assertEqual(r['exact_chain_status'],'HOLD_NO_VERIFIED_COMPLETE_CHAIN')
 def test_no_observation(self):
  with sqlite3.connect(self.p) as c:c.execute('DELETE FROM coefficient_lineage')
  r,_=v.audit(self.p,v.sha(self.p),'phase3');self.assertEqual(r['exact_value_rule_count'],1);self.assertEqual(r['complete_value_rule_observation_source_count'],0)
 def test_missing_field(self):
  with sqlite3.connect(self.p) as c:c.execute('ALTER TABLE coefficient_values DROP COLUMN rule_id')
  r,_=v.audit(self.p,v.sha(self.p),'phase3');self.assertEqual(r['missing_fields'],{'coefficient_values':['rule_id']});self.assertEqual(r['exact_chain_status'],'HOLD_NO_VERIFIED_COMPLETE_CHAIN')
 def test_snapshot_absent(self):
  root=self.p.parent; (root/'kc_adapter').mkdir();(root/'kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json').write_text('{"physical_sqlite":"HOLD"}');r=v.snapshot_check(root,{'status':'ACCESS_HOLD'},{});self.assertEqual(r['status'],'HOLD');self.assertFalse(r['snapshot_exists'])
 def test_snapshot_unverified(self):
  root=self.p.parent; (root/'kc_adapter').mkdir();p=root/'kc_adapter/verified_snapshot.json';p.write_text('{"verified_original_sha":false}');(root/'kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json').write_text(json.dumps({'physical_sqlite':'PASS_PHYSICAL_READONLY','snapshot_sha256':v.sha(p)}));r=v.snapshot_check(root,{'status':'PHYSICAL_READONLY_PASS','sha256_expected':self.h},{});self.assertEqual(r['status'],'HOLD')
if __name__=='__main__':unittest.main(verbosity=2)
