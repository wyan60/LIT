# P4-G4 v0.2 — Single-port derived Workbench runtime bridge

2026-12-31 / **TECHNICAL_RUNTIME_HTTP_PASS / DRIVE_BINARY_READBACK_PASS / MAC_GUI_HOLD / SCIENTIFIC_HOLD / NO_RELEASE**

## Scope and exact preserved parents
- Original, unmodified `LIT-KC-LI-001-F91-F95_v0.1_20261230_PRIVATE.zip` SHA256 `14b7c120590f3fab5c3c07426770b8dec6cd8f3340fdf87396c26cdc8b8cb3953`.
- Original, unmodified `LIT-P4-G4_Integrated_Workbench_Candidate_v0.1.2_20261231_PRIVATE.zip` SHA256 `8c7a96886b3bbe00ae0559b53699bf958d4d7bd68e5e5bb79ccb482dbdb7ef3b`.
- All frozen RC8 files and derived F91 manifest are verified by the *actual original F91 server verify routine*, prior to serving. Existing F91/RC8 contents are never overwritten.

## Implementation
A new independent launcher `single_port.py` uses the pinned full parent ZIP plus G4 v0.1.2 package, extracts both under a *new* runtime directory and starts a local-only server. Existing F91 `/viewer/*`, `/li/`, `/api` endpoints are delegated unchanged. An additive read-only `/phase4/*` route serves G4 Dashboard/Graph/Boundary candidate files, checks their bytes against the pinned G4 ZIP for each request, and denies invalid/unknown paths. Only a **derived sidecar** `/phase4/workbench.html` and `/phase4/launch.html` contain new same-origin links. The original F91 launcher, Viewer and RC8 archive remain unmodified.

This allows AE/ES/Local Intelligence/F99 Graph/G4 Dashboard from a *single* localhost port without manually starting old servers. However the original integrated launch page is unchanged; open the new `/phase4/launch.html` to access all five spaces.

## Actual acceptance
Executed the original server's strict `verify()` on extracted assets: PASS. Started the derived server on loopback port 18815 inside this session. HTTP 200 observed for:
- /phase4/launch.html
- /phase4/dashboard.html
- /phase4/graph.html
- /phase4/graph.json
- /phase4/workbench.html
- /viewer/launch/index.html
- /viewer/index.html
- /viewer/base/LIT-AE/index.html
- /li/

Rejected attempted /phase4/../viewer/index.html with HTTP 404; parent routes remained accessible. No writes to original data. Full F91 app scientific C9/T1 operations were **not exercised** in this integration; their behavior is still checked on Mac separately. No real Mac GUI visual acceptance of this new single-port candidate.

## Exact deliverables and permanent archival
`LIT-P4-G4_SINGLE_PORT_v0.2_20261231_PRIVATE.zip`, **79,007,613 bytes**, SHA256 **32085e3f7b96956f8df1b7d2193542754ea63d5d8e9dce3971a23f57698edf32**. Complete 11-member ZIP with two untouched nested original parent ZIPs, Python runtime bridge, Mac launcher, README, HTTP tests, independent SVG original and inline-SVG standalone HTML, Markdown/PDF, SHA256 manifest. PDF locally rasterized to a real screenshot for visual check; ZIP CRC and member hashes PASS.

Stored to Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/` ID `1qZH3WaMdvzR2ZkHnKRb5vgkDcwH_sMRS`. Uploaded and re-materialized to independent working directory; SHA256, size, bytewise equality and ZIP CRC **PASS**.

## Mac acceptance / unresolved gates
Mac extract into a new directory and run `bash START_G4_SINGLE_PORT.command`. The launcher waits for local HTTP startup before opening `http://127.0.0.1:18805/phase4/launch.html`. Chrome check: launch → AE/ES/LI → G4 Dashboard/Graph → back; confirm scientific details and available context. C9/T1 dependencies and interface usability are separate test gates. The prior G4 v0.1.2 graph/search distance UX issue is **intentionally deferred** to the joint final UI pass. No GUI screenshot/real scientific interaction was fabricated.

Scientific coefficients, authoritative Knowledge Core, frozen RC8 and 216 HOLD decisions unchanged. No completed autonomous agent claim and no public release.
