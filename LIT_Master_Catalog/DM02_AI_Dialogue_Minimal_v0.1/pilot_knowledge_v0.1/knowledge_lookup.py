"""DM02 Pilot B — read-only, allowlisted Knowledge Core lookup.
No AI call, writes, arbitrary SQL, full-text inference, or auto-promotion.
Python 3.12+ standard library only.
"""
import json
from contextlib import closing
import sqlite3
from pathlib import Path

SCHEMA = "lit.dialogue.knowledge-result.v0.1"
LEVELS = {"major": "Major5", "small": "Small10", "fine": "Fine15"}
_ALLOWED = frozenset(["class_dictionary", "indicator_dictionary",
                     "class_indicator_candidate", "source_document"])

def _open_existing(path):
    p = Path(path).resolve(strict=True)
    if not p.is_file() or p.suffix.lower() not in {".sqlite", ".db", ".sqlite3"}:
        raise ValueError("Existing SQLite file required")
    # Read-only URI, including file path with spaces/non-ASCII.
    return sqlite3.connect(p.as_uri() + "?mode=ro", uri=True)

def _assert_schema(conn):
    names = {r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}
    if not _ALLOWED.issubset(names):
        raise ValueError("Expected Phase2 Knowledge Core tables missing")

def lookup(context, db_path, max_indicators=8):
    """Return only recorded dictionary definitions and explicit unverified status."""
    if not isinstance(context, dict) or context.get("schema") != "lit.dialogue.context.v0.1":
        raise ValueError("Unsupported dialogue context")
    if context.get("status") != "selected":
        raise ValueError("No selected valid cell")
    if context.get("site_id") != "fujisawa":
        raise ValueError("Pilot supports Fujisawa only")
    a = context.get("selection", {}).get("attributes", {})
    if a.get("classification_valid") != 1:
        raise ValueError("Classification mask invalid")
    if not isinstance(max_indicators, int) or isinstance(max_indicators, bool) or not 1 <= max_indicators <= 20:
        raise ValueError("Invalid bounded result limit")
    for level, band in LEVELS.items():
        if type(a.get(band)) is not int:
            raise ValueError("Class code missing: " + band)

    with closing(_open_existing(db_path)) as db:
        db.row_factory = sqlite3.Row
        _assert_schema(db)
        db.execute("PRAGMA query_only=ON")
        definitions = []
        for level, band in LEVELS.items():
            r = db.execute(
                "SELECT level,class_id,parent_level,parent_id,label,"
                "classification_version,legend_version FROM class_dictionary "
                "WHERE level=? AND class_id=?",
                (level, a[band])).fetchone()
            if r is None:
                raise ValueError("Class code not registered: " + level)
            definitions.append(dict(r))
        # Narrow pilot: show verified registry metadata, not all 85 values.
        metrics = [dict(r) for r in db.execute(
            "SELECT metric_id,family,label,unit,reference_period,"
            "source_definition_status,execution_status FROM indicator_dictionary "
            "ORDER BY metric_index LIMIT ?", (max_indicators,))]
        candidates = [dict(r) for r in db.execute(
            "SELECT metric_id,status FROM class_indicator_candidate "
            "WHERE level='fine' AND class_id=? ORDER BY metric_id LIMIT ?",
            (a["Fine15"], max_indicators))]
        source_count = db.execute("SELECT count(*) FROM source_document").fetchone()[0]
    return {
        "schema": SCHEMA,
        "selection_ref": {
            "site_id": context["site_id"], "grid": context.get("grid"),
            "classification_version": context.get("classification_version"),
            "z03": a.get("Z03")},
        "classification": definitions,
        "indicator_definitions": metrics,
        "candidate_links": candidates,
        "source_document_count": source_count,
        "status": "registry_lookup_only",
        "knowledge_claim_status": "no_inference_or_scientific_approval",
        "caveat": "Raster class != confirmed land use or greenhouse function",
        "persist": False
    }

def lookup_json(context_json, db_path):
    return json.dumps(lookup(json.loads(context_json), db_path),
                      ensure_ascii=False, sort_keys=True)
