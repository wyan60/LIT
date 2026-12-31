# P4-G4 v0.4.3 — LIT-LIトップ画面の共通ヘッダー統合

2026-12-31 / DERIVED_UI_TEST_PASS / DRIVE_BINARY_READBACK_PASS / MAC_GUI_HOLD / SCIENCE_HOLD

## Research-lead observation and design boundary
The unified top and shell showed the approved Spatial Intelligence Workbench tagline and LIT-AE / LIT-ES / LIT-LI nomenclature, but the directly opened LIT-LI screen still showed its own white header. The reason is that the original Local Intelligence is served as a **top-level document** due to CSP `frame-ancestors 'none'`, not within the outer shell. Parent F91–F95/RC8 source must remain immutable.

User's design mock proposes a simpler top with unified platform positioning, three Explorer cards, a compact common knowledge section, and copyright/contact footer. Officially approved copy remains: “地域を読み解き、環境を評価し、未来を育てる。” / “Understanding Places · Evaluating Environments · Nurturing the Future”. The mock's literal “English” placeholder is not carried over. New copyright/contact details are treated as a separate proposal rather than automatically adopted.

## Implemented, non-destructive
- New derived `single_port.py` intercepts **only** GET `/li/` and `/li/index.html`. It reads verified `li-stage21/li/index.html`, substitutes the header **in the HTTP response only**, and adds the common navigation to Workbench top, LIT-AE, LIT-ES, LIT-LI, Dashboard and Graph. The original stored LI HTML, backend, JS, 36 series, 45 coefficient value records, 216 scientific HOLD gates, F91–F95 parent ZIP, RC8 and CSP are not modified.
- The LIT-LI remains top-level, not framed. The original backend-status DOM ID remains exactly once. Existing series selectors and detailed scientific panes remain present.
- The official three module launch labels and approved Japanese/English tagline in the existing unified top remain unchanged.

## Executed verification
- `single_port.py --verify-only` original F91/RC8 SHA/C9 contract PASS.
- Actual localhost HTTP 200: `/phase4/launch.html`, `/li/`, `/phase4/shell.html`, `/phase4/graph.html`, `/viewer/index.html`.
- `/li/` response includes the six navigation targets, one `backend-status`, and retains the original CSP `frame-ancestors 'none'`.
- New `single_port.py` Python syntax compilation PASS; member SHA256 manifest, ZIP CRC PASS.
- **Mac GUI rendering, scroll/layout and direct navigation remain NOT_TESTED**: user acceptance required. This is not a claim of formal release.

## Archive
`LIT-P4-G4_UI_Header_Consolidation_v0.4.3_20261231_PRIVATE.zip`: 79,037,608 bytes SHA256 `5796be23dc2735e2068e5759dafd75618602a29a28522ca38a7ef1e2556985d9`; 29 file members. Includes complete pinned parents, executable source and start command, display assets, SHA manifest, new self-contained HTML technical report, original SVG concept and README.
Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file id `1IuF_igv33D5aZndazc8Ge1DCdIXCfTZZ`. Actual upload, re-materialization, SHA256 and binary cmp PASS.

## Mac acceptance
Stop existing 18816 server, unzip new version in separate directory, verify SHA manifest, run `bash START_G4_SINGLE_PORT.command`. Open canonical `/phase4/launch.html`, click LIT-LI; confirm common dark header and nav without duplicated old white header, API indicator and series navigation still work; return home, AE/ES and Graph. Do not relax CSP or overwrite original viewer.

This is a non-destructive technical UI candidate only. Scientific adoption and 216 original HOLDs remain unchanged.
