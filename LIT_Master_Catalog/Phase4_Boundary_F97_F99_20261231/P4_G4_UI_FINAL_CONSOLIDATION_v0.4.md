# P4-G4 v0.4 — 統合起動・キャッチコピー・共通ヘッダーと戻り経路の整理

2026-12-31 / **NON-DESTRUCTIVE TECHNICAL HTTP PASS / DRIVE_BINARY_READBACK_PASS / MAC_GUI_HOLD / SCIENCE_HOLD / NOT_RELEASED**

## Scope and user acceptance basis
Research lead had accepted G4 v0.3.1 unified AE/ES/LI, Dashboard and Knowledge Graph links on Mac. Requested *one consolidated UI pass* covering: (1) distinctive but coordinated catchphrases, (2) multiple Workbench launch screens, (3) inconsistent embedded tool headers and (4) inconsistent return targets. This version is a new derived candidate; **not** the previously Mac-accepted v0.3.1, and must not inherit its new GUI acceptance.

## Implementation
Parent F91–F95 complete ZIP and G4 v0.3 UI ZIP are kept **byte unchanged**, and the existing F91 server strict `verify()` runs on start. Five names and catchphrases stored in `COPY_REGISTER.csv`:
- Landscape Intelligence Explorer — 景観の構造を読み解く。
- Ecosystem Services Explorer — 地域の恵みを根拠から評価する。
- Local Intelligence Explorer — 場所・活動・地域の知識をつなぐ。
- Knowledge Dashboard — 地域知識の全体像を俯瞰する。
- Knowledge Graph / Boundary Agent — 根拠をたどり、外部の知と照合する。

**Canonical homepage**: `/phase4/launch.html`. The alternative `/viewer/launch/index.html` route redirects **only in this derived server** (HTTP 302) to the canonical homepage; the underlying original file in the frozen parent ZIP is preserved. `/phase4/workbench.html` becomes a compatibility page linking to the canonical homepage. `ROUTE_REGISTER.csv` explicitly tracks one canonical start, all legacy routes and return targets.

**Shared header and return:** An outer, same-origin persistent UI shell provides unified Workbench naming, current section, `⌂ 統合トップ`, and `← 前の画面`, with a defined fallback to the canonical homepage. AE/ES/Dashboard/Graph are displayed in iframe using existing viewer routes. Local Intelligence retains source-side CSP `frame-ancestors 'none'`; it must open as a top-level page and return through normal browser Back. We **do not claim** that native inner headers, especially LI, have been restyled or embedded. No unauthorized CSP relaxation or live original HTML edits.

**Graph:** Search and visualization stay adjacent in G4 derived HTML, graph/scientific evidence remain read-only, exact existing nodes and relation edges unchanged. No forced cross-view matching of IDs or spatial zones.

The four derived HTML overlays (`launch.html`, `shell.html`, `graph.html`, `workbench.html`) have pinned SHA in the launcher; they are byte-checked on deployment and each server response. Original F91 source and RC8 unchanged. BUILD_SOURCE.py is included but its parent paths are those of this workspace; Mac users do not need it to run the archived package.

## Executed technical verification
- Original F91/RC8 integrity `single_port.py --verify-only`: PASS.
- Two parent nested ZIP CRC checks and exact source-byte preservation PASS.
- 10 positive same-port HTTP responses covering canonical top, shell, graph, dashboard, F91 launch redirect target, AE/ES/LI and graph data PASS.
- Old `/viewer/launch/index.html` -> canonical homepage HTTP 302, verified via followed URL.
- 2 negative HTTP path checks (unknown and traversal) 404 PASS.
- Original LI CSP `frame-ancestors 'none'` retained PASS.
- 5 copy records, one canonical route, common-return and Graph/selection contract, unauthorized-write guard: PASS.
- **25/25 recorded HTTP/static/negative checks PASS.** ZIP CRC and SHA256 manifest PASS. Japanese technical PDF rendered and visually inspected; self-contained illustrated HTML embeds its SVG inline and keeps the original SVG separately.
- Headless Chromium screenshot did not complete within environment limitations; new Mac GUI is **NOT YET ATTESTED**. C9/T1 full science operations not newly re-tested.

## Archive and provenance
`LIT-P4-G4_UI_Final_Consolidated_v0.4_20261231_PRIVATE.zip` 79,034,854 bytes, SHA256 `705e3d84bbb11b7baeab0ca32dd6a57c4ae5c0f682bff417ed889119da6f743f`. 19 included items: pinned original parent ZIPs, Python derived launcher and Mac command, four UI overlays, route/copy registries, test results, build source, single-file HTML/SVG/PDF/Markdown and manifest. The final ZIP intentionally excludes extracted runtime copies.

Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/` file ID `1ziGjVdcu33A9tvWIqQF8e_Whexr48LCf`. Actual upload -> direct re-materialization -> identical SHA256 and bytewise `cmp` **PASS**.

## Mac test / release gate
Extract into a fresh directory, `shasum -a 256 -c SHA256SUMS.txt`, `bash START_G4_SINGLE_PORT.command`. Port 18816. Inspect canonical top, catchphrases, cross-view return, graph search/selection, LI direct navigation and Browser Back. Old standalone server should not occupy 18816. **Only research lead may approve Mac GUI, formally release a Workbench or adopt coefficients.**

No changes to Phase3 RC8, original authoritative Knowledge Core, coefficient DB, 216 science HOLDs or historical unavailable series. Issue [#75](https://github.com/wyan60/LIT/issues/75).
