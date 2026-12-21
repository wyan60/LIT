#!/usr/bin/env python3
"""ES-K19G: remaining 17 values / 14 used rules: input readiness inventory.

Reference SQLite is read-only. Console prints rule IDs, number of linked values,
input roles, variable names and units, and registered implementation status.
It does NOT print numeric observations, local paths, rule formula text or source IDs.
No calculations or scientific acceptance are performed.
"""
import argparse
import csv
import json
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_RULES = (
    "RULE-EC-URBAN-L01-MEDIAN-V01",
    "RULE-PR-PADDY-V01",
)
OUT = ROOT / "local_build" / "remaining_rule_inventory"

def safe(s):
    if s is None or str(s).strip() == "":
        return "(EMPTY)"
    return str(s).strip()[:90]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference-db",type=Path,required=True)
    p.add_argument("--out",type=Path,default=OUT)
    a=p.parse_args()
    db=a.reference_db.expanduser().resolve()
    if not db.is_file() or db.name != "lit_coefficient_registry_v02.sqlite":
        p.error("Use original lit_coefficient_registry_v02.sqlite")
    c=sqlite3.connect("file:"+quote(str(db),safe="/")+"?mode=ro",uri=True)
    c.row_factory=sqlite3.Row
    try:
        rules={r["rule_id"]:dict(r) for r in c.execute(
            "SELECT rule_id,coefficient_id,rule_version,implementation_ref,"
            "input_spec_json,validation_spec_json FROM calculation_rules")}
        values=[dict(r) for r in c.execute(
            "SELECT value_id,rule_id,coefficient_id FROM coefficient_values "
            "WHERE rule_id NOT IN (?,?) ORDER BY rule_id,value_id",EXCLUDED_RULES)]
        if len(values)!=17:
            raise ValueError("Expected 17 remaining registered values; found "+str(len(values)))
        obs=[dict(r) for r in c.execute("""
            SELECT l.value_id, l.input_role, o.variable_name, o.unit
            FROM coefficient_lineage AS l
            JOIN source_observations AS o ON o.observation_id=l.observation_id
            JOIN coefficient_values AS v ON v.value_id=l.value_id
            WHERE v.rule_id NOT IN (?,?)
        """, EXCLUDED_RULES)]
        by_value=defaultdict(list)
        for x in obs:by_value[x["value_id"]].append(x)
        grouped=defaultdict(list)
        for x in values:grouped[x["rule_id"]].append(x)
        if len(grouped)!=14:
            raise ValueError("Expected 14 other used rules; found "+str(len(grouped)))
        rows=[]
        for rid, entries in sorted(grouped.items(),key=lambda z:(-len(z[1]),z[0])):
            rule=rules[rid]
            linked=[x for v in entries for x in by_value[v["value_id"]]]
            row={
                "rule_id":rid,
                "coefficient_id":rule["coefficient_id"],
                "number_of_values":len(entries),
                "lineage_rows":len(linked),
                "input_roles":" | ".join(f"{k}={v}" for k,v in sorted(Counter(safe(x["input_role"]) for x in linked).items())),
                "variable_names":" | ".join(sorted({safe(x["variable_name"]) for x in linked})),
                "units":" | ".join(sorted({safe(x["unit"]) for x in linked})),
                "implementation_ref_registered":"YES" if rule["implementation_ref"] else "NO",
                "input_spec_registered":"YES" if rule["input_spec_json"] else "NO",
                "validation_spec_registered":"YES" if rule["validation_spec_json"] else "NO",
                "arithmetic_recalculated":"NO",
            }
            rows.append(row)
        target=a.out.expanduser()
        target.mkdir(parents=True,exist_ok=True)
        report=target/"REMAINING_17_RULE_INPUTS_LOCAL.csv"
        with report.open("w",encoding="utf-8-sig",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]))
            writer.writeheader();writer.writerows(rows)
        print("ES_K19G_REMAINING_INPUT_INVENTORY_COMPLETED")
        print("Rules:",len(rows),"Values:",sum(x["number_of_values"] for x in rows))
        for r in rows:
            print(f'{r["rule_id"]}: values={r["number_of_values"]}, links={r["lineage_rows"]}, impl={r["implementation_ref_registered"]}')
            print("  roles:",r["input_roles"])
            print("  variables:",r["variable_names"])
            print("  units:",r["units"])
        print("Local inventory:",report)
        print("This inventory does not independently recalculate any values.")
    finally:c.close()

if __name__=="__main__":
    main()
