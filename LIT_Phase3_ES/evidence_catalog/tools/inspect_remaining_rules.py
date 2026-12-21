#!/usr/bin/env python3
"""ES-K19F6 read-only preflight for the 17 baseline values not covered in F4.

Console reports only rule IDs, counts, input roles, variable names, recorded
unit spellings, and metadata presence. Never prints observation values,
formula bodies, source paths, region codes, observation IDs, or source IDs.
No arithmetic/recalculation and no edits to the reference database.
"""
import argparse
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

LAND = "RULE-EC-URBAN-L01-MEDIAN-V01"
PADDY = "RULE-PR-PADDY-V01"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference-db", type=Path, required=True)
    a=p.parse_args()
    db=a.reference_db.expanduser().resolve()
    if not db.is_file() or db.name!="lit_coefficient_registry_v02.sqlite":
        p.error("Specify original lit_coefficient_registry_v02.sqlite")
    con=sqlite3.connect("file:"+quote(str(db),safe="/")+"?mode=ro",uri=True)
    con.row_factory=sqlite3.Row
    try:
        rules=[dict(r) for r in con.execute(
            "SELECT rule_id, formula, input_spec_json, implementation_ref,"
            "validation_spec_json FROM calculation_rules ORDER BY rule_id")]
        values=[dict(v) for v in con.execute(
            "SELECT value_id, rule_id FROM coefficient_values "
            "WHERE rule_id NOT IN (?,?) ORDER BY rule_id,value_id",(LAND,PADDY))]
        if len(values)!=17:
            raise ValueError(f"Expected 17 residual values, got {len(values)}")
        ids_by_rule=defaultdict(list)
        for v in values: ids_by_rule[v["rule_id"]].append(v["value_id"])
        obs=[dict(r) for r in con.execute(
            "SELECT v.rule_id,l.input_role,o.variable_name,o.unit "
            "FROM coefficient_values v JOIN coefficient_lineage l ON v.value_id=l.value_id "
            "JOIN source_observations o ON o.observation_id=l.observation_id "
            "WHERE v.rule_id NOT IN (?,?)",(LAND,PADDY))]
        obs_by_rule=defaultdict(list)
        for r in obs:obs_by_rule[r["rule_id"]].append(r)
        print("ES_K19F6_PREFLIGHT_COMPLETED")
        print("Remaining baseline values:",len(values))
        print("Remaining active rules:",len(ids_by_rule))
        for r in rules:
            rid=r["rule_id"]
            if rid not in ids_by_rule:
                continue
            linked=obs_by_rule[rid]
            units=Counter((str(x["input_role"] or "(EMPTY)"),
                           str(x["variable_name"] or "(EMPTY)"),
                           str(x["unit"] or "(EMPTY)")) for x in linked)
            print("RULE:",rid,"values:",len(ids_by_rule[rid]),"links:",len(linked))
            print("  inputs:",[{"role":k[0],"variable":k[1],"unit":k[2],"count":v}
                               for k,v in sorted(units.items())])
            print("  metadata:",
                  {"formula":bool(r["formula"]),
                   "input_json":bool(r["input_spec_json"]),
                   "implementation_ref":bool(r["implementation_ref"]),
                   "validation_json":bool(r["validation_spec_json"])})
        print("No raw values or file paths printed. No calculation performed.")
    finally:
        con.close()

if __name__=="__main__":
    main()
