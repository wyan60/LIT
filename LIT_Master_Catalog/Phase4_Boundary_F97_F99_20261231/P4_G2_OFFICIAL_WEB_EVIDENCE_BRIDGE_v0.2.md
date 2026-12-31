# P4-G2 Official Web Evidence Bridge v0.2 — 2026-12-31

## Status
EXPLICIT_SESSION_WEB_VERIFICATION + DETERMINISTIC_REPLAY_PASS + DRIVE_BINARY_READBACK_PASS. SCIENCE HOLD, NO AUTONOMOUS AGENT, NO CANONICAL KNOWLEDGE WRITES.

## Sources examined (official online HTML, evidence acquisition level B)
- [S-HOSP-ABOUT 湘南慶育病院施設概要・沿革](https://keiiku.gr.jp/intro/about/): opening 2017-11, currently displayed 250 beds (effective start unknown), 2025-10 regional-care ward change to 50 beds, site area 30,579.20 m².
- [S-HOSP-FLOOR 同病院フロアガイド](https://keiiku.gr.jp/intro/floor/): current displayed floor capacities 50+50+50+100 beds; published effective start unknown.
- [S-MAX-PL マックス損益計算書](https://www.max-ltd.co.jp/about/ir/finance/pl.html): company consolidated annual sales 2025/3 = 91,839 million JPY; 2026/3 = 99,607 million JPY.
- [S-MAX-PLAN 同社中期経営計画](https://www.max-ltd.co.jp/about/ir/policy/plan.html): 2027/3 = 1,100 oku JPY **plan, not actual**.

Four URLs were browsed using ChatGPT's Web source tool in this execution, then curated into typed input. The packaged Python runner does NOT autonomously fetch Web pages; no HTML bytes/page hash or independent gold labels are archived. B means retrievable official online source, not scientific approval.

## Actual reproducible outcome
4 source records, 8 typed evidence assertions, 10 geographic questions:
- CONDITIONAL_PROVISIONAL 4 (2017 hospital opening, 2025-10 regional-care ward capacity, 2025/3 and 2026/3 consolidated revenues).
- ABSTAIN 6 (current 250 beds at precise date, backdated 2024 beds, annual patients from beds, consolidated company revenue allocated to one plant, 2027 plan treated as historical actual, geographic benefit inferred from site area).
- 10 Knowledge Proposals, all UNREVIEWED_NOT_ADOPTED; 10 next questions PROPOSED_NOT_EXECUTED.

Existing 230 and 250 bed source reports remain separate provisional observations, **not proved 20-bed growth**. No plant-level output or coefficient extrapolation.

## Code/test report and audit
Actual `web_evidence_bridge.py` executed, then rerun; CSV decisions/Proposals/next questions exact SHA match on replay. Named positive/negative gate assertions pass; unit/scope/variable/period, plan vs actual, stock vs flow enforced. Self-contained illustrated HTML with inline original SVG, MD, one-page Japanese PDF rendered and visually inspected; SHA256 manifest and ZIP CRC PASS.

## Archive and integrity
`LIT-P4-G2_Web_Evidence_Bridge_v0.2_20261231_PRIVATE.zip`, 14,511 bytes, SHA256 `11c1e046f534b794a1cdb6713118c76bd6451476b06350aa1875256abf4b3dfc`.
Drive path: `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, Drive file id `1im5OrWbFwAva-vi8SIviQo96JH_DuIUE`. Direct re-materialization, SHA256 and bytewise cmp PASS.

## Scientific and operational boundary
No new adopted knowledge, original RC8, L2 coefficient registry and 216 science HOLD unchanged. This is not proof of automatic L4 retrieval or independently measured source-extraction accuracy. Next focus is a bounded, allowlisted fetch adapter when access is possible; actual negative testing with source drift and conflict comparison, reviewer approval UI separated from promotion.
Tracking [P4-G2 Issue #73](https://github.com/wyan60/LIT/issues/73).
