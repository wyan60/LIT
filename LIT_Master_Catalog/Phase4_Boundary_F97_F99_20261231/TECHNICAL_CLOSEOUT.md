# F97–F99-01 総括 — Boundary as an Interface for Knowledge Formation

**2026-12-31. Status:** technical candidate / Mac GUI user attested for F97–F98 and F99 interface; scientific acceptance HOLD; formal archive readback pending.

## Purpose
Knowledge boundaries are interfaces for geographic knowledge formation rather than only terminal graph nodes. Distinguish (1) spatial boundary and identity/geometry uncertainty, (2) semantic boundary across Entity/Claim/Evidence/Context, and (3) internal–external L3/L4 knowledge boundary.

## Observed implementation
- F97: read-only exploration of **5,301 nodes / 9,931 typed edges**. Exact registered IDs and scientific HOLD displayed. Mac user screenshots confirm search, selection and detail.
- F98 v0.1.2: derived Dashboard and 1-hop graph with registered relationships. Dashboard counts include 172 claims, 318 entities, 4,058 observations, 165 GIS assets, 36 series and 216 science HOLD items. Missing map assets in v0.1 corrected in v0.1.1, local link routing fixed in v0.1.2. User confirmed map region selection, navigation, claim/context graph and links.
- F99-01: Knowledge Boundary Agent **UI pilot** for 湘南慶育病院. Read-only boundary diagnosis, user-initiated external search links, Knowledge Proposal candidate display/export. Screenshot confirms interface and context/HOLD transfer. **No actual autonomous external retrieval, citation validation, source reconciliation or approved knowledge update yet.**

## Research interpretation
Global/Regional/Local can now be navigated through registered knowledge and explicit outward search boundary. A future bidirectional cycle will allow L3 questions to trigger L4 exploration and L4 evidence to generate provisional L3/L2 hypotheses, subject to human review. Search results alone are not confirmed scientific evidence.

## Preserve
Phase3 frozen RC8 unchanged; original F96/F97/F98 retained; NULL and 216 science gates HOLD; unavailable historical series not inferred; no formula/coefficients/AE–ES meaning automatically changed.

## Next: F99-02
1. Context-based search plan and exact source metadata.
2. Actual externally sourced candidate retrieval and source-date logging (user-authorized trigger).
3. Claim/evidence reconciliation: supports, contradicts, scope mismatch, time mismatch, insufficient evidence.
4. Knowledge Proposal with provenance, version, confidence limitations and missing data.
5. Researcher approval gate before any Knowledge Core adoption.
6. Detached tests incl. negative cases and preservation of original hashes.

## Evidence and verification
Local full 5-page PDF + illustrated HTML + MD + five Mac screenshots + original package SHA/ZIP CRC check in: `LIT_KC_BOUNDARY_F97_F99_Closeout_20261231_v1.zip`. Package SHA256: `9e0a2527fdd15346b642489a363c6b2c26e3cbfdde8229bfaa6399b67ca120a1`. This is a locally built closeout archive; **not evidence of GitHub/Drive binary archive preservation**.

Parent GitHub tasks: [F97 #67](https://github.com/wyan60/LIT/issues/67), [F99 #68](https://github.com/wyan60/LIT/issues/68). F98 graph label overlap and placement above search/history deferred to final UX iteration.
