# P5-04 G4｜2026-12保存済みMac実体の再利用に向けた固定SHA・所在照合

Date: 2027-01-01. Run: P5-04-G4-20270101-REUSE01.
**Status: MANIFEST_ORIGINALS_ACTUALLY_READ / EXPECTED_SHA_24_FILES_REGISTERED / MAC_BYTE_SHA_NOT_EXECUTED / REAL_MULTIMODAL_TRAINING_NOT_STARTED**.

Research director stated old source data should already be arranged. Re-searched connected Google Drive Phase2 2026-12-17 folders rather than re-exporting from GEE. **Actually downloaded** source_raster_manifest.json from Drive file `1jEYyrNnaZHu-zz659yhYZ4K3ay7UjXSs` and geoparquet_manifest.json file `1vrmv-53xpY1oHb-ZQi7Wm8e1pXt-JZtV`, parsed actual JSON objects in working container, and created 24-row expected byte/SHA source catalog. These are original historic manifests, NOT current Mac originals.

- Mac raster copy: `~/LIT_Environment_Backup/ENV-07c2_20261217_201812_4gFHjO/rasters/`. **6 GEE-derived value TIFFs +6 separate mask TIFFs**. These are **preserved 2026-12 exports**, not upstream raw satellite granules.
- Mac vector copy: `~/LIT_Environment_Backup/ENV-07d2_20261217_210910_CVNCUo/geoparquet/`. **12 GeoParquet/Parquet** generated from GEE processed source snapshots; exact geometry originals remain separately in ENV-07d1.
- Spectral2017 13-band export `C11_Spectral2017_Final10m.tif` **7,679,583 bytes**, SHA256 `7f694bfc4ad677341ab61dab7d7fc328771489a1089892ab4f71bc1376946444`; mask 42,373 bytes SHA256 `9025e9cb2f3826fb5e2e6506172b79a4fc3bbae65a55d1531aa2af19b61cda74`. **10 original spectral reflectance bands +3 derived PCA**; use only 10 candidate independent bands.
- Morphology24 `C11_Morphology24_10m.tif`: **11,427,313 bytes**, SHA256 `70a4bd326349c7282a95dd6b9eb1d5fee00535487116a6bb80dfe11537ed3a9d`; mask SHA256 `2220d8b22792f524110e181da2314d01478c0fa86f5b3a957b8a88162a233063`.
- ENV exported Physical13 TIFF 7,890,184 bytes SHA `2aa4bd4f9382fdcaa6e30d1a885f7de62543a79ae99ec3456b9585031f3d6df9` **NOT the same bytes** as the separate Drive `C11_Terrain_Physical13_Final10m.tif.tiff` 8,130,922 bytes SHA `5a9efdd8...`; not a failure automatically. Compare actual raster payload and valid mask before claiming same source.
- Vector PLATEAU original GeoParquet 17,142 rows, canonical Mac expected SHA from actual geoparquet manifest (see catalog); source 2015 building 17,904 rows and 2021 farmland parcels 6,138. Times/support/rights remain source specific.
- No re-export or source reprocessing; no private raw vector or text data in deliverables.

**Non-destructive verification tool** `mac_readonly_reuse_audit.py` uses the source manifest `SOURCE_FILES.csv`, verifies SHA256+byte lengths of all **24 existing expected file paths**, emits CSV and summary to a **new independent output folder**, returns nonzero if any missing/mismatch. Tested Python syntax and local ZIP SHA/CRC, **NOT executed on user's Mac**. A missing registered path does not mean data absent: search alternate backup before any export.

Outputs archived:
- [Illustrated PDF](https://drive.google.com/file/d/1XLNEAA4IliRG0C77NrPWnB_MowwajFp1/view)
- [Self-contained illustrated HTML](https://drive.google.com/file/d/1kFlogZrFP9u_m3gDO9dXKNhALComwQ9o/view)
- [Code+24 SHA rows+source-safe figure+report ZIP](https://drive.google.com/file/d/153oEVLUr-v6s5S7lbYnUYcW08Asf3h51/view), local ZIP sha256 `442a4e7ca85562d10065adc70cb97cb70d9b051cc4173e6baa04bb603995e0d8`.

**Science gate remains**: code/manifest presence does not clear rights, time misalignment, use of H27 LU labels, GEE raster/GeoParquet source as 2015 truth. Independent Local GeoFM training needs decision after actual Mac bytes and masks are verified. Current work is synchronous connected search, not autonomous background Agent.
