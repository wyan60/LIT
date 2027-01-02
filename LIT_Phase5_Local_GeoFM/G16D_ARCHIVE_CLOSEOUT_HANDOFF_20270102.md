# G16D source-safe archive closeout — execution record and next gate
Date: 2027-01-02
Status: PACKAGE_SCRIPT_TESTED_WITH_SYNTHETIC_FIXTURE / MAC_REAL_ARCHIVE_NOT_RUN

## Real results observed in director's Mac terminal
- `G16D_MODEL_INPUT_PASS 96 union centers; 32 exact overlapping cells; 0 inference`
- `G16D_TILE_OVERLAP_PASS 32 cells; 3 contexts; 0 training updates`
- Existing implementation stores private files at `~/LIT/LIT_Phase5_G16_Runs/G16C_20270102_143329_cd6c9900/restricted/G16D_derived_product_tile_v01/`: MODEL_INPUT_QA.json, INFERENCE_RESULT.json, TILE_OVERLAP_QA.csv, PRIVATE_INPUT_TILES.npz, PRIVATE_TILE_EMBEDDINGS.npz.
- Source-safe closeout runner `g16d_archive.py` generated as conversation artifact. Uses stdlib plus optional reportlab for PDF. Its simulated fixture test passes, but private Mac source files cannot be opened from connected tools. Never claim remote ARCHIVE_PASS before source readback and archive upload.
- This script checks G16D evidence before generating a versioned non-destructive `G16D_ARCHIVE_...` directory with aggregated CSV, self-contained SVG illustrated HTML, Japanese Markdown, optional PDF, manifest, SHA256SUMS, and CRC-checked public ZIP. It does not run model inference or training, and never packages raw coordinates/64D latents/checkpoints.
- PDF requires reportlab installed in the chosen Python environment; without it preserve PDF_MISSING and incomplete final archive state. Browser display of HTML and PDF rendering are distinct from hash/CRC checks.

## Research decision retained
Existing C11/G7 verified derived data fit for limited 10m tile parity testing. Do not reinstate source-native 20m pixel contributor reconstruction as a stop criterion. Preserve as nonblocking lineage limitation. G14 independent landscape boundary remains unavailable / accuracy NOT_TESTED.

## Gate
1. Director runs source-safe archive script from normal Mac terminal (no prior G16 re-execution).
2. Read actual six aggregate rows and report manifest, verify PDF/HTML visibility.
3. Use GitHub/Drive connectors to archive source-safe outputs and register new ASSET/LOCATION/AUDIT supplement; cross-read hashes and issue #80.
4. Scientific interpretation phase can proceed independently; no claim of landscape classification accuracy without independent reference.
