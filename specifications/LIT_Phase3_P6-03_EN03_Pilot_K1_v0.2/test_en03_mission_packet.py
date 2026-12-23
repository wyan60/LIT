#!/usr/bin/env python3
"""Runs isolated EN03 v0.2 tests with explicit read-only source fixtures."""
import json, tempfile, csv, copy
from pathlib import Path
from en03_mission_packet import packet

def tests():
  with tempfile.TemporaryDirectory() as td:
    d=Path(td); i=d/"INDICATOR_CATALOG.csv"; v=d/"COEFFICIENT_VALUE_REGISTER_BASELINE.csv"; m=d/"EN03_125M_REVISION_CANDIDATE.json"
    with i.open("w",newline="",encoding="utf-8") as f:
      w=csv.DictWriter(f,fieldnames=["item_id","coefficient_id","unit","scientific_approval"]);w.writeheader();w.writerow(dict(item_id="EN-03",coefficient_id="EN-HOUSEHOLD",unit="t-CO2/household/year",scientific_approval="not_established"))
    fields=["coefficient_id","unit","value_id","value","reference_year","region_name","applicability","status","rule_id"]
    with v.open("w",newline="",encoding="utf-8") as f:
      w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerow(dict(coefficient_id="EN-HOUSEHOLD",unit="t-CO2/household/year",value_id="VAL-TEST",value="2.38",reference_year="2023",region_name="Kanto",applicability="main_household",status="candidate",rule_id="RULE-TEST"))
    data={"no_calculation":True,"no_GIS_conversion":True,"no_replacement":True,"status":"HOLD","issue_ref":["TEST"],"sources":[{"year":2015},{"year":2020}]}
    m.write_text(json.dumps(data))
    c={"indicator_id":"EN-03","target_year":2015,"site_id":"fujisawa","mode":"EXPLORATORY"}
    results={}
    def check(name,fn): 
      try:fn();results[name]="PASS"
      except Exception as ex:results[name]="FAIL: "+str(ex)
    def expect_error(fn):
      try:fn()
      except ValueError:return
      raise AssertionError("expected ValueError")
    p=packet(i,v,m,c)
    check("mission_has_evidence",lambda:assert_true(len(p["evidence"]["registries"])==3))
    check("time_warning",lambda:assert_true("TEMPORAL_MISMATCH" in [x["code"] for x in p["warnings"]]))
    check("region_and_household_warning",lambda:assert_true({"REGIONAL_PROXY","HOUSEHOLD_UNIVERSE"} <= {x["code"] for x in p["warnings"]}))
    check("no_formal_adoption",lambda:assert_true(not p["policy"]["formal_calculation_allowed"]))
    check("125m_hold",lambda:assert_true(all(x["state"]=="HOLD_SOURCE_ONLY" for x in p["alternatives"][1:3])))
    check("no_write_ai_calculation",lambda:assert_true(not any(p["policy"][x] for x in ("knowledge_write","ai_called","new_numeric_calculation_allowed"))))
    check("reference_mode",lambda:assert_true(packet(i,v,m,{**c,"mode":"REFERENCE"})["policy"]["effective_mode"]=="REFERENCE"))
    check("approval_request_rejected",lambda:expect_error(lambda:packet(i,v,m,{**c,"approval_decision_id":"fake"})))
    check("bad_indicator_rejected",lambda:expect_error(lambda:packet(i,v,m,{**c,"indicator_id":"EN-04"})))
    check("missing_year_rejected",lambda:expect_error(lambda:packet(i,v,m,{"indicator_id":"EN-03"})))
    check("bad_unit_rejected",lambda: (v.write_text(v.read_text().replace("t-CO2/household/year","MJ/m2/year")),expect_error(lambda:packet(i,v,m,c))))
    return results

def assert_true(x):
  if not x:raise AssertionError("assertion failed")
if __name__=="__main__":
  r=tests();print(json.dumps({"pass":sum(v=="PASS" for v in r.values()),"total":len(r),"tests":r},ensure_ascii=False,indent=2));raise SystemExit(0 if all(x=="PASS" for x in r.values()) else 1)
