-- LIT-KC Design_02 v0.1, PROPOSAL ONLY. Do not run against production SQLite.
PRAGMA foreign_keys=ON;
CREATE TABLE external_source_watch (
 watch_id TEXT PRIMARY KEY, source_id TEXT NOT NULL, source_uri TEXT NOT NULL,
 watch_enabled INTEGER NOT NULL DEFAULT 0 CHECK(watch_enabled IN (0,1)),
 expected_period TEXT, relevant_indicator_ids_json TEXT NOT NULL,
 terms_status TEXT NOT NULL DEFAULT 'UNREVIEWED', last_checked_at TEXT,
 curator_status TEXT NOT NULL DEFAULT 'DRAFT', created_at TEXT NOT NULL
);
CREATE TABLE source_revision_candidate (
 revision_id TEXT PRIMARY KEY, watch_id TEXT NOT NULL REFERENCES external_source_watch(watch_id),
 published_at TEXT, retrieved_at TEXT NOT NULL, source_version TEXT,
 observed_sha256 TEXT, change_class TEXT NOT NULL CHECK(change_class IN
 ('UNCHANGED','METADATA_ONLY','NUMERIC','METHOD','SCOPE','UNKNOWN')),
 review_state TEXT NOT NULL DEFAULT 'PENDING',
 evidence_ref TEXT, UNIQUE(watch_id,source_version,observed_sha256)
);
CREATE TABLE kc_trigger_event (
 event_id TEXT PRIMARY KEY, source_kind TEXT NOT NULL CHECK(source_kind IN
 ('OWNER','EXTERNAL','SYSTEM')),
 change_kind TEXT NOT NULL, source_revision_id TEXT REFERENCES source_revision_candidate(revision_id),
 owner_request_ref TEXT, system_alert_ref TEXT, detected_at TEXT NOT NULL,
 footprint_ref TEXT, state TEXT NOT NULL DEFAULT 'DETECTED',
 CHECK((source_kind!='EXTERNAL') OR source_revision_id IS NOT NULL)
);
CREATE TABLE kc_dependency_edge (
 edge_id TEXT PRIMARY KEY, parent_kind TEXT NOT NULL, parent_id TEXT NOT NULL,
 child_kind TEXT NOT NULL, child_id TEXT NOT NULL,
 change_kind TEXT NOT NULL, scope_rule_id TEXT, model_version TEXT,
 UNIQUE(parent_kind,parent_id,child_kind,child_id,change_kind)
);
CREATE TABLE kc_impact_plan (
 plan_id TEXT PRIMARY KEY, event_id TEXT NOT NULL REFERENCES kc_trigger_event(event_id),
 scope_ref TEXT, affected_nodes_json TEXT NOT NULL, reuse_nodes_json TEXT NOT NULL,
 requires_diagnostic INTEGER NOT NULL CHECK(requires_diagnostic IN(0,1)),
 state TEXT NOT NULL CHECK(state IN ('REUSE','REVIEW','DIAGNOSTIC','HOLD')),
 reason TEXT NOT NULL, input_fingerprint TEXT
);
CREATE TABLE kc_decision (
 decision_id TEXT PRIMARY KEY, plan_id TEXT NOT NULL REFERENCES kc_impact_plan(plan_id),
 authority_ref TEXT NOT NULL, decision_state TEXT NOT NULL CHECK(decision_state IN
 ('APPROVE_DIAGNOSTIC','ADOPT','REJECT','HOLD')),
 evidence_ref TEXT, decided_at TEXT NOT NULL, rationale TEXT NOT NULL
);
CREATE TABLE kc_run_request (
 run_request_id TEXT PRIMARY KEY, plan_id TEXT NOT NULL REFERENCES kc_impact_plan(plan_id),
 execution_mode TEXT NOT NULL CHECK(execution_mode IN('DIAGNOSTIC','FORMAL')),
 decision_id TEXT REFERENCES kc_decision(decision_id), result_run_id TEXT,
 state TEXT NOT NULL CHECK(state IN ('REQUESTED','EXECUTED','HOLD')),
 CHECK(execution_mode!='FORMAL' OR decision_id IS NOT NULL)
);
CREATE INDEX idx_revision_watch ON source_revision_candidate(watch_id);
CREATE INDEX idx_trigger_revision ON kc_trigger_event(source_revision_id);
CREATE INDEX idx_edge_parent ON kc_dependency_edge(parent_kind,parent_id);
CREATE INDEX idx_plan_event ON kc_impact_plan(event_id);