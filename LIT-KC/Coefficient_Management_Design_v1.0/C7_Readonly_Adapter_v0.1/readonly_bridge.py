#!/usr/bin/env python3
"""LIT C7 Phase3 registry: evidence-only, read-only, no historical Run reconstruction.

python3 readonly_bridge.py --phase3-db <CLOSED_SQLITE> --out <viewer>/kc_adapter/verified_snapshot.json
    [--phase2-db <CLOSED_SQLITE>] [--allow-other-sha-for-test]

Only a fixed, checkpointed SQLite file with no WAL/SHM is accepted. A source
SHA must be explicitly recognized unless --allow-other-sha-for-test is used;
that override is forbidden for official release data.
"""
import argparse, sqlite3, json, hashlib, pathlib, datetime, os, sys

EXPECTED_P3 = 'a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85'
EXPECTED_P2 = '6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd'
TABLES = ('evaluation_items','coefficient_definitions','coefficient_values','calculation_rules',
          'applicability_rules','coefficient_lineage','source_observations','source_artifacts','data_sources')
ALLOWED_FIELDS = {
 'evaluation_items': ('item_id','axis','name_ja','quantity_type','output_unit','description'),
 'coefficient_definitions': ('coefficient_id','item_id','name_ja','unit','denominator','spatial_scope','description','status'),
 'coefficient_values': ('value_id','coefficient_id','rule_id','value','unit','reference_year','period_start','period_end','region_code','region_name','lower_bound','upper_bound','quality_grade','applicability','limitations','status'),
 'calculation_rules': ('rule_id','coefficient_id','rule_version','formula','status'),
 'applicability_rules': ('applicability_id','coefficient_id','classification_system','class_code','activity_basis','condition_json','priority','status'),
 'coefficient_lineage': ('lineage_id','value_id','observation_id','parent_value_id','input_role'),
 'source_observations': ('observation_id','artifact_id','variable_name','value','unit','reference_year','region_code','region_name','locator','status'),
 'source_artifacts': ('artifact_id','source_id','source_url','sha256','publication_date'),
 'data_sources': ('source_id','title','publisher','url','update_frequency'),
}
LINKS = [
 ('evaluation_items','item_id','coefficient_definitions','item_id','defines'),
 ('coefficient_definitions','coefficient_id','coefficient_values','coefficient_id','has_versioned_value'),
 ('coefficient_definitions','coefficient_id','calculation_rules','coefficient_id','has_rule'),
 ('coefficient_definitions','coefficient_id','applicability_rules','coefficient_id','has_applicability'),
 ('coefficient_values','value_id','coefficient_lineage','value_id','has_lineage'),
 ('coefficient_lineage','observation_id','source_observations','observation_id','supported_by_observation'),
 ('source_observations','artifact_id','source_artifacts','artifact_id','from_artifact'),
 ('source_artifacts','source_id','data_sources','source_id','published_by'),
]

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def safe_db(p,sha_expected,unsafe=False):
    p=pathlib.Path(p).resolve(strict=True)
    for suffix in ('-wal','-shm'):
        f=pathlib.Path(str(p)+suffix)
        if f.exists() and f.stat().st_size:
            raise ValueError('Active WAL/SHM not allowed; export a cold snapshot: '+str(f))
    before=sha256(p)
    if before!=sha_expected and not unsafe:
        raise ValueError('SHA mismatch: refusing unapproved DB revision: '+before)
    cx=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
    cx.row_factory=sqlite3.Row
    cx.execute('PRAGMA query_only=ON')
    if cx.execute('PRAGMA quick_check').fetchone()[0]!='ok' or cx.execute('PRAGMA foreign_key_check').fetchone():
        cx.close();raise ValueError('SQLite integrity failed')
    return cx,before,p

