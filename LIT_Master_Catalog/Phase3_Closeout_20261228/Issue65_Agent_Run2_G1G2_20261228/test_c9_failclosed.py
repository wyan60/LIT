#!/usr/bin/env python3
import pathlib,subprocess,tempfile,json,hashlib,sqlite3,shutil
SRC=pathlib.Path('/mnt/data/LIT_G4_RC3/viewer/kc_adapter')
checks=[]
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory(prefix='LIT65_C9_') as td:
 root=pathlib.Path(td); (root/'kc_adapter').mkdir();
 for f in ['readonly_bridge.py','c9_connect.py']:shutil.copy2(SRC/f,root/'kc_adapter'/f)
 source_sha={f:sha(SRC/f) for f in ['readonly_bridge.py','c9_connect.py']}
 db=root/'testing.sqlite'
 def test_case(case,p3):
  p=subprocess.run(['python3',str(root/'kc_adapter/c9_connect.py'),'--viewer-root',str(root),'--phase3-db',str(p3),'--phase2-db',str(root/'nonexistent2.sqlite')],capture_output=True,text=True)
  receipt=json.loads((root/'kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json').read_text())
  ok=(p.returncode==0 and receipt['physical_sqlite']=='HOLD' and not receipt['snapshot_written'] and not (root/'kc_adapter/verified_snapshot.json').exists())
  checks.append({'test':case,'pass':ok,'reason':receipt.get('reason'),'code':p.returncode})
 test_case('missing_official_db',root/'missing.sqlite')
 conn=sqlite3.connect(db);conn.execute('create table t(x integer)');conn.execute('insert into t values(2)');conn.commit();conn.close()
 original=sha(db);test_case('wrong_sha_rejected',db);checks.append({'test':'source_db_unchanged_wrong_sha','pass':sha(db)==original})
 for f,d in source_sha.items():checks.append({'test':'adapter_source_unchanged_'+f,'pass':sha(SRC/f)==d})
report={'checks':checks,'all_pass':all(x['pass'] for x in checks),'official_database_checked':False}
out=pathlib.Path('/mnt/data/LIT_I65_AGENT_RUN2/G1_FAIL_CLOSED_TEST_RESULTS.json');out.write_text(json.dumps(report,ensure_ascii=False,indent=2));print(out.read_text())
assert report['all_pass']
