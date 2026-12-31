# P4-G4 derived GUI candidate v0.1.1 — complete build source and acceptance boundaries

2026-12-31 / Non-destructive / Technical static checks PASS / Mac GUI HOLD / Science HOLD.

Parent detail: [P4-G4 v0.1 technical record](P4_G4_INTEGRATED_DERIVED_CANDIDATE_v0.1.md).

## v0.1.1 compared to v0.1
The prior package was preserved without alteration. Added `BUILD_SOURCE.py` and `README_RUN.md`, enabling source-level rebuild when the four pinned parent ZIPs and paths are provided. All GUI files and the G3 source data from v0.1 were retained. Build source uses absolute paths from this execution environment and requires changing those four parent paths/OUT in other environments; code inclusion is not a claim of out-of-the-box full environment reproduction.

## Artifact and verification
`LIT-P4-G4_Integrated_Workbench_Candidate_v0.1.1_20261231_PRIVATE.zip`, **255344 bytes**, SHA256 **e25455b8fd5c3c6395e6a3ff3946f5fc897f95bb140694963ccabd8b7742cb2a**, 26 ZIP members.
Four parents have CRC and SHA records. 18 static/unit assertions PASS including 5,301 existing nodes, 9,931 relations, 216 science holds, 11 Z03 PR04 regions, graph-first CSS, visible-neighbor selector, no auto adoption and JavaScript syntax. ZIP member SHA and CRC PASS.
Google Drive: `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file id `1nVzgxf5x0LfhLZ74g5Evj2W2PcAtLo_d`; uploaded and independently materialized, same SHA256 and actual binary `cmp` PASS.
Report HTML includes SVG inline, original SVG separately; PDF rasterized locally.

## GUI and science limitations
An attempted headless Chromium screenshot timed out; neither real Mac Dashboard nor dense RC07 graph nor old Workbench port handoff was accepted in this round. The original F99-01 and F98 screens were user-confirmed in prior rounds, but this does NOT attest to the new layout. Mac acceptance is pending.
v0.1.1 is a detached candidate served on localhost, **not a patch installed into the existing integrated F91–F95 Workbench**. Existing workbench server must remain running and its port configured on `workbench.html`.
No new geometric join, crop productivity, actual cultivation area, facility-level assessment, scientific coefficient adoption, formal RC8/KC changes or automatic evaluation. Science HOLD 216 remain.

## Suggested Mac test
Extract ZIP to a NEW directory, `cd` to extracted directory; `shasum -a 256 -c SHA256SUMS.txt`; `python3 -m http.server 18804 --bind 127.0.0.1`. Open `http://127.0.0.1:18804/dashboard.html` and `http://127.0.0.1:18804/graph.html?node=claim%7CEC014`. Confirm map+Z03 summary and graph-first, 8/12/18 controls and F99 boundary; verify old Workbench port via connector and return. Source/index and parent manifest inside package.

Final scientific acceptance / release only after explicit research lead gate.
