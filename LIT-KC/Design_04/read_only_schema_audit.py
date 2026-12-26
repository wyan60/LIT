#!/usr/bin/env python3
"""LIT KC Design_04: read-only SQLite schema audit (does NOT write input DB).
Usage: python read_only_schema_audit.py path/to/original.sqlite --out report.json
The supplied DB must be provided from a verified locator by the operator.
"""
import argparse, sqlite3, pathlib, hashlib, json, sys, datetime

def audit(path):
    p=pathlib.Path(path).resolve(strict=True)
    sha=hashlib.sha256(p.read_bytes()).hexdigest()
    dburi=p.as_uri()+"?mode=ro&immutable=1"
    connection=sqlite3.connect(dburi,uri=True)
    try:
        connection.execute('PRAGMA query_only=ON')
        integrity=connection.execute('PRAGMA quick_check').fetchone()[0]
        fk=connection.execute('PRAGMA foreign_key_check').fetchall()
        tables={}
        for (name,sql) in connection.execute("SELECT name,sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"):
            safe='"'+name.replace('"','""')+'"'
            tables[name]={"row_count":connection.execute('SELECT COUNT(*) FROM '+safe).fetchone()[0],
             "columns":[dict(zip(['cid','name','type','notnull','default','pk'],row)) for row in connection.execute('PRAGMA table_info('+safe+')')],
             "foreign_keys":[dict(zip(['id','seq','table','from','to','on_update','on_delete','match'],row)) for row in connection.execute('PRAGMA foreign_key_list('+safe+')')],
             "create_sql":sql}
        return {"source":str(p),"size":p.stat().st_size,"sha256":sha,"mode":"SQLite read-only immutable + query_only","quick_check":integrity,"foreign_key_errors":len(fk),"tables":tables,
         "recorded_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"classification":"physical input inspected; no scientific approval implied"}
    finally: connection.close()

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('sqlite');ap.add_argument('--out',required=True);args=ap.parse_args()
    a=audit(args.sqlite)
    pathlib.Path(args.out).write_text(json.dumps(a,indent=2,ensure_ascii=False),encoding='utf-8')
    print(json.dumps({'sha256':a['sha256'],'quick_check':a['quick_check'],'foreign_key_errors':a['foreign_key_errors'],'table_count':len(a['tables'])},ensure_ascii=False))
    if a['quick_check']!='ok' or a['foreign_key_errors']: sys.exit(2)