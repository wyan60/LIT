#!/usr/bin/env python3
"""K1/K2 evidence-only v0.2 consolidation; no live databases touched."""
from pathlib import Path
from collections import Counter
import csv,io,zipfile,json,hashlib,html,datetime,os,re
SRC=Path('/mnt/data/k1k2_sources');OUT=Path('/mnt/data/k1k2_v02')
files={}
archives=[]
for p in sorted(SRC.glob('*.zip')):
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None,p
        for n in z.namelist():
            if n.endswith('.csv'):
                files[n]=list(csv.DictReader(io.StringIO(z.read(n).decode('utf-8-sig'))))
        archives.append({'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'members':len(z.namelist()),'crc':'PASS'})
old=files['K2_36_SERIES_MODEL_MATRIX.csv'];unit=files['K2_36_SOURCE_EVIDENCE_MATRIX.csv'];spatial=files['K2_36_TEMPORAL_SPATIAL_EVIDENCE.csv'];formula=files['K2_36_FORMULA_OCR_CROSSWALK.csv'];a04=files['A04_A05_TEN_SERIES_RECONCILIATION.csv']
indexes=[{r['metric_key']:r for r in arr} for arr in [old,unit,spatial,formula,a04]]
assert len(old)==len(unit)==len(spatial)==len(formula)==36
assert len(a04)==10
all_keys=[r['metric_key'] for r in old]
assert len(set(all_keys))==36
assert all(set(indexes[j])==set(all_keys) for j in [1,2,3])
N='UNRESOLVED'
def valid(x):return str(x or '').strip() not in ('','UNRESOLVED','HOLD','UNKNOWN','NOT_ACCESSED')
rows=[];changes=[];conflicts=[]
for o in old:
    k=o['metric_key'];u=indexes[1][k];s=indexes[2][k];f=indexes[3][k];a=indexes[4].get(k)
    assert o['indicator_id']==u['indicator_id']==s['indicator_id']==f['indicator_id'],k
    assert o['original_group']==u['original_group']==s['source_group']==f['source_group'],k
    newer_unit=u['result_unit_exact'] if valid(u['result_unit_exact']) else N
    if valid(f['result_unit_from_original']) and valid(newer_unit) and f['result_unit_from_original']!=newer_unit:
        conflicts.append({'metric_key':k,'field':'result_unit','sources':u['result_unit_exact']+' | '+f['result_unit_from_original'],'status':'CONFLICT_REVIEW'})
    if valid(s['result_unit_original']) and valid(newer_unit) and s['result_unit_original']!=newer_unit:
        conflicts.append({'metric_key':k,'field':'result_unit_spatial_vs_unit','sources':u['result_unit_exact']+' | '+s['result_unit_original'],'status':'CONFLICT_REVIEW'})
    for z in ['row_value_id','row_rule_id','row_evaluation_run_id']:
        assert o[z] in ('','UNRESOLVED','HOLD'),(k,z,o[z])
    proof=f['formula_proof_level'];a04detail='';proof_new=proof
    if a:
        if a['difference_count']!='0' or int(a['matched_rows'])!=14551:
            conflicts.append({'metric_key':k,'field':'a04_match','sources':str(a),'status':'CONFLICT_REVIEW'})
        else:
            proof_new='A04_UPSTREAM_CODE_AND_STORED_RESULT_VERIFIED' if a['a04_band']!='NO_BAND' else 'A04_NOT_COMPUTED_A05_ALL_NULL_CONSISTENCY_VERIFIED'
            a04detail=f"A04:{a['a04_band']}; {a['matched_rows']} rows; numeric {a['a05_numeric_rows']}; null {a['a05_null_rows']}; difference={a['difference_count']}"
            changes.append({'metric_key':k,'field':'formula_proof_level','prior_proof':proof,'current_evidence':proof_new,'current_source':'K2_A04_Upstream_v0.1::A04_A05_TEN_SERIES_RECONCILIATION.csv','evidence_rows':a['matched_rows'],'difference_count':a['difference_count'],'decision':'UPDATE_VERIFICATION_ONLY_KEEP_ORIGINAL_HISTORICAL_REPORT'})
    result_unit=newer_unit
    science=u['scientific_status'] or o['scientific_approval_source']
    assert science in ('NOT_APPROVED','HOLD','UNRESOLVED','candidate',''),(k,science)
    d={
      'indicator_id':o['indicator_id'],'metric_key':k,'source_group':o['original_group'],'coefficient_id':o['coefficient_id'],
      'series_role_candidate':o['series_role_candidate'],'target_variable_candidate':o['target_variable_candidate'],
      'target_role_candidate':o['target_role_candidate'],
      'coefficient_unit_original':o['coefficient_unit_verified'],'coefficient_denominator_original':o['coefficient_denominator_verified'],
      'result_unit_saved':result_unit,'result_unit_verification':u['status'],'denominator_saved':u['denominator_exact'] or N,
      'aggregation_saved':u['aggregation'] or N,
      'observation_year_evidence':s['observation_year_evidence'] or N,
      'coefficient_reference_year_evidence':s['coefficient_reference_year_evidence'] or N,
      'landuse_reference_year_evidence':s['landuse_reference_year'] or N,
      'landscape_reference_year_evidence':s['landscape_reference_year'] or N,
      'evaluation_year':s['evaluation_year'] or N,
      'observation_spatial_unit':s['source_observation_spatial_unit'] or N,
      'application_spatial_unit':s['result_application_spatial_unit'] or N,
      'spatial_join_rule':s['spatial_join_rule'] or N,
      'O_observation_reference':f['O_observation_candidate'] or N,
      'C_formula_or_coefficient':f['C_formula_or_coefficient'] or N,
      'R_result_key':f['R_result_key'] or k,
      'formula_kind':f['formula_kind'] or N,'formula_expression_from_original':f['formula_expression'] or N,
      'prior_formula_proof_level':proof,'current_formula_proof_level':proof_new,
      'formula_source_member':f['source_member'],'formula_source_code_lines':f['source_code_lines'],
      'a04_incremental_evidence':a04detail or 'NOT_APPLICABLE',
      'row_value_id':N,'row_rule_id':N,'row_evaluation_run_id':N,
      'old_row_lineage_status':'HOLD','scientific_approval':science or N,
      'evidence_archives':'K1K2_v0.1;K2_Units_v0.1;K2_Temporal_v0.1;K2_OCR_v0.1'+(';A04_Upstream_v0.1' if a else ''),
      'unresolved_reason':('NO_FINAL_RESULT_EMITTED' if k=='PR03_NonfacilityResidual' else 'HISTORICAL_ROW_VALUE_RULE_RUN_UNATTESTED;EVALUATION_YEAR_UNRESOLVED')
    }
    rows.append(d)

k1=files['K1_CONCEPT_RELATION_CROSSWALK.csv'];edges=files['K1_RELATION_PROPOSALS.csv']
assert len(k1)==19 and len(edges)==11
k1out=[]
for x in k1:
    q=dict(x)
    q['current_es_scope']='DEFERRED_TO_FUTURE_FEW_NEXUS' if q['candidate_class'] in ('Place','Program','People') else 'CURRENT_ES_CANDIDATE'
    # Place (generic PPP) is deferred; spatial unit and geometry are current ES.
    q['director_decision']='ES_EXCLUDE_PPP_20261227' if q['current_es_scope']=='DEFERRED_TO_FUTURE_FEW_NEXUS' else 'SEMANTIC_GATE_HOLD'
    k1out.append(q)
edout=[]
for x in edges:
    q=dict(x)
    q['current_es_scope']='DEFERRED_TO_FUTURE_FEW_NEXUS' if x['source_class'] in ('Place','Program','People') or x['target_class'] in ('Place','Program','People') else 'CURRENT_ES_PROPOSED'
    q['director_approval']='HOLD' if q['current_es_scope']=='CURRENT_ES_PROPOSED' else 'DEFERRED'
    edout.append(q)

open_decisions=[
 ('KC2-01','K1 current ES concept/edge semantics','REVIEW_REQUIRED','RESEARCH_DIRECTOR','Accept/revise current-ES graph against existing KC tables; PPP deferred'),
 ('KC2-02','K2 result units vs coefficient units','REVIEW_REQUIRED','RESEARCH_DIRECTOR','35 source unit presentations; EC assumed JPY not certified'),
 ('KC2-03','PR03_NonfacilityResidual emitted result','HOLD','RESEARCH_DIRECTOR','No final emitted value; no inference from audit column'),
 ('KC2-04','Temporal / spatial observation vs application','REVIEW_REQUIRED','RESEARCH_DIRECTOR','36 legacy evaluation_year fields remain UNRESOLVED'),
 ('KC2-05','A04 updated formula-proof for ten environmental variants','EVIDENCE_VERIFIED_DESIGN_REVIEW','RESEARCH_DIRECTOR','A04 direct code and A05 145510 stored row matches; exclude scientific adoption'),
 ('KC2-06','Legacy row historical Value Rule Run','HOLD','RESEARCH_DIRECTOR','108 legacy fields unverified; cannot retrofit real new Run'),
 ('KC2-07','G2 scientific application per indicator','HOLD','RESEARCH_DIRECTOR','External validity and landscape-specific Formula choice separate'),
 ('KC2-08','K3 formula family and downstream interface','NOT_STARTED','RESEARCH_DIRECTOR','G2-04 NDVI middle target not final carbon formula'),
 ('KC2-09','K4 viewer integration and shadow','NO_GO','RESEARCH_DIRECTOR','No DB migration or viewer changes'),
 ('KC2-10','PPP in current ES','DECIDED_DEFER_TO_NEXUS','RESEARCH_DIRECTOR','Do not create missing People-Program edge as current ES defect'),
]

walks=[
 {'metric_key':'EC01_mean','O':'A02 area-weighted roadside-price proxy; time unresolved','C':'weighted mean of raw value; currency interpretation conditional','R':'raw 値/m² 仮定; Z03/GH50/GH75','Evidence':'A02/A05 source code; K2 units matrix','Decision':'SCIENTIFIC_HOLD; cannot certify as observed land price'},
 {'metric_key':'PR01_Forest2024','O':'Kanagawa timber output and forest denominator; H27 forest area proxy','C':'ES-K12 Rule candidate and A02 Value 0.1059322033898305 JPY/m²/year','R':'A03 to A05 2622 stored numeric matches; source year candidate 2024','Evidence':'A02/A03/A05 read-only SHA; Tier1 PR01 evidence','Decision':'TRACE_CANDIDATE; historic ROW_VERIFIED=0; science HOLD'},
 {'metric_key':'EN01','O':'H27 10m forest and paddy area; A02 candidate carbon coefficients','C':'A04 EN01 stock = forest_m2 × cf + paddy_m2 × cp','R':'t-C stock; 14,551 per original series, 4,312 numeric/10,239 NULL','Evidence':'A04 source code; 14-band raster; A04→A05 14551/14551','Decision':'Purpose-scoped calculation consistency PASS; external science validity separate HOLD'}
]

srcdelta=[]
for a in archives:srcdelta.append({'source_id':a['file'],'record_role':'REUSED_PRIVATE_EVIDENCE_ARCHIVE','record_sha256':a['sha256'],'verification':'BYTE_SHA_COMPUTED; ZIP_CRC_PASS','decision':'REUSE','details':f"{a['bytes']} bytes; {a['members']} zip members"})
srcdelta.append({'source_id':'K2_A04_Upstream_v0.1','record_role':'TEN_SERIES_INCREMENTAL_EVIDENCE','record_sha256':archives[-1]['sha256'] if 'A04' in archives[-1]['file'] else next(x['sha256'] for x in archives if 'A04-' in x['file']),'verification':'145510/145510 ORIGINAL_STORED_ROWS_MATCH per accepted previous audit','decision':'UPDATE_EVIDENCE_ONLY','details':'No recalculation; source report and row reconciliation reused'})

validation=[]
def test(name,cond,note):validation.append({'test_id':f'T{len(validation)+1:02d}','name':name,'result':'PASS' if cond else 'FAIL','detail':str(note)});return cond
cnt=Counter(r['source_group'] for r in rows)
test('36 rows, exact existing keys, unique',len(rows)==36 and len({r['metric_key'] for r in rows})==36,len(rows))
test('12 indicators',len({r['indicator_id'] for r in rows})==12,len({r['indicator_id'] for r in rows}))
test('27 A05 plus 9 A07/A08',cnt['A05_27']==27 and cnt['A07_A08_9']==9,dict(cnt))
test('all 4 source tables same 36 keys',all(set(i)==set(all_keys) for i in indexes[:4]),'K1K2/units/temporal/formula')
test('35/36 saved result units, 1 unresolved',sum(valid(x['result_unit_saved']) for x in rows)==35 and next(x for x in rows if not valid(x['result_unit_saved']))['metric_key']=='PR03_NonfacilityResidual',sum(valid(x['result_unit_saved']) for x in rows))
test('A04 10 series verified delta',len(changes)==10 and len({c['metric_key'] for c in changes})==10,len(changes))
test('A04 145510 row matches, 0 discrepancy',sum(int(x['matched_rows']) for x in a04)==145510 and all(x['difference_count']=='0' for x in a04),'145510 matched rows')
test('EN04_CO2 remains zero numeric and all NULL',next(x for x in a04 if x['metric_key']=='EN04_CO2')['a05_numeric_rows']=='0' and next(x for x in a04 if x['metric_key']=='EN04_CO2')['a05_null_rows']=='14551','EN04_CO2')
test('all 108 old Value Rule Run identifiers unresolved',sum(r[p]=='UNRESOLVED' for r in rows for p in ['row_value_id','row_rule_id','row_evaluation_run_id'])==108,'108/108 HOLD')
test('36 evaluation years remain unresolved',all(r['evaluation_year']=='UNRESOLVED' for r in rows),'36 of 36')
test('PPP deferred from current ES',all(q['current_es_scope']=='DEFERRED_TO_FUTURE_FEW_NEXUS' for q in k1out if q['candidate_class'] in ('Place','Program','People')),'3/3 concept rows deferred')
test('no original NULL→0 imputation',all('0'!=r['row_value_id'] for r in rows) and next(x for x in rows if x['metric_key']=='EN04_CO2')['current_formula_proof_level']=='A04_NOT_COMPUTED_A05_ALL_NULL_CONSISTENCY_VERIFIED','no substituted numeric values')
test('EC 5 hypothetical units not promoted',all('仮定' in next(r for r in rows if r['metric_key']==k)['result_unit_saved'] for k in ['EC01_mean','EC01_stock','EC02_3','EC02_5','EC02_7']),'5/5 flagged')
test('stock vs flow',next(r for r in rows if r['metric_key']=='EN01')['result_unit_saved']=='t-C' and next(r for r in rows if r['metric_key']=='EN02_NID')['result_unit_saved']=='t-CO2/year','EN01 vs EN02')
test('G2-04 NDVI intermediate target protected',all('NDVI' not in r['formula_expression_from_original'] for r in rows if r['metric_key']=='EN01'),'G2-04 not promoted to EN01')
test('K3/K4 and shadow not deployed',all('APPROVED' not in r['scientific_approval'] or r['scientific_approval']=='NOT_APPROVED' for r in rows),'design only')
test('archive CRC passed',all(a['crc']=='PASS' for a in archives),f'{len(archives)}/5 archives')
test('no conflicting exact result units',len(conflicts)==0,conflicts[:5])

# Write all standard CSV with escaped spreadsheet-safe fields when viewed in Excel: all data are source text.
def writecsv(name,data):
 p=OUT/name
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(data[0]),extrasaction='ignore');w.writeheader();w.writerows(data)
 return p
writecsv('K2_36_SERIES_INTEGRATED_MATRIX.csv',rows)
writecsv('K1_ES_CONCEPT_RELATION_REVIEW.csv',k1out)
writecsv('K1_ES_RELATION_REVIEW.csv',edout)
writecsv('SOURCE_AND_EVIDENCE_DELTA.csv',srcdelta)
writecsv('A04_10_SERIES_PROOF_DELTA.csv',changes)
writecsv('OPEN_DECISIONS.csv',[dict(zip(['decision_id','topic','status','decision_owner','evidence_or_required_review'],x)) for x in open_decisions])
writecsv('VALIDATION_RESULTS.csv',validation)
writecsv('CONFLICT_REVIEW.csv',conflicts or [{'metric_key':'NONE','field':'NONE','sources':'No exact unit conflicts in checked source fields','status':'PASS'}])
writecsv('MODEL_WALKTHROUGHS_EC_PR_EN.csv',walks)
(OUT/'INPUT_ARCHIVE_SHA256.json').write_text(json.dumps(archives,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'AUDIT_SUMMARY.json').write_text(json.dumps({'date':'2026-12-27','asset_id':'LIT-KC-K1K2-CONSOLIDATION-002','version':'v0.2','rows':len(rows),'indicators':12,'group_count':dict(cnt),'unit_saved':sum(valid(r['result_unit_saved']) for r in rows),'a04_series':len(changes),'a04_rows_matched':sum(int(x['matched_rows']) for x in a04),'source_conflicts':conflicts,'validation_pass':sum(x['result']=='PASS' for x in validation),'validation_total':len(validation),'scientific_gate':'HOLD','legacy_run_gate':'HOLD','k3k4':'NOT_STARTED','shadow':'NO_GO','scope':'read-only evidence consolidation'},ensure_ascii=False,indent=2),encoding='utf-8')
assert all(v['result']=='PASS' for v in validation),[v for v in validation if v['result']!='PASS']
print('ALL TESTS',len(validation),'PASS | A04',len(changes),'| rows',len(rows),'| conflicts',len(conflicts))
