# F99-03 Geographic Evidence Reasoning — Technical Prototype

2026-12-31 / v0.1 / DETACHED_CANDIDATE / SCIENCE_HOLD

## Aim
Extend L3–L4 boundary reasoning beyond extracting enterprise/facility fields. A geographic question must resolve spatial support, year and reporting period, quantitative numerator/denominator, entity scope and evaluation purpose before an observation or coefficient is considered usable.

## Inputs
Actual prior F99-02 source/proposals: 5 source entries, 5 unadopted proposals; source JSON SHA256 `c0d26e4189ad0b6d34efca6ec32119d8e7baedba89d098a30e72de7345c137e4` should be independently checked against the package manifest before citation.

## Implemented test cases
1. Hospital function descriptions: descriptive support only.
2. Formal regional medical hub designation: documentary evidence insufficient.
3. Bed capacity: dated facility observation, not a consistent multi-year series.
4. Medical benefits, jobs, land price effects: causal estimate HOLD without comparison/outcomes.
5. Facility agriculture: no local primary output/area/crop data; coefficient HOLD.
6. Factory allocation: company consolidated figures not plant-level output; HOLD.

## Implementation
Read-only browser UI with source and proposed variable lists, external search links, temporal/spatial applicability, provenance, candidate JSON export. Rule-based deterministic evidence routing, **not** a live autonomous Web Agent. Original Knowledge Core, F98, F99-01 and Phase3 RC8 remain unchanged.

## Validation
Local archive `LIT-KC-LI-001-F99-03_v0.1_20261231_PRIVATE.zip` SHA256 `19d2b7fa150f77a1993f125592c42907dfcd29813e3b6b8ecbefd2c53d09607e`. 7 Python tests PASS, JavaScript syntax PASS, SHA manifest PASS, ZIP CRC PASS; illustrated HTML self-contained SVG. Mac browser acceptance PENDING; permanent GitHub/Drive binary archive readback PENDING.

## Next step
F99-04 actual source retrieval, versioned snapshots, field-specific evidence reconciliation and reviewer approval. Do not promote unverified proposal into an adopted formula or regional activity registry.

[Issue #70](https://github.com/wyan60/LIT/issues/70)
