# P4-G3 v0.5 — PR04地域分布の解釈可能性とEvidence Boundary

2026-12-31 / NON-DESTRUCTIVE TECHNICAL PASS / SCIENTIFIC CAUSAL AND COEFFICIENT APPROVAL HOLD

## Aim
Convert previously reconciled PR04 spatial candidate amounts into exact-ID, provenance-aware PAQT observations and separate verified relationships from unsupported geographic interpretations. Reuse v0.4 original-A03/A05 data crosscheck; no fresh geospatial processing.

## Reproducible inputs and results
Input was `LIT-P4-G3_ROI_Spatial_Sensitivity_v0.4_20261231_PRIVATE/PR04_SPATIAL_DISTRIBUTION.csv`, SHA256 `d7fae1754ccf8284823918452d1d988494443db74f08f8a71674a1066d1aef7de` (actual parent SHA also in output manifest). 11 Z03 areas with >0 GH-A/B proxy roof/building footprint sum **198824.28131445945 m²**. Top three Z03-7, Z03-8, Z03-13 occupy **65.8435826667%** of registered candidate proxy area; first three values = 56,060.84 / 48,498.86 / 26,353.33 m². No interpolation to actual cultivated area.

With a uniform PR04 diagnostic candidate coefficient 3070 JPY/m²/year, the monetary proxy in every Z03 is mechanically proportional to the same area. Hence **spatial differences in projected annual money reflect eligible proxy area, not measured local productivity variation**. All 3 coefficients generate identical share and ordering across Z03. Positive class16 only code 160; GH50/GH75 are alternative polygon partitions, not additive.

## Knowledge and evidence structure
- 11 `PAQT_SPATIAL_EVIDENCE.csv` records with exact Z03 ID, A03 source reference, spatial support, mixed time limitations, proxy m², technical verification, science HOLD.
- 8 `KNOWLEDGE_RELATION_CANDIDATES.csv` items:
  - technically supported: area concentration, fixed-coefficient proportionality, class 160 candidate, GH50/GH75 alternative aggregation.
  - **unverified hypotheses**: possible influence of road accessibility or land-use regime; not inferred as causal facts.
  - **scope limitation (not a data-acquisition task)**: actual facility-level cultivation/operation area, crop yields, and individual facility output lie outside the LIT evaluation scope. Do not treat them as required missing evidence or future data collection targets.
- 33 shadow comparison rows (11 Z03 × 3 formula candidates), clearly NOT_ADOPTED.
- 15 code-level consistency/negative tests PASS. Scientific inference validity and independent real ground-truth accuracy NOT evaluated.

## Artifact and actual preservation
`LIT-P4-G3_Explanation_Audit_v0.5_20261231_PRIVATE.zip` (13113 bytes), SHA256 `492130cc6139e7e115cfdbe2e0634e05c6c9e09e438c5511f6a6b37dc28b38eb`. ZIP member SHA and CRC PASS. Includes CSV tables, two original SVG figures embedded inside single-file HTML, Markdown, Japanese PDF (rendered and visually inspected), original parent input SHA, and test log. Source code for repeatable derivation `build_p4g3_v05.py` is available in this execution container but **not currently included in ZIP**; regeneration requires the pinned v0.4 CSV and script. This limits full external reproduction.

Google Drive: `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file ID `1yQ-eojnDR7JxeBwmW1L7HYQqXOCnrVeV`. Download/materialize and actual bytewise cmp/SHA256 PASS.

No original Phase3 RC8, authoritative Knowledge Core or coefficient DB mutation. Existing 216 scientific review HOLDs unchanged.

## Next step
Restrict subsequent work to **regional / landscape / land-use / Z03 aggregation**, using existing verified GIS area proxies and documented coefficient applicability. Examine geographic concentration and interpretation using existing spatial layers and regional/context evidence only; do not initiate facility-level growing-area, utilization, crop-yield, or production/output estimation or data collection. Keep proxy-area and scientific coefficient limitations explicit. No automatic promotion.
