-- LIT-KC Design_09 v0.1: candidate-only standalone lineage contract. DO NOT attach to original database for writes.
PRAGMA foreign_keys=ON;
CREATE TABLE evaluation_run (
 evaluation_run_id TEXT PRIMARY KEY, run_namespace TEXT NOT NULL CHECK(run_namespace='EVALUATION'),
 code_sha256 TEXT NOT NULL, config_sha256 TEXT NOT NULL, input_manifest_sha256 TEXT NOT NULL,
 output_snapshot_sha256 TEXT NOT NULL, run_status TEXT NOT NULL CHECK(run_status IN ('DOCUMENTED','REPLAY_VERIFIED','HOLD')),
 approval_status TEXT NOT NULL DEFAULT 'NOT_APPROVED'
);
CREATE TABLE evaluation_result (
 result_id TEXT PRIMARY KEY, evaluation_run_id TEXT NOT NULL REFERENCES evaluation_run(evaluation_run_id),
 series TEXT NOT NULL, unit_id TEXT NOT NULL, metric_key TEXT NOT NULL,
 output_snapshot_sha256 TEXT NOT NULL, UNIQUE(evaluation_run_id,series,unit_id,metric_key)
);
CREATE TABLE lineage_evidence (
 evidence_id TEXT PRIMARY KEY, evidence_asset_sha256 TEXT NOT NULL,
 evidence_locator TEXT NOT NULL, evidence_level TEXT NOT NULL CHECK(evidence_level IN ('STAGE','CONFIG_ID','RUN_MANIFEST','ROW_EXECUTION'))
);
CREATE TABLE result_dependency (
 result_id TEXT NOT NULL REFERENCES evaluation_result(result_id), relation_type TEXT NOT NULL CHECK(relation_type IN ('USES_COEFFICIENT','USES_RULE','USES_SET','USES_INPUT','PRODUCED_BY')),
 target_namespace TEXT NOT NULL, target_key TEXT NOT NULL, origin_snapshot_sha256 TEXT,
 evidence_id TEXT NOT NULL REFERENCES lineage_evidence(evidence_id),
 verification_status TEXT NOT NULL CHECK(verification_status IN ('CANDIDATE','DOCUMENTED','ROW_VERIFIED','HOLD')),
 PRIMARY KEY(result_id,relation_type,target_namespace,target_key,evidence_id)
);
CREATE INDEX dep_target_idx ON result_dependency(target_namespace,target_key);