# A07 v0.1 decisions / failures
- Start from A03 existing rasters and CSV denominators. No EC, OCR, surface, GH, class, municipality or segmentation rerun.
- 2015 commercial source = annual wholesale and retail merchandise sales from 2016 census; industrial shipments = 4+ employees. H27 table 13 denominator pure commercial or heavy+light industry. No floor-area or additivity assumption.
- New municipal diagnostic candidate for four cities, not replacing A03 coefficients. Zero eligible area is not a missing coefficient. No cross-indicator total.
- First extract run failed ValueError parsing widely spaced industry city label; corrected to numeric portion. Final extraction verified against original text/area subtotal. Preserve failure, no overwrite of originals.
- PR03 three municipalities require independent municipal non-GH production evidence; do not substitute ROI GH ratio. EN03/04 pending. Formal scientific acceptance and independent validation pending.
- Browser launcher found but binary missing; HTML static embedded PNG and link equality only.
