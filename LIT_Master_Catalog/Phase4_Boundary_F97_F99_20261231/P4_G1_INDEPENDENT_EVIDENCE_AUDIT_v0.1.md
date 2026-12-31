# P4-G1 Independent Evidence Applicability Audit v0.1 — 2026-12-31

**Execution:** Actual local code, 15 checks PASS, Google Drive binary archive byte/readback PASS. Science HOLD; no autonomous agent run.

## Input and scope
Reused four source entries, ten facility/company observations, ten questions and old judgments from the previously archived F99-11–13 dataset. This run **did not retrieve fresh public Web sources or external PDF originals**. Publisher Web source details therefore retain prior review status; original PDF SHA remains NULL. Input ZIP SHA is documented inside the new package.

## Important new result
Old decision count: four CANDIDATE_MATCH_REVIEW_REQUIRED, six HOLD. Independent stricter applicability review: **two CONDITIONAL_MATCH_REVIEW_REQUIRED, eight HOLD**. In particular:
- Q01: a hospital brochure publication date (2024-06-01) is **not automatically the bed-capacity effective observation date**. Downgrade from candidate match to HOLD pending observation-date proof.
- Q08: a 2026 integrated report's publication year is not proof that the plant production-product function held throughout all of 2026. Downgrade to HOLD for exact time applicability.
- Q04: explicitly dated 2020-04 therapists, and Q06: FY2025-03 consolidated company revenue retain *candidate* matches subject to source validation and reviewer acceptance; they are NOT adopted knowledge.
- Corporate financial flow ≠ plant financial flow; bed capacity ≠ annual patient-days; denominator-free observations ≠ coefficients.

## Verification
15 named deterministic invariant and negative checks PASS, source and candidate referential integrity, no adoption or original-db writes. HTML contains fully inline SVG, with a separate original SVG figure. One-page Japanese PDF locally rendered/visually inspected. ZIP CRC and all members SHA manifest locally verified.

## Artifacts and location
- ZIP: `LIT-P4-G1_Evidence_Continuity_v0.1_20261231_PRIVATE.zip` (20,479 bytes).
- SHA256: `983bf19c4b592dc66d3086453a8d2c865419979cc38fbcc7ee575bbbe78cbfef`.
- Drive: `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file id `1Ef_WDzr-4Jx9eXYqZnznE95gtV0NKTx5`.
- Drive upload, direct materialization/readback, byte-for-byte comparison and SHA256 **PASS**.
- Package: `SOURCE_EVIDENCE_REGISTER.csv/json`, `CLAIM_APPLICABILITY_AUDIT.csv/json`, `TEST_LOG.json`, `REPRODUCE_AUDIT.py`, SVG, MD, standalone HTML, PDF, SHA manifest.

## Limitations / gates
This result shows rule-based audit behavior on previously indexed source statements; not an external extraction accuracy score or scientifically verified truth. There is no independent manual gold-standard annotation yet. Previous 216 scientific HOLD gates, Phase3 RC8, approved formulas and master Knowledge Core unchanged. Per-document source bytes H​OLD does not block other claims.

## Next non-blocking stage
P4-G1-02 independent labeled comparison set: choose 15–30 externally verifiable accessible HTML/API/CSV claims (plus negative cases) with explicit effective periods, scope, denominator and ground-truth reviewer annotations. Compute false matches, unsupported conversions, abstention rates, and measure evidence retrieval independently of application judgments. Do not mark A-level evidence when byte provenance unavailable.

Policy: [P4-G1 Evidence Continuity](P4_G1_EVIDENCE_CONTINUITY_POLICY_20261231.md). Tracking: [Issue #72](https://github.com/wyan60/LIT/issues/72).
