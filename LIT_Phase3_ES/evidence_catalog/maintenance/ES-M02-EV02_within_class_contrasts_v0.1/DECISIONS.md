# EV02 v0.1 decisions (2026-12-22 JST)
- Frozen A02/A04/A05/A07/A08 and H27 inputs, no evaluation recalculation. No 125m census use; hold all revisions until entire validation is reviewed.
- GH50/GH75 separate series; common polygons are not independent samples. Area-weighted P10/P50/P90 retain missing values; missing is not zero, zero denominator is not observed absence.
- Diagnostic selection fixed before analysis: each class-specific driver and two price comparisons; polygon area at least that class's 75th percentile; pair area ratio <=2, maximize difference among eligible pairs. 18 pairs; 32 distinct polygons. Deliberate contrasting cases, not probabilistic accuracy sample.
- H27 2015 uses the same inputs as calculations; not independent truth for the 2017 landscape. Separate spatial morphology, use, mixed composition, dates, coefficient/support and interpretation. Price unit unapproved; sales and shipments not value added.
- No case map, actual private numeric profiles, GIS or original sources published. Public methods, code, qualitative hypotheses only.
- 85 mechanical checks, 8 GIS/display checks, 32 exact WKB and CRS, 8 private figure originals visually inspected, embedded bytes and anchors checked. Real browser rendering not tested. Pandas performance warnings and GDAL future warning recorded in logs; no fatal run failures.
- 9 knowledge candidates, 32 independent-review slots NOT_PERFORMED. Neither scientific acceptance nor classifier revision approved.
