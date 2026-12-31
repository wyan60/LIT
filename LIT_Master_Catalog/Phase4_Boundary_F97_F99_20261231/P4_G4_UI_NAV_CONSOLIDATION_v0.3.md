# P4-G4 UI / Navigation Consolidation v0.3 — 2026-12-31

**Status:** NON_DESTRUCTIVE_TECHNICAL_HTTP_PASS / DRIVE_BINARY_READBACK_PASS / MAC_GUI_HOLD / SCIENCE_HOLD / NOT_RELEASED.

## Approved design
Keep three primary Explorers: Landscape Intelligence, Ecosystem Services, Local Intelligence. Treat Knowledge Dashboard, Graph and Knowledge Boundary Agent as cross-cutting functions rather than a fourth Explorer. Retain all scientific detail and 216 science HOLD items. Improve distance between graph node search and visualization as one consolidated UI adjustment.

## Implemented actual derived candidate
- Uses original F91–F95 parent ZIP SHA256 `14b7c120590f3fab5c3c07426770b8dec6cd8f334fdf87396c26cdc8b8cb3953`, checked at build and by the original server's `verify()` on launch. Frozen Phase3 RC8 inside remains unmodified.
- New read-only `/phase4/launch.html`: three primary Explorer entries and shared Knowledge links.
- New `/phase4/shell.html`: persistent same-origin top navigation across the original AE/ES/LI and derived Dashboard/Graph, via iframe routes. It does **not** infer cross-Explorer entity, geometry, or indicator IDs, and does not mutate the embedded legacy app.
- Graph search appears immediately above the graph instead of separated by selected-node detail; detail remains below. Registered nodes and relations unchanged. Direct/dashboard links remain.
- Both parent ZIP and new derived G4 ZIP are pinned by SHA; the original F91 server serves existing pages, with an additive G4 route.

## Executed checks
- Original F91/RC8 integrity `single_port.py --verify-only`: PASS.
- Same-port HTTP 200: 10 endpoints covering launch, shell, graph, dashboard, graph data, AE/ES/LI and styles: PASS.
- Disallowed phase4 path and unknown asset HTTP 404: 2/2 PASS.
- Nested ZIP and distributable ZIP CRC and member SHA manifest PASS.
- PDF technical report was rendered, page visually inspected; standalone illustrated report HTML has an SVG diagram embedded directly and original SVG retained separately.
- Playwright attempt for localhost browser navigation returned `net::ERR_BLOCKED_BY_ADMINISTRATOR`. **Actual Mac navigation/iframe behavior and map interactions are NOT tested**, and must not be called GUI PASS. Existing prior v0.2 single-port Mac launch/link acceptance remains valid for v0.2 only.

## Archive
`LIT-P4-G4_UI_Consolidated_v0.3_20261231_PRIVATE.zip`, 79,006,718 bytes; SHA256 `3e8b89e59a780823bb78b1acda6453427c780ed77b1acde13e9476557f39d353`.
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file ID `1soz98JaS88flok6CtPIzd8l8a0wL7leD`; uploaded, materialized and compared byte-for-byte: PASS. Full read-only code, two pinned parent ZIPs, test script, acceptance log, figure SVG, self-contained HTML/MD/PDF, SHA manifest included.

## Mac acceptance
Expand into a **new** directory. Run `shasum -a 256 -c SHA256SUMS.txt`, `bash START_G4_SINGLE_PORT.command`. Port **18816**; `/phase4/launch.html` is default and `/phase4/shell.html` is the persistent navigation shell. Confirm AE, ES, LI, Dashboard, Graph and Boundary all render in the iframe and remain navigable; test both direct graph and shell, search/graph placement and map interaction. Stop before formal freeze/release or authoritative science adoption.

Source parent [Issue #75](https://github.com/wyan60/LIT/issues/75). No independent background Agent was launched; this was direct local execution, packaging and validation.
