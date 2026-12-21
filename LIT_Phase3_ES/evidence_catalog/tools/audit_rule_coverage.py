#!/usr/bin/env python3
"""ES-K19F2: read-only 18-rule / 45-value coverage and readiness crosswalk.

Outputs only registered IDs and metadata completeness, never formula bodies,
observation values, local implementation paths or restricted source data.
Do not interpret readiness as reproduction of scientific results.
"""
import argparse
import csv
import json
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "local_build" / "rule_coverage"

def state_json(s):
    if s is None or not str(s).strip():
        return "EMPTY"
    try:
        parsed = json.loads(s)
        return "VALID_JSON" if isinstance(parsed, (dict, list)) else "JSON_SCALAR"
    except (ValueError, TypeError):
        return "INVALID_JSON"

def populated(s):
    return "YES" if s is not None and str(s).strip() else "NO"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference-db", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=OUT)
    a = parser.parse_args()
    db = a.reference_db.expanduser().resolve()
    if not db.is_file() or db.name != "lit_coefficient_registry_v02.sqlite":
        parser.error("Use the original lit_coefficient_registry_v02.sqlite")
    con = sqlite3.connect("file:" + quote(str(db), safe="/") + "?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    try:
        tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not {"coefficient_values", "calculation_rules"} <= tables:
            parser.error("coefficient_values or calculation_rules missing")
        rule_columns = {r[1] for r in con.execute("PRAGMA table_info(calculation_rules)")}
        value_columns = {r[1] for r in con.execute("PRAGMA table_info(coefficient_values)")}
        needed_rule = {"rule_id", "coefficient_id", "formula", "input_spec_json",
                       "implementation_ref", "validation_spec_json", "rule_version"}
        if not needed_rule <= rule_columns or not {"value_id", "rule_id", "coefficient_id"} <= value_columns:
            parser.error("Unsupported DB schema")
        rules = [dict(r) for r in con.execute("SELECT * FROM calculation_rules ORDER BY rule_id")]
        values = [dict(r) for r in con.execute(
            "SELECT value_id, rule_id, coefficient_id FROM coefficient_values ORDER BY value_id")]
        if len(rules) != 18 or len(values) != 45:
            parser.error("Expected frozen 18 rules and 45 values")
        group = defaultdict(list)
        for value in values:
            group[value["rule_id"]].append(value)
        known = {r["rule_id"] for r in rules}
        unmatched = [x["value_id"] for x in values if x["rule_id"] not in known]
        if unmatched:
            parser.error("Missing referenced rule IDs for " + str(len(unmatched)) + " values")
        result = []
        for rule in rules:
            matching = group[rule["rule_id"]]
            result.append({
                "rule_id": rule["rule_id"],
                "coefficient_id": rule["coefficient_id"],
                "number_of_values": len(matching),
                "rule_version_registered": populated(rule["rule_version"]),
                "formula_registered": populated(rule["formula"]),
                "input_json": state_json(rule["input_spec_json"]),
                "implementation_ref_registered": populated(rule["implementation_ref"]),
                "validation_json": state_json(rule["validation_spec_json"]),
                "implementation_file_verified": "NOT_TESTED",
                "recalculation_result": "NOT_TESTED",
            })
        outdir = a.output_dir.expanduser()
        outdir.mkdir(parents=True, exist_ok=True)
        csv_path = outdir / "RULE_18_COVERAGE_LOCAL.csv"
        with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(result[0]))
            writer.writeheader()
            writer.writerows(result)
        summary = {
            "rule_count": len(rules),
            "value_count": len(values),
            "values_using_known_rules": len(values)-len(unmatched),
            "rules_with_values": sum(bool(row["number_of_values"]) for row in result),
            "rules_without_values": sum(not bool(row["number_of_values"]) for row in result),
            "values_by_readiness": {
                "has_implementation_ref": sum(x["number_of_values"] for x in result
                                              if x["implementation_ref_registered"] == "YES"),
                "has_validation_json": sum(x["number_of_values"] for x in result
                                           if x["validation_json"] == "VALID_JSON"),
                "has_input_json": sum(x["number_of_values"] for x in result
                                      if x["input_json"] == "VALID_JSON"),
            },
            "note": "Metadata-only mapping. No implementation file check or coefficient recalculation.",
        }
        summary_path = outdir / "RULE_COVERAGE_SUMMARY_LOCAL.json"
        summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        print("ES_K19F2_COMPLETED")
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        print("Local rule-level report:", csv_path)
        print("Local summary:", summary_path)
    finally:
        con.close()

if __name__ == "__main__":
    main()
