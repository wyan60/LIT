# P5-03 G1 — Historical T1/T2 source byte and spatial-support audit
Run ID: P5-03-RUN-20270101-T1T2-ORIGINAL01
Date: 2027-01-01
Status: SOURCE_BYTE_PASS / GEO_REFERENCE_PASS / T1_T2_DIRECT_2015_TRAIN_HOLD

## Independent current source verification
Downloaded owner-restricted source files via connected Drive, compared *raw bytes* SHA256 with P5-01 final registry:
- HISTORIC TXT, 305373 bytes: d956031e27e1d4fb187469709c78d7386e69b436638c465fcc095234cb7f5b07, PASS
- HISTORIC point XLS, 732160 bytes: 9c3f0cc7273101e9a735ba0b67127c1a765421d9984fc9c783d6d669cb2d85af, PASS
- HISTORIC lexical XLS, 189440 bytes: b7f962e6c225a6c409306b8fb79839382742cd72fadfa50fafa3a5e80822cf25, PASS
- Physical13 TIFF, 8130922 bytes: 5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812, PASS

CP932 source TXT was parsed with proper tab-separated quoted-line support: 1748 source point records, 1748 distinct ET-IDs, 1748 parseable coordinates. Reprojected coordinates EPSG4326→32654, assigned using original raster affine transform, without saving or publishing individual positions: 1631 point records inside 431×402 10m grid; **1569** in *all-13-band common valid mask*, **62** within raster extent but outside common mask, **117** outside raster extent; 1410 distinct 10m cells from points within extent. The dataset-level raster mask would give 1596 and is NOT the required all-13 valid mask. Explicit correction kept to prevent confusion.

Research interpretation: position index joining for historical points is not evidence of 2015 truth or training eligibility. Assigned historic date 2006-06-30 ≠ exact observation; point counts ≠ respondents. Individual fields, coordinates, text and identities remain PRIVATE. Existing prior XLS content audits remain REUSE, not falsely new content PASS. 2015 Y06 event page bytes and precise location support were not independently inspected in this run. T1/T2 model training, actual text encoding, semantic acceptance NOT_STARTED/HOLD. No model weights, embeddings, checkpoint, frozen assets changed.

## Technical artifacts
- [PDF](https://drive.google.com/file/d/1TWrUnDzZvOsbJ3YyOnf5FkUOBteROaFm/view)
- [Self-contained HTML with aggregate figure](https://drive.google.com/file/d/1oAE8iGqPmZ8aYZ8jRsCk55enY27Kd6oN/view)
- [Privacy-safe ZIP incl. summary CSV, JSON schema, test receipt, source SHA register, report and figure](https://drive.google.com/file/d/1p5XYovf2vp_LF4Uec17kY0-HSJKxX0q0/view)

QA local tests 11/11 PASS; ZIP CRC PASS. Drive upload accepted. Remote full-byte SHA readback and individual formal ASSET/LOCATION register updates remain distinct gates.
