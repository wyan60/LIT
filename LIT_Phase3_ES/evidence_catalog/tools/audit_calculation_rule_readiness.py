#!/usr/bin/env python3
"""ES-K19F1: read-only readiness audit of calculation rules, not recalculation.

Prints aggregate completeness and JSON validity only, never formula text,
implementation paths, input observations, or source details. Stores a local
rule-level report under gitignored local_build.
"""
import argparse, csv, json, sqlite3
from collections import Counter
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "local_build" / "rule_readiness"

def nonempty(v):
    return v is not None and str(v).strip() != ""

def json_status(v):
    if not nonempty(v):
        return "EMPTY"
    try:
        parsed = json.loads(v)
    except (ValueError, TypeError):
        return "INVALID_JSON"
    return "VALID_JSON" if isinstance(parsed, (dict, list)) else "JSON_SCALAR"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference-db", type=Path, required=True)
    args = parser.parse_args()
    p = args.reference_db.expanduser().resolve()
    if not p.is_file() or p.name != "lit_coefficient_registry_v02.sqlite":
        parser.error("Specify the original lit_coefficient_registry_v02.sqlite")
    con = sqlite3.connect("file:" + quote(str(p), safe="/") + "?mode=ro", uri=True)
    try:
        con.row_factory = sqlite3.Row
        required = {"rule_id", "coefficient_id", "rule_version", "formula",
                    "input_spec_json", "implementation_ref", "validation_spec_json", "status"}
        names = {r[1] for r in con.execute("PRAGMA table_info(calculation_rules)")}
        if not required <= names:
            parser.error("Missing columns in calculation_rules: " + repr(required - names))
        rows = [dict(x) for x in con.execute("SELECT * FROM calculation_rules ORDER BY rule_id")]
        if len(rows) != 18:
            parser.error("Expected 18 rules, found " + str(len(rows)))
        result = []
        for x in rows:
            result.append({
                "rule_id": x["rule_id"],
                "formula_registered": "YES" if nonempty(x["formula"]) else "NO",
                "input_spec": json_status(x["input_spec_json"]),
                "implementation_registered": "YES" if nonempty(x["implementation_ref"]) else "NO",
                "validation_spec": json_status(x["validation_spec_json"]),
                "version_registered": "YES" if nonempty(x["rule_version"]) else "NO",
                "status": str(x["status"] or "NOT_REGISTERED"),
                "reproduced": "NOT_TESTED",
            })
        OUT.mkdir(parents=True, exist_ok=True)
        dest = OUT / "RULE_18_READINESS_LOCAL.csv"
        with dest.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(result[0]))
            writer.writeheader()
            writer.writerows(result)
        summary = {
            "rules": len(result),
            "counts": {k: dict(sorted(Counter(x[k] for x in result).items()))
                       for k in result[0] if k != "rule_id"},
            "interpretation": "metadata only; no formula execution and no implementation reference file checked",
        }
        dest2 = OUT / "RULE_READINESS_SUMMARY_LOCAL.json"
        dest2.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        print("ES_K19F1_COMPLETED")
        for k in ["formula_registered", "input_spec", "implementation_registered",
                  "validation_spec", "version_registered", "reproduced"]:
            print(k + ":", json.dumps(summary["counts"][k], ensure_ascii=False))
        print("Local results:", dest)
        print("Local summary:", dest2)
    finally:
        con.close()

if __name__ == "__main__":
    main()
