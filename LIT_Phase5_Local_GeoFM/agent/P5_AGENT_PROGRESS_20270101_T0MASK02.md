# P5 Agent progress — 2027-01-01 T0MASK02
Current run: P5-01-RUN-20270101-T0MASK02
Previous: P5-01-RUN-20270101-PHYS13CODE01; source COREMASK01.

Two new technical steps in this execution:
1. Located/reopened original C11_Terrain_T1b.py and C11_T4_build.py in ChatGPT Library. Actual source code read: T1b computes 32 physical terrain bands from DEM; T4 selects 12 physical bands and generates TR_150_500 via ElevationSD_150/ElevationSD_500 (denominator>=0.1). Verified original Physical13 TIFF 166728/166728 exact band13 values, 0 mismatch. Source .py byte extraction restricted, registered source SHA from archived SHA256SUMS is not a new actual byte checksum. Standalone 13-band TIFF export code is NOT yet located.
2. Independently checked per-band masks on original TIFF and in existing eight operational cores: 13-band intersection exactly equals SlopeSD_50 mask at 173262 raster positions; 163898 valid full raster and 31814 valid in 32583 sampled core centers. This is only an observed current-version equality.

GitHub audit CSV, MD, illustrated self-contained HTML, original SVG and run manifests saved/readback. Master Catalog 3 registers and Issue #77 updated. Frozen Phase3/4 unchanged. Research material adoption ACCEPTED, specific direct T0 input scientific admission and 64D/128D training HOLD; no training performed. Source GSI 2025-06-20 ZIP/XML and survey date remain inaccessible via targeted connector lookup; not absent. Rights remain HOLD.

Next run: selective source ZIP/XML acquisition if available, or source-code final Physical13 export lineage; if blocked move to T0/T1/T2 epoch-rights-coverage input gating. Do not reiterate previously accepted Yato8 support limitation in routine user reports.
