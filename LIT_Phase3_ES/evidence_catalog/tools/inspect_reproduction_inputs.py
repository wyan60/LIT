#!/usr/bin/env python3
"""ES-K19F3: inspect original inputs for the top two rule families.

Read-only reference DB. Produces a LOCAL detail JSON, including formula texts
and source observation values: never commit/upload this file without disclosure
review. Console outputs only counts, rule formulas, observation variable names,
and implementation-reference presence (no paths, IDs, or observed values).
No recalculation or acceptance decision occurs here.
"""
import argparse
import json
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
RULES = ("RULE-EC-URBAN-L01-MEDIAN-V01", "RULE-PR-PADDY-V01")
OUT = ROOT / "local_build" / "reproduction_preflight"

def connect(db):
    return sqlite3.connect("file:" + quote(str(db.resolve()), safe="/") + "?mode=ro", uri=True)

def asdicts(con, query, params=()):
    return [dict(x) for x in con.execute(query, params).fetchall()]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference-db",type=Path,required=True)
    args=p.parse_args()
    db=args.reference_db.expanduser().resolve()
    if db.name != "lit_coefficient_registry_v02.sqlite" or not db.is_file():
        p.error("Original reference DB lit_coefficient_registry_v02.sqlite required")
    con=connect(db)
    con.row_factory=sqlite3.Row
    try:
        rule_rows=asdicts(con,
            "SELECT rule_id,coefficient_id,rule_version,formula,input_spec_json,"
            "implementation_ref,validation_spec_json,status FROM calculation_rules "
            "WHERE rule_id IN (?,?)",RULES)
        if len(rule_rows)!=2:
            raise ValueError(f"Expected 2 rules, found {len(rule_rows)}")
        values=asdicts(con,
            "SELECT value_id,coefficient_id,rule_id,value,unit,reference_year,"
            "region_code,region_name,applicability,status FROM coefficient_values "
            "WHERE rule_id IN (?,?) ORDER BY rule_id,value_id",RULES)
        counts=Counter(x["rule_id"] for x in values)
        if counts[RULES[0]]!=16 or counts[RULES[1]]!=12:
            raise ValueError("Expected 16 land-price and 12 paddy values: "+repr(dict(counts)))
        linked=asdicts(con,
            "SELECT l.value_id,l.observation_id,l.input_role,"
            "o.variable_name,o.value AS observation_value,o.unit AS observation_unit,"
            "o.reference_year AS observation_year,o.region_code AS observation_region_code,"
            "o.locator,o.definition,o.status AS observation_status,"
            "o.artifact_id,a.source_id "
            "FROM coefficient_lineage l "
            "JOIN source_observations o ON o.observation_id=l.observation_id "
            "LEFT JOIN source_artifacts a ON a.artifact_id=o.artifact_id "
            "JOIN coefficient_values v ON v.value_id=l.value_id "
            "WHERE v.rule_id IN (?,?) ORDER BY v.rule_id,l.value_id,l.observation_id",RULES)
        id_to_rule={v["value_id"]:v["rule_id"] for v in values}
        linked_by_rule=defaultdict(list)
        for x in linked: linked_by_rule[id_to_rule[x["value_id"]]].append(x)
        OUT.mkdir(parents=True,exist_ok=True)
        data={"created_utc":datetime.now(timezone.utc).isoformat(),
              "usage":"LOCAL_RESTRICTED_RESEARCH_REVIEW; DO_NOT_COMMIT",
              "rules":rule_rows,"values":values,"lineage_observations":linked,
              "interpretation":"Preflight extraction only. No independent recalculation performed."}
        target=OUT/"TOP2_RULE_INPUTS_LOCAL.json"
        target.write_text(json.dumps(data,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
        print("ES_K19F3_PREFLIGHT_COMPLETED")
        for r in rule_rows:
            rid=r["rule_id"]
            rows=linked_by_rule[rid]
            print("RULE:",rid)
            print("  stored_values:",counts[rid])
            print("  linked_observation_rows:",len(rows))
            print("  unique_observation_ids:",len({x["observation_id"] for x in rows}))
            print("  input_roles:",dict(sorted(Counter(x["input_role"] or "(empty)" for x in rows).items())))
            print("  variable_names:",sorted({str(x["variable_name"]) for x in rows}))
            print("  formula:",r["formula"])
            print("  input_spec_state:", "REGISTERED" if r["input_spec_json"] else "EMPTY")
            print("  implementation_ref_state:", "REGISTERED" if r["implementation_ref"] else "EMPTY")
            print("  validation_spec_state:", "REGISTERED" if r["validation_spec_json"] else "EMPTY")
        print("LOCAL DETAIL:",target)
        print("No recalculation done. Do not publish local detail file.")
    finally:
        con.close()

if __name__=="__main__":
    main()
