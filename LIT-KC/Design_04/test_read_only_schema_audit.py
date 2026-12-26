#!/usr/bin/env python3
import os,tempfile,sqlite3,hashlib,json
from pathlib import Path
from read_only_schema_audit import audit
results={}
with tempfile.TemporaryDirectory() as td:
 p=Path(td)/'synthetic.sqlite'
 con=sqlite3.connect(p)
 con.executescript('PRAGMA foreign_keys=ON; CREATE TABLE source_document(id TEXT PRIMARY KEY); CREATE TABLE class_dictionary(id INTEGER PRIMARY KEY,source_id TEXT REFERENCES source_document(id)); INSERT INTO source_document VALUES ("S1"); INSERT INTO class_dictionary VALUES (1,"S1");')
 con.commit();con.close()
 before=hashlib.sha256(p.read_bytes()).hexdigest(); a=audit(p);after=hashlib.sha256(p.read_bytes()).hexdigest()
 results['read_only_preserves_bytes']=before==after==a['sha256']
 results['quick_check_ok']=a['quick_check']=='ok'
 results['foreign_key_check_zero']=a['foreign_key_errors']==0
 results['table_count_two']=len(a['tables'])==2
 results['foreign_key_discovered']=a['tables']['class_dictionary']['foreign_keys'][0]['table']=='source_document'
 results['row_count_correct']=a['tables']['class_dictionary']['row_count']==1
 results['nonexisting_path_fails_closed']=False
 try:audit(Path(td)/'missing.sqlite')
 except FileNotFoundError:results['nonexisting_path_fails_closed']=True
 print(json.dumps({'scope':'synthetic SQLite fixture only. Formal Mac originals not accessed.','tests':results,'all_pass':all(results.values())},ensure_ascii=False,indent=2))
 Path(__file__).with_name('SYNTHETIC_AUDIT_TEST.json').write_text(json.dumps({'scope':'synthetic SQLite fixture only. Formal Mac originals not accessed.','tests':results,'all_pass':all(results.values())},indent=2),encoding='utf-8')