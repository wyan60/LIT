#!/usr/bin/env python3
"""ES-K19G2: read-only formula inspection for 14 active residual rules.

Shows registered formula strings and JSON top-level field names, without
source observation values, private file paths, or source document contents.
Does not execute any formula or modify the reference SQLite.
"""
import argparse
import json
import sqlite3
from collections import Counter
from pathlib import Path
from urllib.parse import quote

EXCLUDED = ("RULE-EC-URBAN-L01-MEDIAN-V01", "RULE-PR-PADDY-V01")

def json_fields(raw):
    if raw is None or not str(raw).strip():
        return "EMPTY"
    try:
        data=json.loads(raw)
    except (ValueError, TypeError):
        return "INVALID_JSON"
    if isinstance(data,dict):
        return ", ".join(sorted(str(k) for k in data)) or "(empty object)"
    if isinstance(data,list):
        return f"LIST ({len(data)} entries; contents not displayed)"
    return "JSON_SCALAR"

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--reference-db", type=Path, required=True)
    args=ap.parse_args()
    p=args.reference_db.expanduser().resolve()
    if not p.is_file() or p.name!="lit_coefficient_registry_v02.sqlite":
        ap.error("Original lit_coefficient_registry_v02.sqlite required")
    con=sqlite3.connect("file:"+quote(str(p),safe="/")+"?mode=ro", uri=True)
    con.row_factory=sqlite3.Row
    try:
        rows=list(con.execute("""
            SELECT r.rule_id, r.formula, r.input_spec_json, r.validation_spec_json,
                   r.implementation_ref, COUNT(v.value_id) AS value_count
            FROM calculation_rules AS r
            JOIN coefficient_values AS v ON v.rule_id=r.rule_id
            WHERE r.rule_id NOT IN (?,?)
            GROUP BY r.rule_id
            ORDER BY COUNT(v.value_id) DESC,r.rule_id
        """,EXCLUDED))
        if len(rows)!=14 or sum(r["value_count"] for r in rows)!=17:
            raise ValueError("Frozen 14-rule/17-value expectation not met")
        print("ES_K19G2_FORMULAS_INSPECTED")
        print("Rule count:",len(rows),"Value count:",sum(r["value_count"] for r in rows))
        for r in rows:
            print("RULE:",r["rule_id"],"values:",r["value_count"])
            print("  formula:",str(r["formula"] or "(EMPTY)").replace("\n"," "))
            print("  input_json_fields:",json_fields(r["input_spec_json"]))
            print("  validation_json_fields:",json_fields(r["validation_spec_json"]))
            print("  implementation_ref:", "REGISTERED" if r["implementation_ref"] else "EMPTY")
        print("No raw observations, implementation paths, or source documents were printed.")
        print("This is formula inspection only: arithmetic NOT_TESTED for these 17 values.")
    finally:
        con.close()

if __name__=="__main__":
    main()
