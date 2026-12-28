# LIT-KC D1g Agent execution runbook v0.2 — 2026-12-28

Status: EXECUTION_PREPARED / REAL-ORIGINAL-AUDIT_HOLD. Issue #63 is the canonical task. This document defines continuous execution only up to the research-owner gate; it is not evidence of a completed agent run.

## Priorities and authority
- Read Master Catalog README and MANAGEMENT_POLICY once at startup; retrieve relevant ASSET/LOCATION/SCRIPT/RUN records selectively. Avoid unrelated full scans.
- REUSE existing `LIT-KC/Design_04/read_only_schema_audit.py`, its test, Design_03 contracts, Design_04 audit, Design_05 onward, and authoritative original Phase2/3 data. Check current repo and exact SHA before choosing a version.
- Continue from D1d exact-ID comparison and D1f 76 semantic candidates, rather than repeating their generation.
- Independently look up D1d/D1f artifacts by registered paths, then in Private Library, connected Space, Google Drive, and GitHub, using exact location and paginated directory access. Mac-only paths are ACCESS_HOLD until a readable backed-up copy is found, not NOT_FOUND.
- Existing preflight ZIP `LIT_KC_D1g_preflight_v0.1.zip`: SHA256 `e396040ca86a91d32bf148cc3a91fbefe04ec34c7d6019ebd34e0fe8171ef154`. Contains `d1g_relation_gate.py`, test and README; synthetic fixture PASS only.

## Autonomous phases
A. Inventory: list relevant existing artifacts, authoritatively determine the 76 candidate IDs, preserve source name/size/SHA/source timestamp; mark inaccessible files ACCESS_HOLD.
B. Evidence: inspect immutable offline copies of both SQLite originals with Design_04 read-only audit; do not open live WAL DB as immutable. Capture PRAGMA, quick_check, FK check, table/column/key mapping, and before/after SHA.
C. Relations: for each candidate inspect actual Rule/Value/Run joins and condition lineage; distinguish COMPUTATION_INPUT_PROVEN, APPLICABILITY_PROVEN, INTERPRETATION_REFERENCE, SEMANTIC_CANDIDATE_ONLY, UNRESOLVED_HOLD. Never treat cited SHA as actual byte verification. Verify scope/year/denominator/space/units.
D. Verification: account for exactly 76 candidate inputs or report actual count; test uniqueness, 36-series coverage, A05 unknown 108 historical ID fields, NOT_APPROVED/NULL, two-way joins, negative/ambiguity tests; report accessible vs inaccessible evidence.
E. Artifacts: CSV matrices, explicit status registers, versioned run manifest, scripts and settings, detailed Markdown, embedded-figure HTML and figure originals, previewable PDF where required, ZIP and SHA manifest. Retain raw code/data privately where necessary.
F. Preservation: create new version without overwriting existing artifact. Public-safe report/code to GitHub and verified GeoAI Platform Drive destination, read back bytes and hashes. Update Master Catalog locations, lineage, OPEN_ISSUES and AUDIT_LOG only for verified records. If either destination cannot be verified, mark ARCHIVE_HOLD.
G. Research gate: present count by relation class, evidentiary gaps, technical gate, scientific-review gate, archive gate, links and exact remaining actions. STOP before D2, formal DB changes, coefficient adoption or Viewer integration.

## Non-negotiable safeguards
- No scientific ADOPTED state from semantic linking.
- NDVI ~ PC2+PC5+PC10 remains intermediate/interpretive; not EN01 carbon coefficient.
- Old A05 historical Run/Value/Rule IDs remain NULL/HOLD where unproven; never fabricate.
- No writes to Phase2/Phase3 originals, frozen Viewer, or coefficient DB; no credentials or private assets in public repo.
- Absence, unlocated, permission-denied, disconnected, and byte-unverified statuses are separate.
- Do not report a completed archive until both write and re-read verification succeed.

## Current state
The preflight package has a synthetic pass and a recorded ZIP SHA. The original D1f candidate CSV and Mac DB bytes were not present in the active container as of this runbook; actual source joins and scientific outcomes remain HOLD. 
