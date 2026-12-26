#!/usr/bin/env python3
import json
from pathlib import Path
from pre_mac_contract import *

checks={}
def reject(label,operation,why):
    try:operation();checks[label]=False
    except ContractError as e:checks[label]=(str(e)==why)

checks['acyclic_order']=topological_order({'input','coef','evaluation'}, [('input','coef'),('coef','evaluation')])==['input','coef','evaluation']
reject('reject_cycle',lambda:topological_order({'a','b'}, [('a','b'),('b','a')]),'CYCLIC_CALCULATION_GRAPH')
reject('reject_unknown_node',lambda:topological_order({'a'}, [('a','b')]),'UNKNOWN_DEPENDENCY_NODE')
reject('reject_documented_as_verified',lambda:check_bridge({'evidence_status':'DOCUMENTED','external_key':'EN-01','external_registry':'indicators'},{'indicators':{'EN-01'}}),'BRIDGE_NOT_LIVE_VERIFIED')
reject('reject_unknown_external_key',lambda:check_bridge({'evidence_status':'LIVE_VERIFIED','external_key':'EN-02','external_registry':'indicators'},{'indicators':{'EN-01'}}),'BRIDGE_EXTERNAL_KEY_MISSING')
checks['verified_bridge_pass']=check_bridge({'evidence_status':'LIVE_VERIFIED','external_key':'EN-01','external_registry':'indicators'},{'indicators':{'EN-01'}})
f=Formula('EN01_APPROVED','1','c',('ndvi',),'t-C/m2','m2','ADOPTED',(('EN-01','AE_FINE15_30'),))
checks['approved_unique_formula']=choose_formula([f],'EN-01','AE_FINE15_30','t-C/m2','m2')==f
reject('reject_ambiguous_formulas',lambda:choose_formula([f,f],'EN-01','AE_FINE15_30','t-C/m2','m2'),'NO_UNIQUE_APPROVED_FORMULA')
reject('reject_unit_mismatch',lambda:choose_formula([f],'EN-01','AE_FINE15_30','t-C/ha','m2'),'NO_UNIQUE_APPROVED_FORMULA')
reject('reject_denominator_mismatch',lambda:choose_formula([f],'EN-01','AE_FINE15_30','t-C/m2','ha'),'NO_UNIQUE_APPROVED_FORMULA')
checks['external_unverified_hold']=plan({'source_kind':'EXTERNAL','revision_verified':False,'change_class':'NUMERIC'},[],{'f'},[],{1})['status']=='HOLD'
checks['metadata_only_reuse']=plan({'source_kind':'EXTERNAL','revision_verified':True,'change_class':'METADATA_ONLY'},[],{'f'},[],{1})['status']=='REUSE'
checks['boundary_reaggregation_only']=plan({'source_kind':'OWNER','change_kind':'AGGREGATION_GEOMETRY_CHANGED'},[],{'f'},[],{12,13})['recompute']==['aggregation']
checks['changed_mask_not_reaggregation']=plan({'source_kind':'OWNER','change_kind':'AGGREGATION_GEOMETRY_CHANGED','mask_changed':True,'changed_models':['f']},[],{'f'},[],{12})['status']=='DIAGNOSTIC_PLAN'
checks['minimal_dependency_propagation']=plan({'source_kind':'OWNER','changed_models':['f1']},[],{'f1','f2','f3'},[('f1','f2')],{3})['recompute']==['f1','f2']
checks['unknown_footprint_hold']=plan({'source_kind':'OWNER','changed_models':['f1']},[],{'f1'},[],set())['status']=='HOLD'
checks['unauthorized_full_recalc_hold']=plan({'source_kind':'OWNER','changed_models':['f1'],'full_scope_requested':True},[],{'f1'},[],{1})['status']=='HOLD'
request={'execution_mode':'FORMAL','plan_id':'p1','formula_version':'v1','scope':'AE_FINE15_30','regression_pass':True}
decision={'state':'ADOPT','authority_verified':True,'plan_id':'p1','formula_version':'v1','scope':'AE_FINE15_30'}
checks['formal_exact_match']=authorize_formal(decision,request,True)
checks['reject_wrong_decision_state']=not authorize_formal({**decision,'state':'APPROVE_DIAGNOSTIC'},request,True)
checks['reject_unverified_authority']=not authorize_formal({**decision,'authority_verified':False},request,True)
checks['reject_wrong_version']=not authorize_formal({**decision,'formula_version':'v0'},request,True)
checks['reject_wrong_scope']=not authorize_formal({**decision,'scope':'OTHER'},request,True)
checks['reject_missing_regression']=not authorize_formal(decision,{**request,'regression_pass':False},True)
checks['reject_unverified_bridge']=not authorize_formal(decision,request,False)
asset=Asset('ndvi','v1','abc','grid10','2017')
checks['fingerprint_stability']=fingerprint([asset],f,('S1',),'code1')==fingerprint([asset],f,('S1',),'code1')
checks['fingerprint_sensitive_to_version']=fingerprint([asset],f,('S1',),'code1')!=fingerprint([Asset('ndvi','v2','abc','grid10','2017')],f,('S1',),'code1')
checks['fingerprint_sensitive_to_scope']=fingerprint([asset],f,('S1',),'code1')!=fingerprint([asset],f,('S2',),'code1')
result={'classification':'SYNTHETIC_CONTRACT_ONLY','formal_mac_original_inspected':False,'cases':len(checks),'pass':sum(checks.values()),'all_pass':all(checks.values()),'tests':checks}
Path(__file__).with_name('SYNTHETIC_CONTRACT_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'cases':result['cases'],'pass':result['pass'],'all_pass':result['all_pass']},ensure_ascii=False))
if not all(checks.values()):raise SystemExit(1)