#!/usr/bin/env python3
"""ES-K19F5: diagnose paddy arithmetic blocking by *metadata only*.

Read-only. Prints unit spellings and variable names, numeric format classes,
counts, and input spec metadata. NEVER prints raw observation values,
region identifiers, individual records, input JSON values, or paths.
"""
import argparse, json, math, re, sqlite3
from collections import Counter
from pathlib import Path
from urllib.parse import quote

RULE = "RULE-PR-PADDY-V01"

def format_class(value):
    if value is None or str(value).strip()=="":
        return "MISSING"
    s=str(value).strip()
    try:
        n=float(s)
        return "FLOAT_FINITE" if math.isfinite(n) else "FLOAT_NONFINITE"
    except (TypeError,ValueError):
        pass
    if re.fullmatch(r"[+-]?(?:\d{1,3}(?:,\d{3})+)(?:\.\d+)?",s):
        return "THOUSANDS_SEPARATOR"
    if s in {"-", "—", "―", "…", "N/A", "NA", "不詳", "秘匿"}:
        return "MISSING_OR_SUPPRESSED_MARKER"
    return "OTHER_NONNUMERIC"

def unit_token(v):
    if v is None:return "(NULL)"
    s=str(v).strip()
    if not s:return "(EMPTY)"
    return s[:80] if len(s)<=80 else "(LONG_UNIT_TEXT)"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference-db",type=Path,required=True)
    args=p.parse_args()
    db=args.reference_db.expanduser().resolve()
    if not db.is_file() or db.name != "lit_coefficient_registry_v02.sqlite":
        p.error("Please provide the original reference SQLite")
    con=sqlite3.connect("file:"+quote(str(db),safe="/")+"?mode=ro",uri=True)
    try:
        rows=con.execute("""
            SELECT l.input_role, o.variable_name, o.unit, o.value
            FROM coefficient_lineage AS l
            JOIN coefficient_values AS v ON v.value_id = l.value_id
            JOIN source_observations AS o ON o.observation_id = l.observation_id
            WHERE v.rule_id=?
        """,(RULE,)).fetchall()
        if len(rows)!=24:
            raise ValueError(f"Expected 24 paddy links, got {len(rows)}")
        counts=Counter((str(role or "(EMPTY)"),str(var or "(EMPTY)"),
                        unit_token(unit),format_class(value))
                       for role,var,unit,value in rows)
        print("ES_K19F5_UNIT_DIAG_COMPLETED")
        print("Paddy links:",len(rows))
        print("role | variable_name | recorded_unit | numeric_format | count")
        for k,n in sorted(counts.items()):
            print(" | ".join(k)+" | "+str(n))
        print("No observation values, file paths, or source IDs output.")
        print("This is diagnostic metadata only; coefficients were not recalculated or modified.")
    finally:
        con.close()
if __name__=="__main__":
    main()
