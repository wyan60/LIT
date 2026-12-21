#!/usr/bin/env python3
"""ES-K19E: locally verify source_artifacts.file_path and sha256, read-only.

No files or databases are modified. Reports under local_build only. Terminal
prints aggregates (not source paths, document titles, hashes, or observations).
A URL is not evidence that a local copy exists.
"""
import argparse
import csv
import hashlib
import json
import re
import sqlite3
from collections import Counter
from pathlib import Path
from urllib.parse import quote, urlparse
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REPORT_DIR = ROOT / "local_build" / "source_file_audit"
HEX_SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")

def open_readonly(path):
    return sqlite3.connect("file:" + quote(str(path.resolve()), safe="/") + "?mode=ro", uri=True)

def sha256_file(path):
    hasher = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()

def candidate_paths(raw_path, roots, db_dir):
    raw_path = raw_path.strip()
    if not raw_path:
        return []
    if urlparse(raw_path).scheme in {"http", "https", "s3", "gs"}:
        return []
    expanded = Path(raw_path).expanduser()
    if expanded.is_absolute():
        return [expanded]
    bases = [db_dir, *roots]
    paths = []
    for base in bases:
        p = base / expanded
        if p not in paths:
            paths.append(p)
    return paths

def inspect(raw_path, expected_hash, roots, db_dir, max_size_bytes):
    if not (raw_path or "").strip():
        return "NO_FILE_PATH"
    paths = candidate_paths(raw_path, roots, db_dir)
    if not paths:
        return "REMOTE_OR_UNSUPPORTED_PATH"
    existing = [p for p in paths if p.is_file()]
    if not existing:
        return "FILE_NOT_FOUND"
    distinct = {str(p.resolve()): p for p in existing}
    if len(distinct) > 1:
        return "MULTIPLE_CANDIDATES"
    p = next(iter(distinct.values()))
    if p.stat().st_size > max_size_bytes:
        return "FILE_TOO_LARGE_NOT_HASHED"
    expected = (expected_hash or "").strip()
    if not expected:
        return "FILE_FOUND_HASH_NOT_REGISTERED"
    if not HEX_SHA256.fullmatch(expected):
        return "FILE_FOUND_INVALID_REGISTERED_HASH"
    try:
        actual = sha256_file(p)
    except (OSError, PermissionError):
        return "FILE_UNREADABLE"
    return "HASH_MATCH" if actual.lower() == expected.lower() else "HASH_MISMATCH"

def run(db_path, report_dir, roots, max_size_mb):
    if not db_path.is_file():
        raise FileNotFoundError("Reference DB not found")
    if not db_path.name == "lit_coefficient_registry_v02.sqlite":
        raise ValueError("Select original lit_coefficient_registry_v02.sqlite; no generated catalog DB")
    con = open_readonly(db_path)
    try:
        con.row_factory = sqlite3.Row
        required = {"source_artifacts", "coefficient_lineage", "source_observations"}
        existing = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not required <= existing:
            raise ValueError("Missing tables: " + ", ".join(sorted(required-existing)))
        art_cols = {r[1] for r in con.execute("PRAGMA table_info(source_artifacts)")}
        if not {"artifact_id", "file_path", "sha256"} <= art_cols:
            raise ValueError("Required source_artifacts columns missing")
        artifacts = [dict(r) for r in con.execute(
            "SELECT artifact_id, file_path, sha256 FROM source_artifacts ORDER BY artifact_id")]
        if len(artifacts) != 23:
            raise ValueError(f"Expected 23 artifacts for frozen reference DB, found {len(artifacts)}")
        linked = {r[0] for r in con.execute(
            "SELECT DISTINCT o.artifact_id FROM coefficient_lineage l "
            "JOIN source_observations o ON l.observation_id=o.observation_id "
            "WHERE o.artifact_id IS NOT NULL")}
        result_rows = []
        for r in artifacts:
            status = inspect(r["file_path"], r["sha256"], roots, db_path.parent,
                             max_size_mb * 1024 * 1024)
            result_rows.append({
                "artifact_id": r["artifact_id"],
                "in_45_lineage": "YES" if r["artifact_id"] in linked else "NO",
                "physical_file_status": status,
                "physical_file_verified": "YES" if status == "HASH_MATCH" else "NO",
            })
        if not linked <= {r["artifact_id"] for r in artifacts}:
            raise ValueError("Observed lineage contains missing source artifacts")
        report_dir.mkdir(parents=True, exist_ok=True)
        csv_path = report_dir / "ARTIFACT_PHYSICAL_AUDIT_LOCAL.csv"
        with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(result_rows[0]))
            writer.writeheader()
            writer.writerows(result_rows)
        summary = {
            "audit_time_utc": datetime.now(timezone.utc).isoformat(),
            "assessment": "LOCAL_PHYSICAL_FILE_ONLY; no scientific reproduction or independent source verification",
            "total_artifacts": len(artifacts),
            "linked_artifacts": sum(r["in_45_lineage"] == "YES" for r in result_rows),
            "unlinked_artifacts": sum(r["in_45_lineage"] == "NO" for r in result_rows),
            "status_counts": dict(sorted(Counter(r["physical_file_status"] for r in result_rows).items())),
            "linked_status_counts": dict(sorted(Counter(r["physical_file_status"] for r in result_rows if r["in_45_lineage"]=="YES").items())),
            "report_privacy": "LOCAL ONLY - no local filenames or file paths in console or this summary",
        }
        summary_path = report_dir / "ARTIFACT_AUDIT_SUMMARY_LOCAL.json"
        summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        print("ES_K19E_COMPLETED")
        print("Artifact count:", summary["total_artifacts"], "Linked:", summary["linked_artifacts"])
        print("Physical file statuses:", json.dumps(summary["status_counts"], ensure_ascii=False))
        print("Linked artifact statuses:", json.dumps(summary["linked_status_counts"], ensure_ascii=False))
        print("Local detail:", csv_path)
        print("Local summary:", summary_path)
        print("Physical file identity is NOT proof of coefficient reproducibility.")
    finally:
        con.close()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference-db", type=Path, required=True)
    parser.add_argument("--root", type=Path, action="append", default=[],
                        help="Additional root to resolve relative file_path entries; repeat as needed")
    parser.add_argument("--max-size-mb", type=int, default=512)
    parser.add_argument("--out", type=Path, default=DEFAULT_REPORT_DIR)
    args = parser.parse_args()
    if args.max_size_mb < 1:
        parser.error("--max-size-mb must be at least 1")
    roots = [Path.home() / "LIT" / "LIT_Phase3_ES",
             Path.home() / "LIT",
             Path.home() / "Downloads",
             *(p.expanduser() for p in args.root)]
    run(args.reference_db.expanduser(), args.out.expanduser(), roots, args.max_size_mb)

if __name__ == "__main__":
    main()
