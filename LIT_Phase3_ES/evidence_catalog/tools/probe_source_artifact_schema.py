#!/usr/bin/env python3
"""ES-K19D: read-only source artifact schema/coverage probe.

Run on the Mac holding the reference SQLite. This stage does NOT assert that
source files exist. Output only table columns and aggregate counts; no row data,
paths, URLs, confidential observations, or source identifiers.
"""
import argparse
import json
import sqlite3
from collections import Counter
from pathlib import Path
from urllib.parse import quote

TABLES = (
    "coefficient_lineage",
    "source_observations",
    "source_artifacts",
    "data_sources",
    "calculation_rules",
)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference-db", type=Path, required=True)
    args = parser.parse_args()
    p = args.reference_db.expanduser().resolve()
    if not p.is_file():
        parser.error("Reference SQLite does not exist")
    uri = "file:" + quote(str(p), safe="/") + "?mode=ro"
    con = sqlite3.connect(uri, uri=True)
    try:
        existing = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        report = {}
        for name in TABLES:
            if name not in existing:
                report[name] = {"state": "TABLE_MISSING"}
                continue
            cols = [r[1] for r in con.execute(f'PRAGMA table_info("{name}")')]
            count = con.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
            report[name] = {"state": "PRESENT", "rows": count, "columns": cols}
        print("ES-K19D SOURCE SCHEMA PROBE (no row data, file paths, or source IDs)")
        print(json.dumps(report, indent=2, ensure_ascii=False))
        print("RESULT: SCHEMA_OBSERVED; physical source files NOT_CHECKED")
    finally:
        con.close()

if __name__ == "__main__":
    main()
