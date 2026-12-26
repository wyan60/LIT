-- LIT-KC Design_03 v0.1; PROPOSAL; execute only on disposable/synthetic SQLite
PRAGMA foreign_keys=ON;
CREATE TABLE kc_variable (
 variable_id TEXT PRIMARY KEY, name TEXT NOT NULL, unit TEXT NOT NULL,
 dimension_role TEXT NOT NULL CHECK(dimension_role IN ('OBSERVATION','COEFFICIENT','AGGREGATE','CONTEXT')),
 time_basis TEXT, scale_ref TEXT, origin_asset_ref TEXT
);
CREATE TABLE kc_formula (
 formula_id TEXT NOT NULL, version TEXT NOT NULL,
 target_variable_id TEXT NOT NULL REFERENCES kc_variable(variable_id),
 expression_ref TEXT NOT NULL, family TEXT NOT NULL,
 status TEXT NOT NULL CHECK(status IN ('DRAFT','CANDIDATE','VALIDATED','ADOPTED','RETIRED')),
 output_unit TEXT NOT NULL, PRIMARY KEY(formula_id,version)
);
CREATE TABLE kc_formula_io (
 formula_id TEXT NOT NULL, version TEXT NOT NULL,
 variable_id TEXT NOT NULL REFERENCES kc_variable(variable_id),
 io_role TEXT NOT NULL CHECK(io_role IN ('INPUT','OUTPUT')),
 ordinal INTEGER NOT NULL, PRIMARY KEY(formula_id,version,variable_id,io_role),
 FOREIGN KEY(formula_id,version) REFERENCES kc_formula(formula_id,version)
);
CREATE TABLE kc_formula_applicability (
 applicability_id TEXT PRIMARY KEY, formula_id TEXT NOT NULL, version TEXT NOT NULL,
 indicator_ref TEXT NOT NULL, class_system TEXT, class_code TEXT,
 region_ref TEXT, time_from TEXT, time_to TEXT, denominator TEXT NOT NULL,
 priority INTEGER NOT NULL DEFAULT 0, approval_state TEXT NOT NULL DEFAULT 'HOLD',
 FOREIGN KEY(formula_id,version) REFERENCES kc_formula(formula_id,version)
);
CREATE TABLE kc_formula_asset_binding (
 binding_id TEXT PRIMARY KEY, formula_id TEXT NOT NULL, version TEXT NOT NULL,
 variable_id TEXT NOT NULL REFERENCES kc_variable(variable_id),
 asset_ref TEXT NOT NULL, asset_version TEXT NOT NULL, sha256 TEXT,
 grid_ref TEXT, observation_time TEXT, source_role TEXT NOT NULL DEFAULT 'DATA',
 FOREIGN KEY(formula_id,version) REFERENCES kc_formula(formula_id,version)
);
CREATE TABLE kc_model_dependency (
 parent_formula_id TEXT NOT NULL, parent_version TEXT NOT NULL,
 child_formula_id TEXT NOT NULL, child_version TEXT NOT NULL,
 relation_type TEXT NOT NULL CHECK(relation_type IN ('SUPPLIES_OUTPUT','CALIBRATES','VALIDATES')),
 PRIMARY KEY(parent_formula_id,parent_version,child_formula_id,child_version,relation_type),
 FOREIGN KEY(parent_formula_id,parent_version) REFERENCES kc_formula(formula_id,version),
 FOREIGN KEY(child_formula_id,child_version) REFERENCES kc_formula(formula_id,version)
);
CREATE TABLE kc_external_key_bridge (
 bridge_id TEXT PRIMARY KEY, kc_kind TEXT NOT NULL, kc_ref TEXT NOT NULL,
 external_registry TEXT NOT NULL, external_key TEXT NOT NULL,
 evidence_status TEXT NOT NULL CHECK(evidence_status IN ('DOCUMENTED','LIVE_VERIFIED','HOLD')),
 UNIQUE(kc_kind,kc_ref,external_registry,external_key)
);