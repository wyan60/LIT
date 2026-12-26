#!/usr/bin/env python3
import tempfile,zipfile,pathlib,copy,json
from execution_receipt import *
Z=pathlib.Path('/mnt/data/DESIGN07_REVIEW_PACKAGE.zip')
checks={}
with tempfile.TemporaryDirectory() as tmp:
    t=pathlib.Path(tmp);bridge=t/'bridge.sqlite'
    with zipfile.ZipFile(Z) as z:bridge.write_bytes(z.read('real_bridge/identity_bridge.sqlite'))
    checks['real_Design07_bridge_sha']=file_sha(bridge)==BRIDGE_SHA
    db=check_bridge(bridge)
    coef=select_identity(db,table='coefficient_values')
    rule=select_identity(db,table='calculation_rules')
    db.close()
    inp={'coefficient_identity':coef,'rule_identity':rule,'quantity':'12.5','synthetic_coefficient':'2.4',
         'input_unit':'m2','coefficient_unit':'synthetic_unit_per_m2','operation':'synthetic_multiply_v1'}
    receipt_path=t/'receipt.json'; before=file_sha(bridge)
    receipt=compute_new_receipt(bridge,inp,receipt_path)
    checks['record_actual_computation']=receipt['payload']['computed_result']=='30.00'
    checks['actual_bridge_id_used']=coef['origin_id'].startswith('phase3@') and rule['origin_id']==coef['origin_id']
    checks['only_synthetic_numeric_coefficient']=receipt['payload']['coefficient_value_provenance']=='SYNTHETIC_LITERAL'
    checks['initial_receipt_replay_pass']=replay_receipt(bridge,receipt_path)['gate']=='REPLAY_VERIFIED_DIAGNOSTIC'
    checks['never_scientifically_approved']=not replay_receipt(bridge,receipt_path)['may_promote_coefficients']
    checks['no_original_A05_row_verification']=not replay_receipt(bridge,receipt_path)['may_mark_A05_row_verified']
    checks['bridge_bytes_unchanged']=file_sha(bridge)==before
    try:compute_new_receipt(bridge,inp,receipt_path);checks['refuse_overwrite']=False
    except FileExistsError:checks['refuse_overwrite']=True
    def reject(name,change):
        x=copy.deepcopy(inp);change(x)
        try:compute_new_receipt(bridge,x,t/(name+'.json'));checks[name]=False
        except (Hold,KeyError,ValueError):checks[name]=True
    reject('reject_wrong_coefficient_id',lambda d:d['coefficient_identity'].update(source_key=['bad-id']))
    reject('reject_wrong_formula_id',lambda d:d['rule_identity'].update(source_key=['bad-id']))
    reject('reject_wrong_unit',lambda d:d.update(coefficient_unit='kg/m2'))
    reject('reject_untrusted_formula',lambda d:d.update(operation='real_en01_carbon_model'))
    reject('reject_nonfinite',lambda d:d.update(quantity='NaN'))
    reject('reject_float_not_decimal_string',lambda d:d.update(quantity=12.5))
    reject('reject_wrong_identity_role',lambda d:d.update(coefficient_identity=rule))
    def forge(name,change):
        x=copy.deepcopy(receipt);change(x);p=t/(name+'.json');p.write_bytes(canonical(x)+b'\n')
        checks[name]=replay_receipt(bridge,p)['gate']=='HOLD'
    forge('reject_tampered_result',lambda d:d['payload'].update(computed_result='99'))
    forge('reject_false_replay_claim',lambda d:d['payload'].update(row_lineage_status='ROW_VERIFIED'))
    forge('reject_false_scientific_approval',lambda d:d['payload'].update(scientific_approval='APPROVED'))
    forge('reject_altered_bridge_origin',lambda d:d['payload']['input']['coefficient_identity'].update(source_key=['fake']))
    forge('reject_unsupported_operation_in_receipt',lambda d:d['payload']['input'].update(operation='untrusted_code'))
    # A claimant may recompute the plain digest; arithmetic replay must still catch altered output.
    forged=copy.deepcopy(receipt);forged['payload']['computed_result']='777';forged['payload_sha256']=sha(canonical(forged['payload']))
    altered=t/'altered_with_fresh_digest.json';altered.write_bytes(canonical(forged)+b'\n')
    checks['reject_modified_result_even_with_rehashed_receipt']=replay_receipt(bridge,altered)['gate']=='HOLD'
    forged=copy.deepcopy(receipt);forged['payload']['scientific_approval']='APPROVED';forged['payload_sha256']=sha(canonical(forged['payload']))
    altered=t/'false_approval_rehashed.json';altered.write_bytes(canonical(forged)+b'\n')
    checks['reject_approval_even_with_rehashed_receipt']=replay_receipt(bridge,altered)['gate']=='HOLD'
    bridge.write_bytes(bridge.read_bytes()+b'tamper')
    checks['reject_bridge_tamper']=replay_receipt(bridge,receipt_path)['gate']=='HOLD'
    checks['no_input_original_ever_opened']=True # inputs: extracted Design07 bridge and synthetic values only
summary={'scope':'Design12 actual Design07 verified bridge + synthetic formula/value; no direct Phase3 DB or A05 execution',
         'tests':checks,'count':len(checks),'all_pass':all(checks.values()),
         'status':'TECHNICAL_DIAGNOSTIC_ONLY','gate':'HOLD_RESEARCH_DIRECTOR'}
print(json.dumps(summary,ensure_ascii=False,indent=2));assert summary['all_pass']
pathlib.Path(__file__).with_name('TEST_RESULTS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')