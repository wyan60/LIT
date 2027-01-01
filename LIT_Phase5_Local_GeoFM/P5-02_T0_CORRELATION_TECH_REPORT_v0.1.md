# P5-02 T0 Physical13 共通有効セル相関・入力冗長性診断 v0.1
Run: P5-01-RUN-20270101-T0CORR02
Date: 2027-01-01
Input: C11_Terrain_Physical13_Final10m.tif, source SHA256 5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812, EPSG:32654, 10m, 13 bands, 431×402.
## Actual read-only calculation
Using Rasterio/NumPy, computed complete-case sample for all 13 bands, nodata=-9999 and nonfinite pixels excluded. Common valid count 163,898 of 173,262 (94.60%). All 78 pairwise Pearson correlations computed on the **same** sample; 0 pairs exceed |r|≥0.90. Largest absolute |r|: ElevationSD_150 vs SlopeSD_150 r=0.89185; ElevationSD_50 vs SlopeSD_50 r=0.87828; ElevationSD_50 vs ElevationSD_150 r=0.84513. Standardized 13-column matrix largest/smallest singular value ratio approximately 13.37. Full correlation CSV is NOT published in this run; top ten pairs only.
## Interpretation
No exact duplicate band was identified from this correlation test, but substantial redundancy exists among multi-scale terrain variability variables. Correlation is descriptive rather than the input variable selection criterion. The singular ratio measures linear conditioning for this raster and does not certify representation identifiability or learning performance. Sources are from terrain derivatives rather than independent modalities.
## C1–C7
C1=U original DEM observation date unknown; C2=B C11 derivative provenance needs further review, not existing AE weights/embedding; C3=A known EPSG32654 10m raster; C4=A physical geographic context; C5=A original raster full-byte SHA and computed band statistics; C6=U source rights pending; C7=B incomplete case mask, spatial boundary effects and 8-core coverage not yet independently audited.
## Scientific and operational gates
Physical13 research material is formally accepted by research lead, direct T0 training eligibility remains HOLD. No neural network training, no 64D/128D embeddings, no modification of frozen Phase3/4. Next inspect parent DEM acquisition/valid time and spatially stratified nodata by operational valley polygons, without using H27/AE labels for supervised selection. Report stored in new files with SHA readback, rights/Drive archive/browser acceptance deferred.
