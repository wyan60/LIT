#!/usr/bin/env python3
"""Read-only EN-03 mission packet. No AI inference, source overwrite or CO2 calculation."""
from __future__ import annotations
import argparse, csv, hashlib, json
from pathlib import Path

SCHEMA = "lit.kg.coefficient-mission-packet.v0.2"
REQUIRED = ("INDICATOR_CATALOG.csv","COEFFICIENT_VALUE_REGISTER_BASELINE.csv","EN03_125M_REVISION_CANDIDATE.json")

def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def read_csv(path):
    with Path(path).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def packet(indicator_file, coefficient_file, mesh_file, context):
    if not isinstance(context,dict) or context.get("indicator_id")!="EN-03":
        raise ValueError("EN-03 indicator context required")
    if context.get("target_year") is None or not isinstance(context["target_year"],int):
        raise ValueError("Explicit integer target_year required")
    mode=context.get("mode","EXPLORATORY")
    if mode not in ("REFERENCE","EXPLORATORY","CONDITIONAL","APPROVED_FOR_SCOPE"):
        raise ValueError("Unsupported mode")
    if "approval_decision_id" in context and context["approval_decision_id"]:
        raise ValueError("This pilot cannot verify approvals")
    i=next(x for x in read_csv(indicator_file) if x["item_id"]=="EN-03")
    matches=[x for x in read_csv(coefficient_file) if x["coefficient_id"]==i["coefficient_id"]]
    if len(matches)!=1: raise ValueError("Ambiguous EN-03 coefficient")
    v=matches[0]
    if v["unit"]!=i["unit"]: raise ValueError("Unit mismatch")
    if v["unit"]!="t-CO2/household/year": raise ValueError("Unsupported dimensional unit")
    mesh=json.loads(Path(mesh_file).read_text(encoding="utf-8"))
    if not (mesh.get("no_calculation") and mesh.get("no_GIS_conversion") and mesh.get("no_replacement")):
        raise ValueError("125m source no longer HOLD; re-review required")
    if {x["year"] for x in mesh["sources"]}!={2015,2020}: raise ValueError("Unexpected census versions")
    warnings=[]
    if context["target_year"]!=int(v["reference_year"]):
        warnings.append({"code":"TEMPORAL_MISMATCH","target_year":context["target_year"],"value_year":int(v["reference_year"])})
    warnings.append({"code":"REGIONAL_PROXY","coefficient_region":v["region_name"],"target_site":context.get("site_id"),"note":"Not a local field measurement"})
    warnings.append({"code":"HOUSEHOLD_UNIVERSE","coefficient":v["applicability"],"candidate_mesh_fields":"general and total households; not verified equivalent"})
    warnings.append({"code":"SPATIAL_SUPPORT","existing":"2015 small-area area-weighted scenario","candidate":"125m census source; no derived GIS layer"})
    warnings.append({"code":"SCIENTIFIC_APPROVAL","state":i["scientific_approval"],"coefficient_state":v["status"]})
    is_reference=mode=="REFERENCE"
    permitted="REFERENCE" if is_reference else "EXPLORATORY"
    action="read_only_compare" if is_reference else "existing_diagnostic_reference_only"
    return {
      "schema":SCHEMA,"question":context.get("question","住宅CO2排出原単位の適用可能性"),
      "context":{k:context.get(k) for k in ("site_id","target_year","indicator_id","mode","spatial_unit_id")},
      "mission":"対象地域の住宅由来CO2評価に、原典・世帯分母・年次・地域差を照合して利用候補を説明する",
      "indicator":{"item_id":i["item_id"],"scientific_approval":i["scientific_approval"]},
      "coefficient":{"coefficient_id":v["coefficient_id"],"value_id":v["value_id"],
                     "value":float(v["value"]),"unit":v["unit"],"reference_year":int(v["reference_year"]),
                     "region":v["region_name"],"applicability":v["applicability"],
                     "source_status":v["status"],"rule_id":v["rule_id"]},
      "alternatives":[
        {"id":"existing_2015_small_area","state":"EXISTING_DIAGNOSTIC","action":action},
        {"id":"mesh_125m_2015","state":"HOLD_SOURCE_ONLY","action":"metadata_reference_only"},
        {"id":"mesh_125m_2020","state":"HOLD_SOURCE_ONLY","action":"metadata_reference_only"},
        {"id":"regional_adjustment","state":"PROPOSAL_ONLY","action":"requires_source_and_review"}
      ],
      "warnings":warnings,
      "policy":{"requested_mode":mode,"effective_mode":permitted,
                "formal_calculation_allowed":False,"new_numeric_calculation_allowed":False,
                "mesh_replacement_allowed":False,"coefficient_approval_created":False,
                "knowledge_write":False,"ai_called":False},
      "evidence":{"registries":[
        {"path":str(indicator_file),"sha256":sha256(indicator_file)},
        {"path":str(coefficient_file),"sha256":sha256(coefficient_file)},
        {"path":str(mesh_file),"sha256":sha256(mesh_file)}],
        "mesh_decision_status":mesh["status"],"mesh_issue_refs":mesh["issue_ref"]},
      "human_review":{"status":"pending","required_for":["formal_use","125m_replacement","regional_transfer"]},
      "limitations":["No actual Knowledge Core DB read","No 125m GIS conversion","No full automated source interpretation","No formal scientific validation"]
    }

def main():
    ap=argparse.ArgumentParser(description="Read-only EN03 mission/adaptation packet")
    ap.add_argument("--indicator",type=Path,required=True)
    ap.add_argument("--coefficient",type=Path,required=True)
    ap.add_argument("--mesh",type=Path,required=True)
    ap.add_argument("--context",type=Path,required=True)
    args=ap.parse_args()
    ctx=json.loads(args.context.read_text(encoding="utf-8"))
    print(json.dumps(packet(args.indicator,args.coefficient,args.mesh,ctx),ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
