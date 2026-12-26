import json,sqlite3,tempfile,hashlib,pathlib
from id_bridge import create,select,validate_snapshot_record,BridgeError
SHA='a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85'
results={}
with tempfile.TemporaryDirectory() as td:
 p=pathlib.Path(td)/'independent_bridge.sqlite';create(p)
 try:create(p);results['no_overwrite']=False
 except FileExistsError:results['no_overwrite']=True
 with sqlite3.connect(p) as con:
  con.execute('PRAGMA foreign_keys=ON')
  results['only_three_new_tables']= len(con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall())==3
  con.execute("INSERT INTO origin_snapshot VALUES('ES-20261221','LIT-ES',?,'ES-K15-rc1','DOCUMENTED')",(SHA,))
  con.execute("INSERT INTO id_bridge VALUES('b1','ES-20261221','coefficient_values','VAL-example','LIT-KC','value/example','IDENTIFIES','review:source','DOCUMENTED')")
  results['documented_origin_is_hold']=select(con,origin_id='ES-20261221',source_table='coefficient_values',source_key='VAL-example',target_namespace='LIT-KC')['state']=='HOLD'
  con.execute("UPDATE origin_snapshot SET verification_state='BYTES_VERIFIED' WHERE origin_id='ES-20261221'")
  results['documented_bridge_is_hold']=select(con,origin_id='ES-20261221',source_table='coefficient_values',source_key='VAL-example',target_namespace='LIT-KC')['reason']=='bridge_not_live_verified'
  con.execute("UPDATE id_bridge SET verification_state='LIVE_VERIFIED' WHERE bridge_id='b1'")
  results['verified_unique_resolves']=select(con,origin_id='ES-20261221',source_table='coefficient_values',source_key='VAL-example',target_namespace='LIT-KC')['state']=='RESOLVED'
  con.execute("INSERT INTO id_bridge VALUES('b2','ES-20261221','coefficient_values','VAL-example','LIT-KC','value/other','IDENTIFIES','review:source','LIVE_VERIFIED')")
  results['ambiguous_mapping_is_hold']=select(con,origin_id='ES-20261221',source_table='coefficient_values',source_key='VAL-example',target_namespace='LIT-KC')['reason']=='ambiguous_mapping'
  results['missing_key_is_hold']=select(con,origin_id='ES-20261221',source_table='coefficient_values',source_key='MISSING',target_namespace='LIT-KC')['state']=='HOLD'
  try:con.execute("INSERT INTO id_bridge VALUES('bad','MISSING','coefficients','A','LIT-KC','B','IDENTIFIES','evidence','DOCUMENTED')");results['orphan_fk_rejected']=False
  except sqlite3.IntegrityError:results['orphan_fk_rejected']=True
  try:con.execute("INSERT INTO origin_snapshot VALUES('bad','LIT-ES',?,'v','BYTES_VERIFIED')",(SHA,));results['duplicated_origin_hash_rejected']=False
  except sqlite3.IntegrityError:results['duplicated_origin_hash_rejected']=True
  results['integrity_check_ok']=con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
  try:validate_snapshot_record('not-a-hash');results['bad_sha_rejected']=False
  except BridgeError:results['bad_sha_rejected']=True
  con.commit()
 before=hashlib.sha256(p.read_bytes()).hexdigest()
 with sqlite3.connect('file:'+str(p)+'?mode=ro',uri=True) as con:
  con.execute('SELECT COUNT(*) FROM id_bridge').fetchone()
 results['readback_hash_unchanged']=before==hashlib.sha256(p.read_bytes()).hexdigest()
print(json.dumps(results,indent=2)); assert all(results.values())
pathlib.Path(__file__).with_name('SYNTHETIC_RESULTS.json').write_text(json.dumps({'scope':'synthetic_only','test_count':len(results),'all_pass':all(results.values()),'tests':results},indent=2))