def extract(cx):
    tables={r[0] for r in cx.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    missing=set(TABLES)-tables
    if missing:raise ValueError('Missing mandatory tables: '+repr(sorted(missing)))
    results={}
    for table in TABLES:
        actual={r[1] for r in cx.execute('PRAGMA table_info("'+table+'")')}
        fields=[x for x in ALLOWED_FIELDS[table] if x in actual]
        if not fields:raise ValueError('No compatible columns: '+table)
        rows=[]
        for row in cx.execute('SELECT '+','.join('"'+x+'"' for x in fields)+' FROM "'+table+'"'):
            out={k:row[k] for k in fields}
            # Critical: database status is recorded, never elevated to science ADOPTED.
            out['scientific_acceptance']='NOT_ATTESTED_BY_THIS_ADAPTER'
            rows.append(out)
        results[table]=rows
    return results

def graph_from_tables(tables):
    nodes=[]; edges=[]; bytable={}
    primary={k:v[0] for k,v in {'evaluation_items':('item_id',),'coefficient_definitions':('coefficient_id',),
      'coefficient_values':('value_id',),'calculation_rules':('rule_id',),'applicability_rules':('applicability_id',),
      'coefficient_lineage':('lineage_id',),'source_observations':('observation_id',),'source_artifacts':('artifact_id',),
      'data_sources':('source_id',)}.items()}
    for table, rows in tables.items():
        pk=primary[table]; idx={}
        for record in rows:
            rid=record.get(pk)
            if rid is None:continue
            nodeid=table+':'+str(rid)
            nodes.append({'id':nodeid,'type':table,'key':str(rid),'attributes':record,'evidence_status':'DB_ROW_VERIFIED'})
            idx[str(rid)]=nodeid
        bytable[table]=idx
    # Join only on exact existing relation keys; preserve one-to-many edges.
    from collections import defaultdict
    for left,lf,right,rf,kind in LINKS:
        target=defaultdict(list)
        for record in tables[right]:
            key=record.get(rf); rid=record.get(primary[right])
            if key is not None and rid is not None:
                target[str(key)].append(bytable[right].get(str(rid)))
        for source in tables[left]:
            value=source.get(lf)
            if value is None:continue
            src=bytable[left].get(str(source.get(primary[left])))
            if src:
                for dst in target.get(str(value),[]):
                    if dst:edges.append({'from':src,'to':dst,'relation':kind,'evidence_status':'DB_JOIN_VERIFIED'})
    return nodes,edges

def build(p3,p2=None,unsafe=False):
    db,s3,path3=safe_db(p3,EXPECTED_P3,unsafe)
    try: tab=extract(db)
    finally: db.close()
    if sha256(path3)!=s3:raise ValueError('Phase3 input mutated during read')
    nodes,links=graph_from_tables(tab)
    if unsafe:
        for node in nodes:node['evidence_status']='TEST_ONLY'
        for edge in links:edge['evidence_status']='TEST_ONLY'
    p2_note={'status':'NOT_CONNECTED','explanation':'No Phase2 original supplied; no cross-DB binding asserted'}
    if p2:
        dbc,s2,path2=safe_db(p2,EXPECTED_P2,unsafe)
        try:
            k={r[0] for r in dbc.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            counts={name:dbc.execute('SELECT COUNT(*) FROM "'+name+'"').fetchone()[0] for name in ('indicator_dictionary','class_dictionary') if name in k}
        finally:dbc.close()
        if sha256(path2)!=s2:raise ValueError('Phase2 input mutated during read')
        p2_note={'status':'PHYSICAL_VERIFIED_SEMANTIC_LINK_HOLD','sha256':s2,'counts':counts,'cross_db_links_verified':0}
    return {'schema_version':'LIT-C7-READONLY-1','generated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'source_kind':'PHYSICAL_SQLITE_READONLY','phase3_sha256':s3,'phase3_bytes':path3.stat().st_size,
        'verified_original_sha':not unsafe,'phase2':p2_note,'scientific_acceptance':'NOT_ATTESTED',
        'historical_a05_run_binding':'HOLD','nodes':nodes,'edges':links,
        'counts':{'nodes':len(nodes),'edges':len(links),'coefficients':len(tab['coefficient_definitions']),
          'values':len(tab['coefficient_values']),'evaluation_items':len(tab['evaluation_items'])},
        'warnings':['Internal registry FK joins only; not historical A05 result-row links.',
          'Indicator-series bridge across imported catalog is not asserted.',
          'Value/Rule status does not imply scientific approval.']}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--phase3-db',required=True)
    ap.add_argument('--phase2-db')
    ap.add_argument('--out',required=True)
    ap.add_argument('--allow-other-sha-for-test',action='store_true')
    args=ap.parse_args()
    data=build(args.phase3_db,args.phase2_db,args.allow_other_sha_for_test)
    dst=pathlib.Path(args.out);dst.parent.mkdir(parents=True,exist_ok=True)
    temp=dst.with_suffix(dst.suffix+'.tmp')
    temp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');temp.replace(dst)
    print(json.dumps({'out':str(dst),'sha256':sha256(dst),'counts':data['counts'],
          'verified_original_sha':data['verified_original_sha']},ensure_ascii=False))
if __name__=='__main__':main()
