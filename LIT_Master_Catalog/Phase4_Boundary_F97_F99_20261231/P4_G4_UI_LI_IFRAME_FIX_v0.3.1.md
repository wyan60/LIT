# P4-G4 UI v0.3.1 — Local Intelligence iframe integration bug fix

2026-12-31 / NON_DESTRUCTIVE_TEST_PASS / MAC_GUI_HOLD / SCIENCE_HOLD

## Bug and confirmed root cause
The v0.3 derived `/phase4/shell.html` loads every Explorer in an iframe. The original F91–F95 `/li/` route explicitly serves a restrictive Content-Security-Policy including **`frame-ancestors 'none'`**. This prevents embedding LI within any parent frame. The new integration, not the original Local Intelligence implementation, caused the interrupted/blank Local Intelligence UI.

## v0.3.1 non-destructive change
Only the derived `single_port.py` launcher is changed. The unified shell Local Intelligence button navigates the top-level window to `/li/` on the same host and port. The launch-page LI tile now links directly to `/li/`. A short message explains using the browser Back action to return to the shell. AE, ES, Dashboard and Graph stay as embedded views. **The original CSP is preserved and not relaxed**. The original F91–F95 ZIP, frozen RC8, authoritative Knowledge Core and 216 HOLDs remain unchanged. Prior v0.3 package is preserved.

## Actual verification
Original F91 server's `verify()` and parent ZIP integrity PASS. Seven HTTP 200 endpoints, including `/li/`, `/viewer/index.html`, `/viewer/base/LIT-AE/index.html`, `/phase4/launch.html`, `/phase4/shell.html`, Dashboard and Graph PASS. Original LI route CSP `frame-ancestors 'none'` verified unchanged. Derived shell contains top-level redirection, and new launch page direct LI link. Member SHA manifest and ZIP CRC PASS. **Mac GUI actual link-click acceptance is still pending.**

## Saved artifact
`LIT-P4-G4_UI_Consolidated_v0.3.1_20261231_PRIVATE.zip` 79,007,786 bytes, SHA256 `c420ffceda6c57fc7400e45eae40124d74039d908db3d087a4de3c3b1d9c8f9d`.
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file id `1CWRc3VTYDiFvfkYV3nMp3xmAgKAZByKZ`; upload/re-materialize and bytewise compare PASS.

## User acceptance path
Extract v0.3.1 into a **new** directory, run `shasum -a 256 -c SHA256SUMS.txt`, `bash START_G4_SINGLE_PORT.command` (18816). Open `/phase4/launch.html`; click Local Intelligence — should show independent original LI in the same browser tab, not inside the shell. Use browser Back to return, then test AE/ES, Dashboard and Graph as embedded views. This is an interim navigation fix, not the final coherent all-Explorer persistent-navigation UX.
