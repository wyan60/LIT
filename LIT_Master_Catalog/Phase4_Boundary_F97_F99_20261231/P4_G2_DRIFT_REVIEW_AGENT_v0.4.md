# P4-G2 v0.4 — Source Drift to Knowledge Proposal Review Queue

2026-12-31 / detached executable candidate / science HOLD / source access HOLD

## Actual run
Reused verified v0.2 official Web source, evidence, question, decision and proposal CSV and v0.3 actual failed-live-fetch log (4 source ACCESS_HOLD). Implemented `drift_review_agent.py`, which joins source retrieval state and 8 evidence assertions to the existing 10 Knowledge Proposals, generates `DRIFT_EVIDENCE_AUDIT.csv` (8 records) and `PROPOSAL_REVIEW_QUEUE.csv` (10 records).

The candidate differentiates ACCESS_HOLD, NO_SOURCE_BYTES, TEXT_DIFFERENCE_REVIEW, PAGE_CHANGED_REVIEW, TEXT_PRESENT_NEEDS_HUMAN_REVIEW and SOURCE_CAPTURED_NO_FIELD_CONFIRMATION. **Literal presence or page SHA changes do not prove that the corresponding claim or time-scoped quantity is valid.** All proposals remain NOT_ADOPTED / NO_PROMOTION.

## Verification
- 9 actual Python unit tests PASS: real parent inaccessible-state, review queue integrity, no promotion, simulated source change, simulated present/missing literal, no source state and evidence reference checks.
- The change/presence tests use synthetic injected retrieval states **only as test fixtures**. No autonomous live Web retrieval in v0.4; actual live source fetch remains 0/4 and prior source access statuses were preserved.
- Input and output code/CSV, tests and logs, self-contained illustrated HTML with inline original SVG, PDF and MD plus SHA manifest were packaged. PDF was rendered and inspected. ZIP member SHA and CRC PASS.

## Preservation and archive
`LIT-P4-G2_Review_Drift_Agent_v0.4_20261231_PRIVATE.zip`, 18,854 bytes, SHA256 `1e8aa08fee3e0d853e8f0bb966ea75a5847c9d8c186aa5e847e50e9a296e4323`.
Saved to Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file ID `1VtzF2DLvuzTUkFkA31BzDPPvWdyyPcAo`. Drive re-materialization, bytewise comparison and SHA256 PASS.
Original Phase3 RC8, Knowledge Core, original coefficient DB and the 216 scientific HOLD reviews were not modified.

## Status and next technical work
**Tests PASS, packaging and Drive archive PASS, autonomous real retrieval HOLD, scientific approval HOLD, GUI integration HOLD.** Future research should add actual network-capable source snapshots when available, trace reviewer judgments and use independent labeled cases to measure false matches and abstentions. Lack of original PDF or remote HTML does not stop other independent research.

Parent [P4-G2 issue #73](https://github.com/wyan60/LIT/issues/73).
