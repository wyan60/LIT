#!/usr/bin/env python3
"""ES-K19G3: guarded arithmetic check for 17 residual baseline coefficients.

Read-only original SQLite, no source documents exported. Arithmetic operates ONLY
on already-linked observations; does NOT reproduce source extraction, spatial
allocation, original implementation code, or scientific correctness.
Ambiguous or unsupported input selection is BLOCKED rather than guessed.
Console shows only per-rule statuses, no observations or restricted paths.
"""
import argparse
import csv
import math
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "local_build" / "remaining_arithmetic"
EXCLUDED = ("RULE-EC-URBAN-L01-MEDIAN-V01", "RULE-PR-PADDY-V01")
PFX = "RULE-"

def num(value):
    if value is None or str(value).strip() == "":
        raise ValueError("missing numeric observation")
    v=float(value)
    if not math.isfinite(v):
        raise ValueError("nonfinite numeric observation")
    return v

def norm_unit(unit):
    return str(unit or "").strip().lower().replace(" ","").replace("／","/")

def one(roles, name):
    group=roles.get(name, [])
    if len(group)!=1:
        raise ValueError("role cardinality for "+name)
    return group[0]

def val(roles, role, unit=None):
    r=one(roles,role)
    if unit is not None and norm_unit(r["observation_unit"])!=norm_unit(unit):
        raise ValueError("unsupported input unit for "+role)
    return num(r["observation_value"])

def safe_div(a,b):
    if b<=0:
        raise ValueError("nonpositive denominator")
    return a/b

