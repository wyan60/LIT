# P5-03 G1 Physical13 actual source readback — 2027-01-01
Run ID: P5-03-RUN-20270101-T0REAL01
Result: REAL_T0_SOURCE_SHA_AND_GRID_QA_PASS / REAL_TRAINING_NOT_STARTED

The previously access-held exact TIFF was found via DATASET_REGISTER.csv direct Drive ID [1SJJS7j7TQnNtAQZiPIW_ip8dY0T894J-](https://drive.google.com/open?id=1SJJS7j7TQnNtAQZiPIW_ip8dY0T894J-), not by filename search. Independently downloaded 8,130,922 bytes and directly SHA256-measured **5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812**, exactly equal to previously registered hash.

Raster opened read-only: EPSG:32654, 10m pixels, 431x402, 13 float32 bands, NoData -9999; 163898 common-valid cells of 173262, per-band counts in CSV, common mask exactly equals band11 mask. Upper-left pixel center 354265,3919295. Input-only 32 valid tokens x13, all finite; candidate upper 201 rows common-valid 81669 and lower 201 rows 82229. Eleven independent assertions PASS. No model forward/backward, no optimization or checkpoint, no embedding generation. No restricted TIFF redistributed.

Research caveat: 2025-06-20 DEM5A is a source file date and not the 2015 ground observation date. Specific science training input authorization, rights and T1/T2 eligibility remain HOLD. Prior synthetic fixture run G0G1 LOCAL01 retained separately.

Outputs:
- [PDF](https://drive.google.com/file/d/1CkJObs5nWKq7w9dJcBYbGFf8yPznuaJR/view)
- [Self-contained HTML](https://drive.google.com/file/d/1SQLFu2Ts-MB_Z63hb1a0Ahtz9oMbeFG3/view)
- [Full non-sensitive ZIP](https://drive.google.com/file/d/15qFOo4bkDPQreXf5_g-BLYYK9hGncP8t/view)

Source SHA independently verified in container; local ZIP CRC + member SHA checks passed; Drive upload accepted and metadata/byte re-readback separate. No Phase3/4 changes.
