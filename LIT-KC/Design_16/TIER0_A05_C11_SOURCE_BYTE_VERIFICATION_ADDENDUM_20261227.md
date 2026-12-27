# Tier0 A05 外部上流 C11 TIFF 原本回収・直接SHA照合（追補）

Date: 2026-12-27
Parent acceptance: Issue #53, Design_16/TIER0_A05_UPSTREAM_27_SHA_AUDIT_20261227.md

## Finding
The previously NOT_ACCESSED file `C11_Landscape_5_10_15_2017_10m.tif` was located in the existing Google Drive archival directory `C11_C12_Research_Archive_完全版/05_C11_Classification/AE6/AE6ab/data/`.

- Drive file: https://drive.google.com/file/d/1KCjzfAGmAyOILaWTjBVI8G-M7VS5Pe6b/view
- Drive file ID: `1KCjzfAGmAyOILaWTjBVI8G-M7VS5Pe6b`
- Size: 75119 bytes (actual downloaded bytes and Drive metadata)
- Expected SHA256 from A05 manifest: `cb3862f6185029ca2c4c16852103bdcd3a2257d45beb416734462297489597f8`
- Actual SHA256 computed over raw downloaded file (SHA-256; `shasum -a 256`): `cb3862f6185029ca2c4c16852103bdcd3a2257d45beb416734462297489597f8`
- Drive metadata SHA256: same value.
- Archived `SHA256SUMS.txt` also contains the same SHA for `05_C11_Classification/AE6/AE6ab/data/C11_Landscape_5_10_15_2017_10m.tif`.
- TIFF identified as 431x402 with DEFLATE compression.

## Audit decision
A05 external INPUT_MANIFEST 27/27 raw input identities are now BYTE_VERIFIED (26 accepted in Issue #53 plus this 1). 0 NOT_ACCESSED, 0 MISMATCH. Original source file was read only; no regeneration or overwrite.

**Boundary:** this confirms upstream input byte identities, not the 392877 A05 output rows' original applied Value/Rule/Run lineage. 36 existing series' ROW_VERIFIED remains HOLD. Existing SQLite, A05, Viewer and production shadow mode are unchanged. Science/interpretation adoption remains HOLD. Next phase requires a separate researcher gate.

## Verification provenance
Read-only connected Drive fetch (2026-12-27) of the file above, with local container SHA256 computation over 75119 bytes. Exact local transient path was `/mnt/data/C11_Landscape_5_10_15_2017_10m.tif.tiff` (connector-generated extension, byte contents unchanged). This transient path is not a permanent archive. This is an addendum to, not a replacement for, the original Issue #53 report and its published artifacts.
