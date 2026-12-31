# F99-05/06 Geographic Evidence Reasoning Agent — actual execution record

**2026-12-31** / version v0.1.1 / DETACHED TECHNICAL CANDIDATE / SCIENTIFIC HOLD

## Purpose
Translate the research lead's request into working evidence handling rather than merely structuring enterprise/facility databases. For each geographic question, establish matching entity, location support, period, quantitative unit, activity-vs-stock/flow meaning, denominator requirement, cited source bytes, and unresolved inference limitations.

## Implemented code
`evidence_agent.py` reads approved local UTF-8 TXT/MD/HTML/CSV/JSON exports; records SHA256 of input file bytes and source metadata; extracts labelled quantities with line snippets and offsets; runs deterministic application rules for entity/field, spatial and temporal support, unit, stock/capacity vs activity-flow and missing coefficient denominator; produces separated read-only JSON files `sources.json`, `observations.json`, `decisions.json`, `knowledge_proposals.json`. All proposals are `UNREVIEWED / NOT_ADOPTED` and require human scientific review.

**Actual run:** reused 10 structured F99-04 hospital observations (NOT fresh raw-Web document retrieval) → 9 rule assessments → 10 unadopted proposals; Python unittest 15/15 PASS. Negative tests include identity, units, geography, dates, undated record, stock-to-flow, missing coefficient denominator, missing field label, HTML removal, disallowed PDF, lack of automatic adoption, deterministic IDs.

## Preservation and artifacts
GitHub Issue [#71](https://github.com/wyan60/LIT/issues/71) is execution coordination / future F99-07–F99-10 backlog, not an autonomously running Agent.

- Original candidate ZIP v0.1 SHA256: `321c07af3735031ecb930b50c78ca2f437f068c1cca417e0bf475362dada70c0`.
- **Superseding complete package v0.1.1 including PDF original:** `LIT-KC-LI-001-F99-05_F99-06_v0.1.1_20261231_PRIVATE.zip`, SHA256 `0c29242ce689baa06095e7ad4b8e36951c3e02c02a2fbaae0c2e31cbd8a39069`. ZIP CRC & member manifest PASS; Google Drive export/readback same SHA and exact byte compare PASS.
- Stored: `/Google Drive/GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`; Drive folder provider id `1zEYlKpw5Vj6_hFY8YZcGz71Nmsmm-mfr`. The ZIP includes executable code, samples (explicitly labelled), observed source CSV, tests, result JSON, illustrated standalone HTML + SVG figure, Markdown and original PDF + SHA256 manifest.
- PDF provided separately on Drive for preview, but Google Drive transformed its bytes (original 3802 bytes; re-materialized 28763 bytes); therefore PDF byte-equivalence PASS applies only to the unmodified PDF retained **inside v0.1.1 ZIP**, not to the separately previewable PDF. PDF rendered and visually inspected locally.

## Limits / non-invasive boundaries
No actual autonomous Web crawling or PDF ingestion, no LLM source interpretation, no public source page snapshot, no plant-company cross-domain empirical test, no real Mac GUI attestation for this F99-05/06 version. Do not report any of those as PASS. No edits to frozen Phase3 RC8, existing Knowledge Core, authoritative coefficient DB, or 216 scientific HOLD review gates.

## Next run contract
F99-07: actual raw PDF/document input and versioned page-level source evidence.
F99-08: cross-domain plant/company records with explicit corporate-vs-plant support.
F99-09: human review queue and immutable proposal history; never auto-publish.
F99-10: illustrated consolidated technical report, Mac GUI package and formal archive acceptance.
Proceed without micro-approvals for non-destructive code/tests; stop at scientific adoption or production release.

**Classification:** TECHNICAL TEST PASS, DRIVE_BINARY_ARCHIVE_READBACK PASS, SCIENCE HOLD, MAC GUI HOLD, AUTONOMOUS_AGENT_NOT_RUN.
