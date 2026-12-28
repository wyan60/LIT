"""C9 no-original, synthetic SQLite, and UI tests. Never labels synthetic physical PASS."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import importlib.util,sys,tempfile,sqlite3,hashlib,json,subprocess,re
root=Path(__file__).parent; view=root/'viewer'; bridge=view/'kc_adapter/readonly_bridge.py'
spec=importlib.util.spec_from_file_location('bridge',bridge);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
results={}
# synthetic fixture has fully linked source-> observation -> lineage -> value, plus rule/applicability
with tempfile.TemporaryDirectory() as td:
 p=Path(td)/'p3.sqlite'; con=sqlite3.connect(p);con.executescript('''
 PRAGMA foreign_keys=ON;
 CREATE TABLE evaluation_items(item_id TEXT PRIMARY KEY,axis TEXT,name_ja TEXT);
 CREATE TABLE coefficient_definitions(coefficient_id TEXT PRIMARY KEY,item_id TEXT REFERENCES evaluation_items(item_id),name_ja TEXT,unit TEXT,status TEXT);
 CREATE TABLE coefficient_values(value_id TEXT PRIMARY KEY,coefficient_id TEXT REFERENCES coefficient_definitions(coefficient_id),rule_id TEXT,value REAL,status TEXT);
 CREATE TABLE calculation_rules(rule_id TEXT PRIMARY KEY,coefficient_id TEXT REFERENCES coefficient_definitions(coefficient_id),formula TEXT,status TEXT);
 CREATE TABLE applicability_rules(applicability_id TEXT PRIMARY KEY,coefficient_id TEXT REFERENCES coefficient_definitions(coefficient_id),class_code TEXT);
 CREATE TABLE coefficient_lineage(lineage_id TEXT PRIMARY KEY,value_id TEXT REFERENCES coefficient_values(value_id),observation_id TEXT,input_role TEXT);
 CREATE TABLE source_observations(observation_id TEXT PRIMARY KEY,artifact_id TEXT,value REAL);
 CREATE TABLE source_artifacts(artifact_id TEXT PRIMARY KEY,source_id TEXT,source_url TEXT);
 CREATE TABLE data_sources(source_id TEXT PRIMARY KEY,title TEXT);
 INSERT INTO evaluation_items VALUES('PR-02','PR','水田');
 INSERT INTO coefficient_definitions VALUES('C1','PR-02','水田の面積原単位','JPY/m2/year','candidate');
 INSERT INTO calculation_rules VALUES('R1','C1','production/area','candidate');
 INSERT INTO coefficient_values VALUES('V1','C1','R1',90.2,'candidate');
 INSERT INTO applicability_rules VALUES('A1','C1','paddy');
 INSERT INTO data_sources VALUES('S1','統計');
 INSERT INTO source_artifacts VALUES('F1','S1','https://example.org');
 INSERT INTO source_observations VALUES('O1','F1',90.2);
 INSERT INTO coefficient_lineage VALUES('L1','V1','O1','numerator');
 ''');con.commit();con.close()
 digest=m.sha256(p);try_failed=False
 try:m.build(p)
 except ValueError:try_failed=True
 assert try_failed;results['unknown_SHA_rejected']=True
 data=m.build(p,unsafe=True)
 assert data['counts']['values']==1 and len(data['edges'])>=7
 assert all(x['evidence_status']=='TEST_ONLY' for x in data['edges'])
 assert data['scientific_acceptance']=='NOT_ATTESTED' and data['historical_a05_run_binding']=='HOLD'
 assert m.sha256(p)==digest;results['synthetic_chain_and_original_sha_unchanged']=True
 # Live start without an original must fail CLOSED, not to test-mode snapshot
 tmpview=Path(td)/'view';(tmpview/'kc_adapter').mkdir(parents=True)
 import shutil
 shutil.copy2(bridge,tmpview/'kc_adapter/readonly_bridge.py')
 shutil.copy2(view/'kc_adapter/c9_connect.py',tmpview/'kc_adapter/c9_connect.py')
 cmd=[sys.executable,str(tmpview/'kc_adapter/c9_connect.py'),'--viewer-root',str(tmpview),'--phase3-db',str(p)]
 r=subprocess.run(cmd,capture_output=True,text=True);receipt=json.loads((tmpview/'kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json').read_text())
 assert r.returncode==0 and receipt['physical_sqlite']=='HOLD' and not (tmpview/'kc_adapter/verified_snapshot.json').exists()
 results['cold_unrecognized_DB_fail_closed']=True
 # WAL sidecar, FK failures and exact link ensure original checks are retained
 Path(str(p)+'-wal').write_bytes(b'live');
 try:m.build(p,unsafe=True);raise AssertionError('WAL passed')
 except ValueError:pass
 Path(str(p)+'-wal').unlink();results['active_WAL_rejected']=True
 # Browser tests: use synthetic authorized renderer fixture, DO NOT ship this file as real physical snapshot.
 # We test UI separately by interposing a synthetic response (and mark it as such in results).
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
  for mode in ['coefficient','knowledge']:
   page=browser.new_page(viewport={'width':1300,'height':850});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   html=(view/(mode+'_explorer/index.html')).read_text()
   html=re.sub(r'<script[^>]*src="\.\./kc_adapter/[^>]+></script>','',html)
   page.set_content(html,wait_until='domcontentloaded')
   cat=json.loads((view/'kc_adapter/public_catalog_v1.json').read_text())
   cat_response=lambda url: data if 'verified_snapshot' in url else cat
   # embed full client-side initializers with synthetic mocked fetch
   # status without physical join: reject test-only bridge JSON
   page.evaluate('([d,c])=>{window.fetch=(u)=>Promise.resolve({ok:true,json:()=>Promise.resolve(String(u).includes("verified_snapshot")?d:c)})}',[data,cat])
   for f in ['adapter_ui.js','dynamic_graph.js','content_ui.js','c9_deep_view.js']:
    page.add_script_tag(content=(view/'kc_adapter'/f).read_text())
   page.wait_for_timeout(250)
   status=page.locator('#c9-status').inner_text()
   assert '未接続' in status or 'HOLD' in status or '未検証' in status,status
   assert not errors,errors
   results[mode+'_test_only_rejected']=True
   # simulate MAC-physical validated data for interface functional test only
   fake=dict(data,schema_version='LIT-C7-READONLY-1',phase3_sha256=m.EXPECTED_P3,verified_original_sha=True)
   fake['nodes']=[dict(n,evidence_status='DB_ROW_VERIFIED') for n in data['nodes']]
   fake['edges']=[dict(e,evidence_status='DB_JOIN_VERIFIED') for e in data['edges']]
   # Test a standalone C9 script in same page after removing existing panel
   page.evaluate("document.querySelector('#c9-deep')?.remove()")
   page.evaluate('([d,c])=>{window.fetch=(u)=>Promise.resolve({ok:true,json:()=>Promise.resolve(String(u).includes("verified_snapshot")?d:c)})}',[fake,cat])
   page.add_script_tag(content=(view/'kc_adapter/c9_deep_view.js').read_text())
   page.wait_for_timeout(250)
   if mode=='coefficient':
    page.locator('#c8-content select').first.select_option('PR-02')
   else:
    page.locator('#c8-content select').first.select_option('PR02_Paddy2024')
   page.wait_for_timeout(250)
   status=page.locator('#c9-status').inner_text();assert 'PR-02' in status,status
   assert page.locator('#c9-content select').count()==1
   page.locator('#c9-content select').select_option('coefficient_values')
   assert page.locator('#c9-content tr').count()>=2
   page.locator('#c9-content button').first.click()
   assert '90.2' in page.locator('#c9-content pre').inner_text()
   assert not errors,errors
   results[mode+'_simulated_verified_ui']=True
   if mode=='knowledge':page.locator('#c9-deep').screenshot(path=str(root/'c9_knowledge_simulated.png'))
   page.close()
  browser.close()
results['science_and_A05_HOLD']=True
(root/'test_results.json').write_text(json.dumps({'scope':'SYNTHETIC/CHROMIUM; MAC ORIGINAL NOT TESTED','checks':results,'pass':all(results.values())},ensure_ascii=False,indent=2))
print(json.dumps(results,ensure_ascii=False,indent=2))