def calculate(rule, linked):
    by=defaultdict(list)
    for row in linked:
        by[str(row["input_role"])].append(row)
    rid=rule["rule_id"]
    if rid=="RULE-PR-GH-K15-FOOTPRINT-V01":
        # The formula explicitly requires an allocated area. Both archived
        # and Z03 footprints are present; scenario selection is also needed.
        return None,"BLOCKED_GH_ALLOCATION_AND_SCENARIO_NOT_REEXECUTED"
    if rid=="RULE-EN-STOCK-NIR-V01":
        bio=val(by,"biomass","t-d.m./ha")
        cf=val(by,"carbon_fraction","t-C/t-d.m.")
        soil=val(by,"soil","t-C/ha")
        if not math.isclose(cf,0.5,rel_tol=0,abs_tol=1e-12):
            return None,"BLOCKED_CARBON_FRACTION_DIFFERS_FROM_FORMULA"
        return (bio*cf+soil)/10000, None
    if rid=="RULE-EN-HOUSEHOLD-K14-V01":
        # Formula calls for census scope and household emission factor.
        # Allocation basis is retained as separate evidence; no independent
        # zone allocation/reconciliation is performed.
        rcount=one(by,"census_scope")
        rrate=one(by,"published_total")
        if norm_unit(rcount["observation_unit"])!="household":
            return None,"BLOCKED_HOUSEHOLD_SCOPE_UNIT"
        if norm_unit(rrate["observation_unit"])!="t-co2/household/year":
            return None,"BLOCKED_HOUSEHOLD_FACTOR_UNIT"
        if len(by.get("allocation_basis",[]))!=1:
            return None,"BLOCKED_HOUSEHOLD_ALLOCATION_CARDINALITY"
        return num(rcount["observation_value"])*num(rrate["observation_value"]),None
    if rid=="RULE-EN-SINK-NID2026-K14-V01":
        numerator=val(by,"signed_numerator","kt-CO2/year")
        denominator=val(by,"denominator","kha")
        return safe_div(numerator*1000,denominator*1e7),None
    if rid in {"RULE-EN-SINK-WORKBOOK-V01","RULE-EN-SINK-WORKBOOK-V02"}:
        numerator=val(by,"signed_numerator","Gg-CO2/year")
        denominator=val(by,"denominator","10000 ha")
        return safe_div(numerator*1000,denominator*1e8),None
    if rid=="RULE-PR-TIMBER-KANAGAWA-V01":
        numerator=val(by,"numerator","100million_JPY/year")
        denominator=val(by,"denominator","ha")
        return safe_div(numerator*1e8,denominator*10000),None
    if rid=="RULE-LEGACY-EC-RENT-RATE":
        recorded=val(by,"rent","1/year")
        if not math.isclose(recorded,0.05,rel_tol=1e-12,abs_tol=1e-12):
            return None,"BLOCKED_LEGACY_RENT_SOURCE_DIFFERS_FROM_PINNED_CONSTANT"
        return 0.05,None
    if rid=="RULE-LEGACY-PR-COMMERCE":
        return safe_div(val(by,"k","10000_JPY/year")*10000,
                        val(by,"h","ha")*10000),None
    if rid=="RULE-LEGACY-PR-FIELD":
        return safe_div(val(by,"d","10million_JPY/year")*10000000,
                        val(by,"b","ha")*10000),None
    if rid=="RULE-LEGACY-PR-FOREST":
        return safe_div(val(by,"g","million_JPY/year")*1000000,
                        val(by,"f","ha")*10000),None
    if rid=="RULE-LEGACY-PR-GH":
        return val(by,"e","1000_JPY/1000m2/year")*1000/1000,None
    if rid=="RULE-LEGACY-PR-INDUSTRY":
        return safe_div(val(by,"j","10000_JPY/year")*10000,
                        val(by,"i","ha")*10000),None
    if rid=="RULE-LEGACY-PR-PADDY":
        return safe_div(val(by,"c","10million_JPY/year")*10000000,
                        val(by,"a","ha")*10000),None
    return None,"BLOCKED_UNSUPPORTED_RULE"

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--reference-db",type=Path,required=True)
    a.add_argument("--output-dir",type=Path,default=OUT)
    args=a.parse_args()
    db=args.reference_db.expanduser().resolve()
    if not db.is_file() or db.name!="lit_coefficient_registry_v02.sqlite":
        a.error("Use original lit_coefficient_registry_v02.sqlite")
    con=sqlite3.connect("file:"+quote(str(db),safe="/")+"?mode=ro",uri=True)
    con.row_factory=sqlite3.Row
    try:
        rules={r["rule_id"]:dict(r) for r in con.execute(
            "SELECT rule_id,formula FROM calculation_rules")}
        values=[dict(r) for r in con.execute(
            "SELECT value_id,rule_id,value,unit FROM coefficient_values "
            "WHERE rule_id NOT IN (?,?) ORDER BY rule_id,value_id",EXCLUDED)]
        if len(values)!=17 or len({v["rule_id"] for v in values})!=14:
            a.error("Expected frozen 17 values and 14 used rules")
        observation_rows=[dict(r) for r in con.execute("""
            SELECT l.value_id, l.input_role, o.variable_name, o.value AS observation_value,
                   o.unit AS observation_unit
            FROM coefficient_lineage l
            JOIN coefficient_values v ON v.value_id=l.value_id
            JOIN source_observations o ON o.observation_id=l.observation_id
            WHERE v.rule_id NOT IN (?,?)
        """,EXCLUDED)]
        group=defaultdict(list)
        for row in observation_rows:group[row["value_id"]].append(row)
        outcomes=[]
        for v in values:
            rid=v["rule_id"]
            if rid not in rules:
                status="BLOCKED_MISSING_RULE"
            else:
                try:
                    computed,block=calculate({"rule_id":rid},group[v["value_id"]])
                    if block:
                        status=block
                    elif math.isclose(computed,num(v["value"]),rel_tol=1e-9,abs_tol=1e-8):
                        status="LINKED_ARITHMETIC_MATCH"
                    else:
                        status="LINKED_ARITHMETIC_MISMATCH"
                except (TypeError,ValueError,ZeroDivisionError,OverflowError):
                    status="BLOCKED_UNIT_VALUE_OR_INPUT_STRUCTURE"
            outcomes.append({"value_id":v["value_id"],"rule_id":rid,
                             "input_links":len(group[v["value_id"]]),"status":status,
                             "source_extraction_reproduced":"NOT_TESTED"})
        output=args.output_dir.expanduser()
        output.mkdir(parents=True,exist_ok=True)
        csv_path=output/"REMAINING_17_ARITHMETIC_LOCAL.csv"
        with csv_path.open("w",encoding="utf-8-sig",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=list(outcomes[0]))
            writer.writeheader()
            writer.writerows(outcomes)
        print("ES_K19G3_ARITHMETIC_COMPLETED")
        print("Values checked:",len(outcomes),"Rules checked:",len({x["rule_id"] for x in outcomes}))
        for rid in sorted({x["rule_id"] for x in outcomes}):
            counts=dict(sorted(Counter(x["status"] for x in outcomes if x["rule_id"]==rid).items()))
            print(rid,counts)
        print("TOTAL:",dict(sorted(Counter(x["status"] for x in outcomes).items())))
        print("Local report:",csv_path)
        print("All full source-data re-extraction / implementation reruns remain NOT_TESTED.")
    finally:
        con.close()

if __name__=="__main__":
    main()
