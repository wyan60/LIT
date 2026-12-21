#!/usr/bin/env python3
"""ES-K19F4 guarded arithmetic check of the top two frozen coefficient rules.

Reads original reference SQLite (mode=ro). Computes from linked observation rows,
not from original external publications or geospatial selection code. Do NOT
interpret MATCH as independent reproduction of the full source-extraction workflow.
Never prints/export raw observations, formula details, or local source paths.
"""
import argparse
import csv
import math
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
from urllib.parse import quote

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"local_build"/"arithmetic_check"
LAND="RULE-EC-URBAN-L01-MEDIAN-V01"
PADDY="RULE-PR-PADDY-V01"

def number(x):
    if x is None or str(x).strip()=="":
        raise ValueError("missing observation value")
    z=float(x)
    if not math.isfinite(z):
        raise ValueError("nonfinite observation value")
    return z

def clean_unit(x):
    return str(x or "").strip().replace(" ","").replace("／","/").lower()

def price_jpy_m2(row, factor=None):
    u=clean_unit(row["observation_unit"])
    n=number(row["observation_value"])
    if u in {"jpy/m2","jpy/㎡","円/m2","円/㎡","yen/m2","yen/㎡"}:
        return n
    if u in {"thousandjpy/m2","千円/m2","千円/㎡","1000jpy/m2","1000円/m2"}:
        return n*1000
    if factor is not None and u in {"", "source_unit", "raw"}:
        return n*factor
    raise ValueError("unsupported land price unit; require source definition")

def yen(x):
    u=clean_unit(x["observation_unit"])
    n=number(x["observation_value"])
    if u in {"jpy","円","yen"}: return n
    if u in {"jpy/year","円/年","yen/year"}: return n
    if u in {"10million_jpy/year","10million_jpy/年"}: return n*10000000
    if u in {"1000jpy","千円","thousandjpy"}: return n*1000
    if u in {"10000jpy","万円"}: return n*10000
    if u in {"millionjpy","1000000jpy","百万円"}:return n*1000000
    if u in {"100millionjpy","100000000jpy","億円"}:return n*100000000
    raise ValueError("unsupported rice output unit")

def area_ha(x):
    u=clean_unit(x["observation_unit"])
    n=number(x["observation_value"])
    if u in {"ha","hectare","hectares","ヘクタール"}: return n
    if u in {"m2","㎡"}: return n/10000
    raise ValueError("unsupported paddy area unit")

def check_value(v, rows):
    rule=v["rule_id"]
    by_role=defaultdict(list)
    for row in rows:
        by_role[row["input_role"]].append(row)
    if rule == LAND:
        comparables = by_role["comparable_point"]
        factors = by_role["price_unit_definition"]
        if len(comparables)<3: return "BLOCKED_TOO_FEW_POINTS",len(comparables)
        # Same observation must not have repeated lineage links within one value.
        if len({r["observation_id"] for r in comparables})!=len(comparables):
            return "BLOCKED_DUPLICATE_INPUT",len(comparables)
        factor=None
        if factors:
            values={number(r["observation_value"]) for r in factors
                    if r["variable_name"]=="jpy_per_m2_factor"}
            if len(values)!=1 or next(iter(values))<=0:
                return "BLOCKED_AMBIGUOUS_FACTOR",len(comparables)
            factor=next(iter(values))
        if any(r["variable_name"]!="l01_price" for r in comparables):
            return "BLOCKED_UNKNOWN_VARIABLE",len(comparables)
        try:
            observed=median(price_jpy_m2(r,factor) for r in comparables)
        except (TypeError,ValueError):
            return "BLOCKED_UNIT_OR_VALUE",len(comparables)
    elif rule == PADDY:
        num=by_role["numerator"]
        den=by_role["denominator"]
        if len(num)!=1 or len(den)!=1:
            return "BLOCKED_INPUT_CARDINALITY",len(rows)
        if num[0]["variable_name"] not in {"rice_output","rice_output_raw"} or den[0]["variable_name"]!="paddy_area":
            return "BLOCKED_UNKNOWN_VARIABLE",len(rows)
        try:
            total=yen(num[0])
            hectares=area_ha(den[0])
            if hectares<=0:return "BLOCKED_NONPOSITIVE_AREA",len(rows)
            observed=total/(hectares*10000)
        except (ValueError,TypeError,ZeroDivisionError):
            return "BLOCKED_UNIT_OR_VALUE",len(rows)
    else:
        return "BLOCKED_UNKNOWN_RULE",len(rows)
    try:
        stored=number(v["value"])
    except (TypeError,ValueError):
        return "BLOCKED_STORED_VALUE",len(rows)
    # Exact table values may have small floating-point representation error.
    ok=math.isclose(observed,stored,rel_tol=1e-9,abs_tol=1e-8)
    return ("LINKED_ARITHMETIC_MATCH" if ok else "LINKED_ARITHMETIC_MISMATCH"),len(rows)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference-db",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,default=OUT)
    args=p.parse_args()
    db=args.reference_db.expanduser().resolve()
    if not db.is_file() or db.name!="lit_coefficient_registry_v02.sqlite":
        p.error("Original lit_coefficient_registry_v02.sqlite is required")
    con=sqlite3.connect("file:"+quote(str(db),safe="/")+"?mode=ro",uri=True)
    con.row_factory=sqlite3.Row
    try:
        vs=[dict(x) for x in con.execute(
            "SELECT value_id,rule_id,value,unit,reference_year FROM coefficient_values "
            "WHERE rule_id IN (?,?) ORDER BY rule_id,value_id",(LAND,PADDY))]
        if Counter(v["rule_id"] for v in vs)!={LAND:16,PADDY:12}:
            p.error("Frozen coefficient counts differ from F3")
        obs=[dict(x) for x in con.execute(
            "SELECT l.value_id,l.input_role,o.observation_id,o.variable_name,"
            "o.value AS observation_value,o.unit AS observation_unit "
            "FROM coefficient_lineage l "
            "JOIN source_observations o ON o.observation_id=l.observation_id "
            "JOIN coefficient_values v ON v.value_id=l.value_id "
            "WHERE v.rule_id IN (?,?)",(LAND,PADDY))]
        grouped=defaultdict(list)
        for x in obs:grouped[x["value_id"]].append(x)
        result=[]
        for v in vs:
            outcome,n=check_value(v,grouped[v["value_id"]])
            result.append({"value_id":v["value_id"],"rule_id":v["rule_id"],
                           "linked_inputs":n,"status":outcome,
                           "full_geospatial_or_external_source_rerun":"NOT_TESTED"})
        out=args.output_dir.expanduser()
        out.mkdir(parents=True,exist_ok=True)
        with (out/"TOP2_ARITHMETIC_AUDIT_LOCAL.csv").open("w",encoding="utf-8-sig",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=list(result[0]))
            writer.writeheader();writer.writerows(result)
        print("ES_K19F4_ARITHMETIC_COMPLETED")
        for rule in (LAND,PADDY):
            statuses=Counter(x["status"] for x in result if x["rule_id"]==rule)
            print(rule, dict(sorted(statuses.items())))
        print("Local report:",out/"TOP2_ARITHMETIC_AUDIT_LOCAL.csv")
        print("IMPORTANT: linked-input arithmetic is not independent reproduction of source selection or source documents.")
    finally:
        con.close()

if __name__=="__main__":
    main()
