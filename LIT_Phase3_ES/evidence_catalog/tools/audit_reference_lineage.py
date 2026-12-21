#!/usr/bin/env python3
"""Read-only audit of the frozen LIT-ES reference SQLite against GitHub baseline.
Only writes local audit reports. No original database writes or source microdata exports.
"""
import argparse, csv, hashlib, json, math, sqlite3, sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "catalog" / "COEFFICIENT_VALUE_REGISTER_BASELINE.csv"
DEFAULT_OUT = ROOT / "local_build" / "lineage_audit"

EXPECTED_TABLES = (
    "coefficient_values", "coefficient_definitions", "calculation_rules",
    "coefficient_lineage", "source_observations", "source_artifacts", "data_sources",
    "applicability_rules",
)

def checksum(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def csv_rows(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def qident(name):
    return '"' + name.replace('"', '""') + '"'

def open_readonly(path):
    uri = "file:" + quote(str(path.resolve()), safe="/") + "?mode=ro"
    return sqlite3.connect(uri, uri=True)

def table_names(con):
    return {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}

def fields(con, table):
    return {r[1] for r in con.execute(f"PRAGMA table_info({qident(table)})")}

def get_rows(con, table, key, value):
    cols = fields(con, table)
    if key not in cols:
        return None
    con.row_factory = sqlite3.Row
    rows = con.execute(f"SELECT * FROM {qident(table)} WHERE {qident(key)} = ?", (value,)).fetchall()
    return [dict(r) for r in rows]

def match_text(left, right):
    if left is None and (right is None or right == ""):
        return "PASS"
    return "PASS" if str(left or "") == str(right or "") else "MISMATCH"

def match_float(left, right):
    if left is None or right in (None, ""):
        return "PASS" if left is None and right in (None, "") else "MISMATCH"
    try:
        x, y = float(left), float(right)
    except (TypeError, ValueError):
        return "MISMATCH"
    return "PASS" if math.isclose(x, y, rel_tol=1e-12, abs_tol=1e-10) else "MISMATCH"

def audit(reference, output):
    if not reference.is_file():
        raise FileNotFoundError(f"Reference SQLite not found: {reference}")
    source_rows = csv_rows(BASELINE)
    if len(source_rows) != 45 or len({x["value_id"] for x in source_rows}) != 45:
        raise ValueError("Expected exactly 45 unique baseline value IDs")
    if reference.resolve() == (ROOT / "local_build" / "lit_es_coefficient_catalog.sqlite").resolve():
        raise ValueError("Do not audit the generated catalog SQLite as the original release database.")
    con = open_readonly(reference)
    try:
        names = table_names(con)
        if "coefficient_values" not in names:
            raise ValueError("Reference DB lacks coefficient_values. Select original lit_coefficient_registry_v02.sqlite, not generated catalog SQLite.")
        value_columns = fields(con, "coefficient_values")
        required = {"value_id", "coefficient_id", "value"}
        if not required.issubset(value_columns):
            raise ValueError("Unsupported coefficient_values schema; found columns: " + ",".join(sorted(value_columns)))
        schema = {name: sorted(fields(con, name)) if name in names else None for name in EXPECTED_TABLES}
        results = []
        for item in source_rows:
            vid = item["value_id"]
            hits = get_rows(con, "coefficient_values", "value_id", vid)
            out = {
                "value_id": vid, "coefficient_id": item["coefficient_id"],
                "reference_row": "MISSING" if not hits else ("MULTIPLE" if len(hits) > 1 else "PASS"),
                "value_match": "NOT_CHECKED", "unit_match": "NOT_CHECKED",
                "status_match": "NOT_CHECKED", "rule_id_match": "NOT_CHECKED",
                "rule_exists": "NOT_CHECKED", "definition_exists": "NOT_CHECKED",
                "lineage_rows": "NOT_CHECKED", "observation_links": "NOT_CHECKED",
                "artifact_links": "NOT_CHECKED", "source_links": "NOT_CHECKED",
                "review": "PENDING",
            }
            if len(hits) == 1:
                row = hits[0]
                out["value_match"] = match_float(row["value"], item["value"])
                for col, key in (("unit","unit_match"), ("status","status_match"),("rule_id","rule_id_match")):
                    out[key] = match_text(row[col], item[col]) if col in value_columns else "SCHEMA_MISSING"
                if "coefficient_definitions" in names:
                    h = get_rows(con,"coefficient_definitions","coefficient_id",item["coefficient_id"])
                    out["definition_exists"] = "SCHEMA_MISSING" if h is None else ("PASS" if len(h)==1 else "MISSING_OR_DUPLICATE")
                else:
                    out["definition_exists"] = "TABLE_MISSING"
                if "calculation_rules" in names:
                    h = get_rows(con,"calculation_rules","rule_id",item["rule_id"])
                    out["rule_exists"] = "SCHEMA_MISSING" if h is None else ("PASS" if len(h)==1 else "MISSING_OR_DUPLICATE")
                else:
                    out["rule_exists"] = "TABLE_MISSING"

                if "coefficient_lineage" in names:
                    links = get_rows(con,"coefficient_lineage","value_id",vid)
                    if links is None:
                        out["lineage_rows"] = "SCHEMA_MISSING"
                    else:
                        out["lineage_rows"] = str(len(links))
                        if not links:
                            out["observation_links"] = "NO_LINEAGE"
                        elif "observation_id" not in fields(con,"coefficient_lineage"):
                            out["observation_links"] = "SCHEMA_MISSING"
                        elif "source_observations" not in names:
                            out["observation_links"] = "TABLE_MISSING"
                        else:
                            obs_resolved, obs_missing = [], 0
                            for link in links:
                                obs = get_rows(con,"source_observations","observation_id",link["observation_id"])
                                if obs is None or len(obs) != 1:
                                    obs_missing += 1
                                else:
                                    obs_resolved.append(obs[0])
                            out["observation_links"] = f"{len(obs_resolved)}/{len(links)}" if not obs_missing else f"INCOMPLETE:{len(obs_resolved)}/{len(links)}"
                            artifact_ids=[x.get("artifact_id") for x in obs_resolved]
                            if "artifact_id" not in fields(con,"source_observations"):
                                out["artifact_links"] = "SCHEMA_MISSING"
                            elif "source_artifacts" not in names:
                                out["artifact_links"] = "TABLE_MISSING"
                            else:
                                arts=[];missing=0
                                for aid in artifact_ids:
                                    a=get_rows(con,"source_artifacts","artifact_id",aid)
                                    if a is None or len(a)!=1: missing+=1
                                    else:arts.append(a[0])
                                out["artifact_links"] = f"{len(arts)}/{len(artifact_ids)}" if not missing else f"INCOMPLETE:{len(arts)}/{len(artifact_ids)}"
                                if "source_id" not in fields(con,"source_artifacts"):
                                    out["source_links"] = "SCHEMA_MISSING"
                                elif "data_sources" not in names:
                                    out["source_links"] = "TABLE_MISSING"
                                else:
                                    resolved=0
                                    for a in arts:
                                        v=get_rows(con,"data_sources","source_id",a.get("source_id"))
                                        resolved += int(v is not None and len(v)==1)
                                    out["source_links"]=f"{resolved}/{len(arts)}" if resolved==len(arts) and not missing else f"INCOMPLETE:{resolved}/{len(arts)}"
                else:
                    out["lineage_rows"] = "TABLE_MISSING"
                gates=["reference_row","value_match","unit_match","status_match","rule_id_match","rule_exists","definition_exists"]
                out["review"]="NUMERIC_AND_RULE_ID_PASS" if all(out[k]=="PASS" for k in gates) else "REVIEW_REQUIRED"
            results.append(out)
        output.mkdir(parents=True,exist_ok=True)
        csv_path=output/"BASELINE_45_LINEAGE_AUDIT_LOCAL.csv"
        with csv_path.open("w",encoding="utf-8-sig",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=list(results[0]))
            writer.writeheader();writer.writerows(results)
        stats={k:dict(Counter(x[k] for x in results)) for k in results[0] if k not in ("value_id","coefficient_id")}
        summary={
            "audit_time_utc":datetime.now(timezone.utc).isoformat(),
            "reference_sha256":checksum(reference),
            "catalog_csv_sha256":checksum(BASELINE),
            "rows":45,
            "schema":schema,
            "result_counts":stats,
            "assessment":"SCHEMA_AND_LINK_AUDIT_ONLY; scientific approval and reproducibility not established",
            "privacy":"LOCAL_ONLY; do not upload raw SQLite or unrestricted reports before disclosure review",
        }
        summary_path=output/"AUDIT_SUMMARY_LOCAL.json"
        summary_path.write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding="utf-8")
        print("AUDIT_COMPLETED")
        print("Reference SQLite SHA256:",summary["reference_sha256"])
        print("Numeric and rule ID status:",stats["review"])
        print("Lineage evidence:",stats["lineage_rows"])
        print("Report:",csv_path)
        print("Summary:",summary_path)
    finally:
        con.close()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference-db",type=Path,help="Exact path to original reference SQLite; never generated catalog SQLite")
    p.add_argument("--out",type=Path,default=DEFAULT_OUT)
    p.add_argument("--locate",action="store_true",help="Find likely SQLite reference databases under LIT project and Downloads (no changes)")
    args=p.parse_args()
    if args.locate:
        roots=[Path.home()/"LIT"/"LIT_Phase3_ES",Path.home()/"Downloads"]
        for root in roots:
            if not root.is_dir(): continue
            for path in root.rglob("lit_coefficient_registry_v02.sqlite"):
                if any(part in (".git","node_modules","local_build") for part in path.parts):continue
                print(path)
        return
    if not args.reference_db:
        p.error("--reference-db is required unless --locate is used")
    audit(args.reference_db.expanduser(),args.out.expanduser())

if __name__=="__main__":
    main()
