#!/usr/bin/env python3
"""Isolated negative tests against the independent verifier."""
import sys,csv,copy,shutil,tempfile,json
from pathlib import Path
from verify_real_run import inspect
base=Path(sys.argv[1]);z2=sys.argv[2];z3=sys.argv[3];cases=[]
def mutate(label,fn):
 with tempfile.TemporaryDirectory() as t:
  target=Path(t)
  for p in base.iterdir():
   if p.is_file():shutil.copy2(p,target/p.name)
  fn(target)
  errors=inspect(target,z2,z3)
  cases.append({'test':label,'outcome':'PASS' if errors else 'FAIL','detected_checks':';'.join(sorted(set(x.split(':')[0] for x in errors))[:8])})
  if not errors:raise AssertionError('accepted invalid '+label)
def jedit(name,transform):
 def fn(d):
  p=d/name;obj=json.loads(p.read_text());transform(obj);p.write_text(json.dumps(obj,ensure_ascii=False))
 return fn
mutate('pre_run_seal_altered',jedit('RUN_REQUEST_BEFORE.json',lambda x:x.update(actor_ref='untrusted:other')))
mutate('input_sha_incorrect',jedit('RUN_REQUEST_BEFORE.json',lambda x:x['inputs'][0].update(sha256='0'*64)))
mutate('wrong_reference_year',jedit('CONFIG.json',lambda x:x.update(coefficient_reference_year=2013)))
mutate('wrong_crs',jedit('CONFIG.json',lambda x:x['scope'].update(crs='EPSG:4326')))
mutate('wrong_denominator',jedit('CONFIG.json',lambda x:x.update(denominator='ha')))
mutate('non_candidate_promotion',jedit('CONFIG.json',lambda x:x.update(approval='approved')))
mutate('wrong_rule_id',jedit('CONFIG.json',lambda x:x.update(rule_id='WRONG-RULE')))
mutate('new_run_mislabeled_legacy',jedit('RUN_RECEIPT.json',lambda x:x.update(stage='LEGACY')))
mutate('output_sha_tamper',jedit('RUN_RECEIPT.json',lambda x:x['outputs'][0].update(sha256='f'*64)))
mutate('missing_one_row',lambda d:(lambda p:p.write_text(''.join(p.read_text().splitlines(keepends=True)[:-1])))(d/'PR01_GH50_16_CELLS_PRIVATE.csv'))
mutate('missing_receipt',lambda d:(lambda p:p.write_text(''.join(p.read_text().splitlines(keepends=True)[:-1])))(d/'ROW_RECEIPTS_PRIVATE.jsonl'))
mutate('duplicate_row',lambda d:(lambda p:p.write_text(p.read_text()+p.read_text().splitlines(keepends=True)[1]))(d/'PR01_GH50_16_CELLS_PRIVATE.csv'))
mutate('tampered_output_numeric',lambda d:(lambda p:p.write_text(p.read_text().replace('10.59322033898305','9999999',1)))(d/'PR01_GH50_16_CELLS_PRIVATE.csv'))
mutate('falsified_run_actor',jedit('RUN_RECEIPT.json',lambda x:x.update(actor_ref='fake:actor')))
mutate('config_fingerprint_modified',jedit('RUN_RECEIPT.json',lambda x:x.update(config_sha256='a'*64)))
mutate('NULL_changed_to_zero',lambda d:(lambda p:p.write_text(p.read_text().replace(',NULL,0.0,,',',NUMERIC,0.0,0.0,',1)))(d/'PR01_GH50_16_CELLS_PRIVATE.csv'))
with (base/'NEGATIVE_TESTS.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['test','outcome','detected_checks']);w.writeheader();w.writerows(cases)
print('NEGATIVE_TESTS',len(cases),'PASS',sum(x['outcome']=='PASS' for x in cases))
