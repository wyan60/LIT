#!/usr/bin/env python3
"""Build a standalone integrated LIT-ES coefficient catalog SQLite.
Does not alter or open the v1.0-rc1 reference DB.
Requires Python standard library only. Run from any directory.
"""
import argparse
import csv
import hashlib
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog"

SOURCES = {
    "indicator": CATALOG / "INDICATOR_CATALOG.csv",
    "baseline": CATALOG / "COEFFICIENT_VALUE_REGISTER_BASELINE.csv",
    "candidate": CATALOG / "COEFFICIENT_REGISTRY_K18U_RESEARCH_CANDIDATES.csv",
    "source": CATALOG / "SOURCE_REGISTER_BASELINE.csv",
}

def load_csv(file):
    with file.open(newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for data in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(data)
    return h.hexdigest()

def define_table(conn, name, rows, primary):
    columns = list(rows[0])
    if any(primary not in r or not r[primary] for r in rows):
        raise ValueError(f"{name}: missing primary key {primary}")
    if len({r[primary] for r in rows}) != len(rows):
        raise ValueError(f"{name}: duplicate keys")
    sql_columns = ", ".join(
        '"' + col.replace('"', '""') + '" TEXT' + (" PRIMARY KEY" if col == primary else "")
        for col in columns
    )
    conn.execute(f'CREATE TABLE "{name}" ({sql_columns})')
    quoted_columns = ", ".join('"' + c + '"' for c in columns)
    marks = ",".join("?" for _ in columns)
    conn.executemany(f'INSERT INTO "{name}" ({quoted_columns}) VALUES ({marks})',
        [[r[c] or None for c in columns] for r in rows])

def build(output):
    data = {name: load_csv(path) for name, path in SOURCES.items()}
    expected = {"indicator":12, "baseline":45, "candidate":249, "source":16}
    for table, count in expected.items():
        if len(data[table]) != count:
            raise ValueError(f"{table}: expected {count}, got {len(data[table])}")
    defs = {r["coefficient_id"]: r["item_id"] for r in data["indicator"]}
    missing = sorted({r["coefficient_id"] for r in data["baseline"]} - defs.keys())
    if missing:
        raise ValueError("Missing coefficient definitions for " + ", ".join(missing))
    sectors = {r["sector"] for r in data["candidate"]}
    if not sectors <= {"nonresidential", "residential_household", "residential_multiunit"}:
        raise ValueError("Unknown candidate sector: " + str(sectors))
    if not {"nonresidential", "residential_household", "residential_multiunit"} <= sectors:
        raise ValueError("Missing expected candidate sector: " + str(sectors))
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise FileExistsError("Refusing to replace existing database: " + str(output))
    with sqlite3.connect(output) as conn:
        conn.execute("PRAGMA foreign_keys=ON")
        define_table(conn, "indicators", data["indicator"], "item_id")
        define_table(conn, "baseline_values", data["baseline"], "value_id")
        define_table(conn, "research_candidates", data["candidate"], "coefficient_id")
        define_table(conn, "sources", data["source"], "source_id")
        conn.executescript("""
            CREATE INDEX baseline_coeff_index ON baseline_values(coefficient_id);
            CREATE INDEX candidate_use_index ON research_candidates(sector,use_label,area_class);
            CREATE VIEW baseline_with_indicators AS
              SELECT i.item_id, i.name_ja AS indicator_name, b.*
              FROM baseline_values b
              JOIN indicators i ON i.coefficient_id = b.coefficient_id;
            CREATE VIEW research_with_indicators AS
              SELECT CASE WHEN c.sector='nonresidential' THEN 'EN-04'
                          WHEN c.sector IN ('residential_household','residential_multiunit') THEN 'EN-03' END AS item_id,
                     c.* FROM research_candidates c;
            CREATE VIEW all_numeric_values AS
              SELECT i.item_id, b.coefficient_id AS record_id,
                     b.value_id AS stable_value_id, b.value AS central_value,
                     b.unit, b.reference_year AS benchmark_year,
                     b.status AS approval_status, 'baseline_sqlite_snapshot' AS record_group
              FROM baseline_values b JOIN indicators i
              ON i.coefficient_id=b.coefficient_id
              UNION ALL
              SELECT CASE WHEN c.sector IN ('residential_household','residential_multiunit') THEN 'EN-03' ELSE 'EN-04' END,
                     c.coefficient_id, c.coefficient_id,
                     c.median, c.unit, c.benchmark_year, c.status,
                     'K18u_research_candidate' FROM research_candidates c;
        """)
        conn.execute("CREATE TABLE catalog_manifest (key TEXT PRIMARY KEY,value TEXT NOT NULL)")
        meta = {"catalog_version":"2026-12-21",
                "baseline_release":"LIT-ES v1.0-rc1 read-only snapshot",
                "scientific_approval":"not inferred from database registration",
                "candidate_integration":"not automatically approved",
                **{f"sha256_{key}":digest(path) for key,path in SOURCES.items()}}
        conn.executemany("INSERT INTO catalog_manifest VALUES(?,?)",list(meta.items()))
        assert conn.execute("SELECT COUNT(*) FROM baseline_with_indicators").fetchone()[0]==45
        assert conn.execute("SELECT COUNT(*) FROM research_with_indicators").fetchone()[0]==249
        assert conn.execute("SELECT COUNT(*) FROM all_numeric_values").fetchone()[0]==294
        assert conn.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
    return meta

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,
        default=ROOT / "local_build" / "lit_es_coefficient_catalog.sqlite")
    args=parser.parse_args()
    result=build(args.output.expanduser())
    print(json.dumps({"status":"PASS","database":str(args.output),
        "indicator_count":12,"baseline_count":45,"research_candidate_count":249,
        "total_numeric_rows":294,"input_sha256":result},ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
