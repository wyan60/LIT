#!/usr/bin/env python3
"""C9: check official cold SQLite in place, emit local readonly snapshot; no DB writes."""
import argparse,hashlib,json,pathlib,subprocess,sys,datetime,os
P3=pathlib.Path.home()/"LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite"
P2=pathlib.Path.home()/"LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite"
EXPECTED_P3='a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85'
EXPECTED_P2='6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for c in iter(lambda:f.read(1024*1024),b''):h.update(c)
 return h.hexdigest()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--viewer-root',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parent.parent)
 ap.add_argument('--phase3-db',type=pathlib.Path,default=P3);ap.add_argument('--phase2-db',type=pathlib.Path,default=P2)
 args=ap.parse_args();root=args.viewer_root.resolve();dst=root/'kc_adapter/verified_snapshot.json';report=root/'kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json'
 # Snapshot from earlier launch may be stale; quarantine only the generated derived copy.
 if dst.exists():
  archive=pathlib.Path.home()/'.local/share/LIT/C9_snapshots_HOLD';archive.mkdir(parents=True,exist_ok=True,mode=0o700)
  old=archive/('previous_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d_%H%M%S_%f')+'.json');dst.replace(old)
 receipt={'phase':'C9_LOCAL_READONLY','created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'physical_sqlite':'HOLD','phase2':'NOT_ACCESSED','scientific_adoption':'HOLD','historical_A05_runs':'HOLD','snapshot_written':False}
 try:
  if not args.phase3_db.is_file():raise ValueError('PHASE3_DB_NOT_ACCESSIBLE')
  if sha(args.phase3_db)!=EXPECTED_P3:raise ValueError('PHASE3_SHA_MISMATCH')
  p2=None
  if args.phase2_db.is_file():
   if sha(args.phase2_db)==EXPECTED_P2:p2=args.phase2_db;receipt['phase2']='PHYSICAL_SHA_MATCH_SEMANTIC_LINK_HOLD'
   else:receipt['phase2']='SHA_MISMATCH_HOLD'
  from readonly_bridge import build
  result=build(args.phase3_db,p2)
  assert result['verified_original_sha'] and result['scientific_acceptance']=='NOT_ATTESTED'
  tmp=dst.with_suffix('.json.tmp');tmp.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');tmp.replace(dst)
  receipt.update(physical_sqlite='PASS_PHYSICAL_READONLY',snapshot_written=True,phase3_sha256=EXPECTED_P3,counts=result['counts'],snapshot_sha256=sha(dst))
 except Exception as e:receipt['reason']=str(e);print('C9: 原本接続保留:',str(e),file=sys.stderr)
 report.write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf-8')
 print('C9 SQLite:',receipt['physical_sqlite'], '| 公開台帳は常に利用可能',flush=True)
 return 0 # viewer must remain operable even without Mac original
if __name__=='__main__':sys.exit(main())
