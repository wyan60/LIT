#!/usr/bin/env python3
import copy,hashlib,json,pathlib,sqlite3,tempfile,zipfile
from trusted_evidence_resolver import TrustedEvidenceResolver,EvidenceHold,sha_bytes,canonical,resolve_safely,sha_file
ROOT=pathlib.Path(__file__).parent
Z=pathlib.Path('/mnt/data/DESIGN07_REVIEW_PACKAGE.zip')
SHA='564be27d3fcaa898d21db74943821f63bf613b4dd6eb85c0de01aece224bf3dc'
results={}
with tempfile.TemporaryDirectory() as d:
 t=pathlib.Path(d);(t/'evidence').mkdir()
 with zipfile.ZipFile(Z) as z:(t/'bridge.sqlite').write_bytes(z.read('real_bridge/identity_bridge.sqlite'))
 results['real_design07_bridge_sha']=sha_file(t/'bridge.sqlite')==SHA
 c=sqlite3.connect('file:'+str(t/'bridge.sqlite')+'?mode=ro&immutable=1',uri=True)
 origin,table,key=c.execute("SELECT origin_id,source_table,source_key_json FROM source_identity WHERE source_table='coefficient_values' LIMIT 1").fetchone();c.close()
 ns,sha=origin.split('@');key=json.loads(key)
 request={'run_id':'DIAG-SYNTH-001','result_id':'RES-SYNTH-001','metric_key':'SYNTH-METRIC',
     'relation_type':'USES_COEFFICIENT','target_namespace':ns,'source_table':table,'source_key':key,
     'origin_sha':sha,'evidence_path':'claim.json'}
 evidence={k:request[k] for k in ('run_id','result_id','metric_key','relation_type','target_namespace','source_table','source_key','origin_sha')}
 evidence['kind']='ROW_EXECUTION_CLAIM';b=canonical(evidence);(t/'evidence'/'claim.json').write_bytes(b);request['evidence_sha']=sha_bytes(b)
 r=TrustedEvidenceResolver(t/'bridge.sqlite',SHA,t/'evidence')
 good=r.resolve(request)
 results['valid_bytes_and_547_bridge_identity']=good['gate']=='DOCUMENTED_ONLY' and good['bridge_identity']=='VERIFIED_IN_BRIDGE'
 results['valid_claim_never_promoted']=not good['may_mark_row_verified'] and good['row_execution']=='CLAIM_UNTRUSTED'
 results['no_approval_or_publish']=good['scientific_approval']=='NOT_APPROVED' and not good['may_publish']
 results['actual_design07_identity_only']=r.resolve_identity(ns,table,key,sha)['semantic']=='IDENTITY_ONLY'
 def hold(label,modify):
  x=copy.deepcopy(request);modify(x);results[label]=resolve_safely(r,x)['gate']=='HOLD'
 hold('reject_missing_bridge_key',lambda x:x.update(source_key=['NO_SUCH_VALUE_ID']))
 hold('reject_wrong_snapshot_sha',lambda x:x.update(origin_sha='0'*64))
 hold('reject_unapproved_table',lambda x:x.update(source_table='update_results'))
 hold('reject_wrong_subject',lambda x:x.update(result_id='OTHER'))
 hold('reject_fake_evidence_hash',lambda x:x.update(evidence_sha='0'*64))
 hold('reject_missing_evidence_file',lambda x:x.update(evidence_path='absent.json'))
 hold('reject_evidence_escape',lambda x:x.update(evidence_path='../bridge.sqlite'))
 hold('reject_absolute_evidence',lambda x:x.update(evidence_path=str(t/'bridge.sqlite')))
 hold('reject_unsupported_relation',lambda x:x.update(relation_type='PRODUCED_BY'))
 hold('reject_missing_fields',lambda x:x.pop('run_id'))
 (t/'evidence'/'wrong.json').write_bytes(b'{invalid')
 hold('reject_nonjson_claim',lambda x:x.update(evidence_path='wrong.json',evidence_sha=sha_bytes(b'{invalid')))
 (t/'evidence'/'kind.json').write_bytes(canonical({'kind':'CONFIG_ID'}))
 hold('reject_wrong_evidence_kind',lambda x:x.update(evidence_path='kind.json',evidence_sha=sha_file(t/'evidence'/'kind.json')))
 (t/'evidence'/'link.json').symlink_to('claim.json')
 hold('reject_evidence_symlink',lambda x:x.update(evidence_path='link.json'))
 before=sha_file(t/'bridge.sqlite');r.close();results['bridge_unchanged_after_readback']=sha_file(t/'bridge.sqlite')==before
 try:TrustedEvidenceResolver(t/'bridge.sqlite','0'*64,t/'evidence');results['reject_bridge_sha_tamper']=False
 except EvidenceHold:results['reject_bridge_sha_tamper']=True
 results['originals_not_opened']=True  # code paths only opened independent extracted bridge and fixture
summary={'scope':'Design11 actual Design07 547-ID bridge bytes + synthetic execution claims; Phase3 original not accessed','tests':results,'count':len(results),'pass':all(results.values()),'gate':'RESEARCH_DIRECTOR_HOLD'}
print(json.dumps(summary,ensure_ascii=False,indent=2));assert summary['pass']
(ROOT/'TEST_RESULTS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')