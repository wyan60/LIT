# P5-04 G4｜Mac実機24ファイル保存整合性検収
Date: 2027-01-01
Parent: [Issue #80](https://github.com/wyan60/LIT/issues/80)
Prior expected manifest: [P5-04 G4 preservation report](P5-04_G4_MAC_ARCHIVE_MANIFEST_RECOVERY_20270101.md)

## 実機提出結果（研究責任者提示）
実行環境 `lit_p5_mps`, MacBookPro14, `LIT-P5-04-G4-MAC-SOURCE-REUSE-001_v0.1_20270101_PUBLIC`.
Command: `python3 mac_readonly_reuse_audit.py`.
Actual stdout:
```json
{
  "run_time_utc": "2027-01-01T13:02:16.913142+00:00",
  "total": 24,
  "pass": 24,
  "missing": 0,
  "mismatch": 0,
  "status": "SOURCE_BYTES_AUDITED_NO_SCIENCE_ADMISSION"
}
```
All 24 actual Mac paths reported matching the exact expected byte sizes and SHA256 from the existing **ENV-07c2 6 raster+6 mask and ENV-07d2 12 GeoParquet** original historical manifests. **USER_EXECUTED_MAC_SHA_AUDIT_PASS_24_OF_24** accepted as *user-supplied terminal evidence*. The agent did NOT independently fetch Mac file bytes or inspect source `SOURCE_BYTE_QA.csv` and `SUMMARY.json` individually this turn; archive these if available for independent cross-read.

## Meaning of acceptance
- **PASS:** historic archived Mac file preservation and reusability, as far as this exact integrity test is concerned; no missing or mismatches, no need for automatic GEE re-export.
- **NOT PASSED/NOT TESTED:** scientific admissibility of features, native 20m satellite measurement resolution, 2015 vs 2017 vs 2021 observation dates, 13-band Spectral2017's three derived PCs, H27 classification/AE input independence, data rights or actual 3-modality Transformer learning.
- Retain the difference between ENV-07c2 Physical13 TIFF byte SHA and independent 8,130,922-byte TIFF SHA; both may encode same values but this was **not** a pixel-level equality test.
- Next: an original-value/mask and band-level schema audit on the *verified* Mac archives, selecting Spectral2017 ten observed bands and independent physical building morphology, no training teacher labels. Scientific training gate remains HOLD until actual source admissibility and evaluation design pass.

## Evidence status
Source of this acceptance: user-provided terminal transcript from this conversation. Exact 24-file raw Mac bytes not transferred here. No model training started. Prior report/ZIP remain unchanged, no duplicate archive processing.
